-- Linux system calls as a program's laws see them: a trace of calls with their results, and the contract the kernel
-- is assumed to keep. Definitions only; core Lean only. Added 2026-12-11 for `tick` (proto/tick.ilk).
--
-- The kernel is not modelled. A program's run, seen from outside its own memory, is the list of system calls it made,
-- each with the result the kernel returned: a `Trace`. A law about a server is a predicate over traces, and a proof
-- that machine code obeys it assumes the kernel keeps this contract. The contract is trusted, the way the AArch64
-- semantics are: a law is only as true as these assumptions about Linux. Each assumption has a name (K-...) that
-- laws, proofs and the conformance test cite.
--
-- Part of the contract can be checked on a trace (`kernelStep`: the shapes of results). The rest is about the world
-- outside the trace (the bytes a peer receives, time, readiness) and is stated here in words, as named assumptions:
--
--   K-block   Only epoll_wait may block. Every other call returns at once: client sockets come from accept4 with
--             SOCK_NONBLOCK, sendto passes MSG_DONTWAIT, and the listener and timer were made nonblocking at setup,
--             so where a blocking call would wait these return EAGAIN (`err 11`).
--   K-wire    For the connection accepted as fd f, the peer receives exactly the bytes `b.take n` of each
--             `sendto f b` that returned `ok n`, in trace order, and nothing else from this process; after `close f`
--             it receives nothing more (the connection ends with FIN, or RST if unread bytes were waiting).
--             MSG_NOSIGNAL: a send to a closed peer returns EPIPE (`err 32`) instead of raising SIGPIPE.
--   K-recv    The bytes of the `read f` calls on a connection are, in order, the bytes its peer sent. `bytes []`
--             means the peer sent FIN and no more bytes will come. `err 11` means none are waiting now.
--   K-ready   epoll_wait (level-triggered) returns when a watched fd is readable or has hung up, and a fd that stays
--             readable is reported again by a later call (Linux rotates its ready list past maxevents).
--   K-timer   The timerfd (CLOCK_MONOTONIC, set at setup to the period) becomes readable once per period; a read of
--             8 bytes returns the number of expirations since the last read, at least 1.
--   K-clock   clock_gettime(CLOCK_REALTIME) returns the wall-clock time; its tv_sec is not negative.
--   K-close   close releases the fd even when it returns an error (Linux), and removes it from every epoll set.
--   K-mem     A call writes only to the buffer it was given, and at most the size given (read: max bytes;
--             epoll_wait: max events; clock_gettime: one timespec), and reads only the buffers it was given.
--   K-fd      accept4 returns a fd that is not open in the process (checked on the trace: `kernelStep`).
import IlkLean.Basic

namespace IlkLean.Linux

-- A byte string, as laws write them.
abbrev Bytes := List UInt8

-- The bytes of a string: its UTF-8 encoding, so an ASCII string's characters byte for byte. (Not `String.toList`:
-- in Lean 4.34 it depends on Classical.choice, which the subset refuses.)
def ascii (s : String) : Bytes := s.toUTF8.data.toList

-- One system call, with the arguments the laws look at. The flags of each are fixed by its name here; a machine-level
-- law checks the registers that carry them.
inductive Call where
  | epollWait (ep max : Nat)            -- epoll_wait(ep, events, max, -1); each event's data is the fd it was added with
  | epollAdd (ep fd : Nat)              -- epoll_ctl(ep, EPOLL_CTL_ADD, fd, {EPOLLIN | EPOLLRDHUP, fd})
  | accept4 (lfd : Nat)                 -- accept4(lfd, NULL, NULL, SOCK_NONBLOCK | SOCK_CLOEXEC)
  | read (fd max : Nat)                 -- read(fd, buf, max)
  | sendto (fd : Nat) (b : Bytes)       -- sendto(fd, b, |b|, MSG_DONTWAIT | MSG_NOSIGNAL, NULL, 0)
  | close (fd : Nat)                    -- close(fd)
  | clockGettime                        -- clock_gettime(CLOCK_REALTIME, &ts)
  | other (nr : Nat)                    -- any other system call, by its Linux number

-- What the kernel returned.
inductive Ret where
  | ok (n : Nat)                        -- a non-negative result: a count, a new fd, or 0
  | bytes (b : Bytes)                   -- read: the bytes it returned (`[]`: end of stream)
  | events (fds : List Nat)             -- epoll_wait: the data (fd) of each event, in order
  | time (sec : Nat)                    -- clock_gettime: tv_sec (K-clock)
  | err (errno : Nat)                   -- -errno, as a positive number: 11 EAGAIN, 32 EPIPE, 104 ECONNRESET

structure Step where
  call : Call
  ret  : Ret

abbrev Trace := List Step

-- EAGAIN: nothing to do now (K-block).
def eagain : Nat := 11

-- The fds open after one step, given those open before it (K-close: close releases the fd whatever it returns).
def stepOpen (fds : List Nat) (s : Step) : List Nat :=
  match s.call, s.ret with
  | .accept4 _, .ok fd => fd :: fds
  | .close fd, _ => fds.erase fd
  | _, _ => fds

-- The fds open after a trace that started with `fds` open.
def openAfter (fds : List Nat) : Trace → List Nat
  | [] => fds
  | s :: tr => openAfter (stepOpen fds s) tr

-- The part of the contract a trace can show: the shape of each result, given the fds open before the call.
-- K-fd: accept4 returns a fd not open. K-mem (sizes): read returns at most `max` bytes, epoll_wait between 1 and `max`
-- events, each an open fd. sendto accepts at most the bytes it was given. Any call may fail with an errno.
def kernelStep (fds : List Nat) (s : Step) : Bool :=
  match s.call, s.ret with
  | .epollWait _ max, .events l => 1 ≤ l.length && l.length ≤ max && l.all fun f => fds.contains f
  | .epollAdd _ _, .ok n => n == 0
  | .accept4 _, .ok fd => !fds.contains fd
  | .read _ max, .bytes b => b.length ≤ max
  | .sendto _ b, .ok n => n ≤ b.length
  | .close _, .ok n => n == 0
  | .clockGettime, .time _ => true
  | .other _, _ => true
  | _, .err _ => true
  | _, _ => false

-- The trace keeps the checkable contract, step by step, from the fds open at its start.
def kernelOk : List Nat → Trace → Bool
  | _, [] => true
  | fds, s :: tr => kernelStep fds s && kernelOk (stepOpen fds s) tr

/-! ## Connections

A fd number is reused after close, so a law about "the client on fd f" means the connection accepted most recently as f:
the steps after the last accept4 that returned f. -/

def Step.acceptedAs (f : Nat) (s : Step) : Bool :=
  match s.call, s.ret with
  | .accept4 _, .ok g => g == f
  | _, _ => false

def Step.closes (f : Nat) (s : Step) : Bool :=
  match s.call with
  | .close g => g == f
  | _ => false

-- The steps after the last accept4 that returned f, or none if none did.
def afterAccept (f : Nat) : Trace → Option Trace
  | [] => none
  | s :: rest =>
    match afterAccept f rest with
    | some t => some t
    | none => if s.acceptedAs f then some rest else none

-- The current connection on f: the steps since it was accepted (empty if f was never accepted).
def connSteps (tr : Trace) (f : Nat) : Trace := (afterAccept f tr).getD []

-- f is an accepted connection, not closed since.
def isConn (tr : Trace) (f : Nat) : Bool :=
  match afterAccept f tr with
  | some t => !(t.any fun s => s.closes f)
  | none => false

-- The bytes read from f in these steps, in order.
def readFrom (f : Nat) : Trace → Bytes
  | [] => []
  | s :: rest =>
    (match s.call, s.ret with
     | .read g _, .bytes b => if g == f then b else []
     | _, _ => []) ++ readFrom f rest

-- Each sendto on f in these steps: the bytes asked to send, and what the kernel returned.
def sendsTo (f : Nat) : Trace → List (Bytes × Ret)
  | [] => []
  | s :: rest =>
    match s.call with
    | .sendto g b => if g == f then (b, s.ret) :: sendsTo f rest else sendsTo f rest
    | _ => sendsTo f rest

-- K-wire: what the peer of f receives from these sends.
def delivered : List (Bytes × Ret) → Bytes
  | [] => []
  | (b, .ok n) :: rest => b.take n ++ delivered rest
  | _ :: rest => delivered rest

end IlkLean.Linux
