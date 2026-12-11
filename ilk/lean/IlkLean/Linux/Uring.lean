-- What io_uring adds to the system-call contract of IlkLean.Linux. Definitions only; core Lean only. Added 2026-12-11
-- for `tick`, so that a faster design can weigh what it would cost to prove; no law uses it yet.
--
-- With io_uring a program does not make one call per operation. It writes operations (SQEs) into a ring it shares with
-- the kernel, submits a batch with one io_uring_enter, and later reads one completion (CQE) per operation from a second
-- ring. A trace is then submissions and completions, not calls with results; an operation's completion can come long
-- after its submission, and after other operations' completions.
--
-- Each operation keeps the base contract of the call it stands for (K-... in IlkLean.Linux), with its result in the
-- CQE. What io_uring adds, as named assumptions:
--
--   U-enter   io_uring_enter(ring, n, min_complete, IORING_ENTER_GETEVENTS) submits the next n SQEs and, if
--             min_complete > 0, waits until that many CQEs are ready. It is then the only call that may block (it takes
--             K-block's place). With SQPOLL a kernel thread takes SQEs without the call; not assumed here.
--   U-op      IORING_OP_ACCEPT, RECV, SEND (flags MSG_DONTWAIT | MSG_NOSIGNAL), CLOSE and READ (on the timerfd) act as
--             accept4, read, sendto, close and read do, and their CQE's res is that call's result (-errno on failure).
--   U-order   Operations in flight at the same time are not ordered: two SENDs to one socket in flight together may
--             reach the peer in either order, or interleaved. K-wire holds for a socket only if at most one SEND to it
--             is in flight at a time, or its SENDs are linked (IOSQE_IO_LINK).
--   U-buffer  The kernel may read a SEND's buffer at any moment until its CQE is posted. The bytes must not change
--             until then: a chunk rendered once for every client can be rewritten only when every SEND of it is complete.
--   U-dontwait A SEND with MSG_DONTWAIT completes at once, with a short count or EAGAIN, like sendto. Without it the
--             kernel waits for room, and a slow client holds a SEND in flight; the drop rule would then need a timeout.
--   U-cq      The completion ring has room for every operation in flight (the program never has more in flight than
--             its size), so no completion is lost or delayed by overflow (IORING_FEAT_NODROP keeps overflow, slowly).
--   U-mem     The kernel writes only CQEs into the completion ring and RECV data into RECV buffers, within their sizes
--             (K-mem). It reads SQEs and SEND buffers. The rings are memory both sides write: a proof about machine code
--             has to model them as shared memory that changes outside the program's own steps.
--   U-kernel  io_uring is available: Linux 5.6 or later for these operations, and not disabled (sysctl
--             kernel.io_uring_disabled = 0).
--
-- What a proof would pay, against the epoll loop: every loop law restated over submissions and completions (an
-- operation's result arrives later, so "close next" becomes "close when its completion arrives"); U-order and U-buffer
-- as new invariants; and the rings as shared memory in the machine model, which IlkLean.A64 does not have.
import IlkLean.Linux

namespace IlkLean.Linux.Uring

-- One event of an io_uring program's trace.
inductive Event where
  | submit (ops : List (Nat × Call))   -- one io_uring_enter: the SQEs submitted, each with its user_data tag
  | complete (tag : Nat) (ret : Ret)   -- one CQE read from the completion ring: user_data and the result
  | call (s : Step)                    -- an ordinary system call (setup, clock_gettime, io_uring_enter that only waits)

abbrev UTrace := List Event

-- The operation submitted with this tag, the latest before the end of `pending` (tags are reused once complete).
def opOf (tag : Nat) : List (Nat × Call) → Option Call
  | [] => none
  | (t, c) :: rest => match opOf tag rest with
    | some c' => some c'
    | none => if t == tag then some c else none

-- The base trace an io_uring trace stands for: each completed operation as a call with its result, in completion
-- order, and the ordinary calls in place. `inflight` holds the operations submitted and not yet complete. Laws stated
-- over `Trace` (what a peer receives, `delivered`) carry over through this, under U-order.
def completed : List (Nat × Call) → UTrace → Trace
  | _, [] => []
  | inflight, .submit ops :: rest => completed (inflight ++ ops) rest
  | inflight, .complete tag r :: rest =>
    match opOf tag inflight with
    | some c => { call := c, ret := r } :: completed (inflight.filter fun p => p.1 != tag) rest
    | none => completed inflight rest
  | inflight, .call s :: rest => s :: completed inflight rest

-- U-order, as a check on a trace: never two SENDs to one fd in flight at once.
def oneSendPerFd : List (Nat × Call) → UTrace → Bool
  | _, [] => true
  | inflight, .submit ops :: rest =>
    let sends (l : List (Nat × Call)) : List Nat :=
      l.filterMap fun p => match p.2 with | .sendto f _ => some f | _ => none
    let all := sends (inflight ++ ops)
    (all.all fun f => (all.filter fun g => g == f).length ≤ 1) && oneSendPerFd (inflight ++ ops) rest
  | inflight, .complete tag _ :: rest => oneSendPerFd (inflight.filter fun p => p.1 != tag) rest
  | inflight, .call _ :: rest => oneSendPerFd inflight rest

end IlkLean.Linux.Uring
