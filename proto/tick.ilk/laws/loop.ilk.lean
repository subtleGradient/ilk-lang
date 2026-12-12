-- status: UNRATIFIED
/-! # The laws of `tick:loop` (draft, 2026-12-11)

The loop is the only part of `tick` that calls the kernel. Its law is a relation over the trace of system calls it
makes after setup (`IlkLean.Linux.Trace`): under the kernel contract (`kernelOk`, and the named assumptions K-... in
ilk/lean/IlkLean/Linux.lean), every step is one `Tick.allowed` permits after the steps before it (`Tick.follows`,
`_tick.ilk.lean`). Setup opened the listening sockets `lsts` (one per port of `ports`), the epoll instance `ep` and the timerfd `tmr`.

What `allowed` says, in words (each line is one clause of it):
- **Calls.** Only epoll_wait, epoll_ctl ADD, accept4, read, sendto, close and clock_gettime. No other call: no
  allocation (mmap, brk), no exit. Every read asks for `RB` bytes (8 from the timer); every epoll_wait for `E` events.
- **Never waits for a client.** epoll_wait is the only call that may block (K-block), and the loop calls it only when
  nothing is owed to any client: no close pending, no first bytes unsent, no chunk of the last tick unsent. And it
  calls it within `wakeMax` calls of the last one.
- **Attends.** Before the next epoll_wait, each fd the last one reported was attended to: the timer read, each listener
  accepted from (at most `B` accepts per listener), each client read from or closed.
- **Accept.** Each accepted client is added to epoll next, or closed at once if `N` clients were already open.
- **No echo.** A send carries one of three byte strings, none made from anything a client sent: the client's first
  bytes (`head` if its request is served, `notFoundResponse` if not), sent once its request is decided; or the chunk
  of the last tick, `render t c`, to a client served at that tick, once.
- **Ticks.** A tick is a timer read followed at once by clock_gettime. Its chunk carries that time and the number of
  clients being served at that moment. The timer is read only when the last tick's chunks are all sent.
- **Close.** A client is closed when, and only when, it must be: it hung up or failed a read, it sent a byte after a
  request to be served, a send to it was not taken whole (it can't keep up), it got its 404, its request is
  unfinished at its `A`-th tick, or it was one too many.

Laws a black box can observe, and which follow from the loop law under K-wire (stated below as shapes; the conformance
test `../ref/conform.py` checks them on the wire): `Wire` and `AtMostN`.

Sources: the user's words in `.tasks/task-tick.md` (rank 3: “it never echoes request bytes into a response (so no
injected script), it is total over every byte sequence any client sends, its memory is fixed, and a slow client can't
stall the others.”), task-tick-laws (rank 4: “the count equals the number of clients being served at that tick”,
“a client that can't keep up is dropped, never waited for”), and the README's decisions. -/

open IlkLean.Linux Tick

/-! ## The loop law -/

/-- Under the contract the trace can show, every step is allowed. `cap` and `shown` say the design ("Designs" in
`_tick.ilk.lean`): one loop is `LoopLaw N exact`; each of `k` loops keeps `LoopLaw (N / k) (among k)`.
HOOK (task-tick-prove-loop): `law_aarch64` binds `tr` to the system calls of a run of the loop's words from the end of
setup, each `svc` with its registers before and the kernel's answer after, and says the run makes no other kind of
step (no fault: it never exits). -/
def LoopLaw (cap : Nat) (shown : Nat → Nat → Bool) (lsts : List Nat) (ep tmr : Nat) (tr : Trace) : Prop :=
  (lsts ++ [ep, tmr]).Nodup → kernelOk (lsts ++ [ep, tmr]) tr = true → follows cap shown lsts ep tmr [] tr = true

/-! ## What a black box sees (consequences of `LoopLaw` under K-wire; to be proved, tested now) -/

/-- The ticks in `tr`, after the steps `h`: each tick's time and the count its chunk carried. -/
def ticksOf (lsts : List Nat) (ep tmr : Nat) (h : Trace) : Trace → List (Nat × Nat)
  | [] => []
  | s :: rest =>
    (match s.call, s.ret with
     | .clockGettime, .time t => [(t, tickCount lsts ep tmr h)]
     | _, _ => []) ++ ticksOf lsts ep tmr (h ++ [s]) rest

-- Freeze the request at the first send, before a later read can change serve to drop.
-- At e9dfe97 Wire used the final verdict, retroactively forbidding bytes already sent
-- in a legal trace (ex_late_byte below). This uses no response bytes to choose a verdict.
def beforeFirstSend (f : Nat) : Trace → Trace
  | [] => []
  | s :: rest =>
    match s.call with
    | .sendto g _ => if g = f then [] else s :: beforeFirstSend f rest
    | _ => s :: beforeFirstSend f rest

def wireVerdict (tr : Trace) (f : Nat) : Nat :=
  classify (readFrom f (beforeFirstSend f (connSteps tr f)))

/-- What the client on fd `f` receives (K-wire) is a prefix of what it is owed: nothing, the 404, or `head` and then
the chunks of consecutive ticks, none skipped. Stated for one loop (`exact` counts); with `k` loops each count may be
any `among k`. -/
def Wire (lsts : List Nat) (ep tmr : Nat) (tr : Trace) (f : Nat) : Prop :=
  ∃ ts, List.IsInfix ts (ticksOf lsts ep tmr [] tr) ∧
    List.IsPrefix (delivered (sendsTo f (connSteps tr f))) (expected (wireVerdict tr f) ts)

/-- At most `cap` clients are open, except for the moment after accepting one too many (it is closed next). With one
loop `cap = N`; with `k` loops at most `N + k` in all, and `N` once each loop has closed its extra one. -/
def AtMostN (cap : Nat) (lsts : List Nat) (ep tmr : Nat) (tr : Trace) : Prop :=
  ∀ i, i ≤ tr.length → (clients lsts ep tmr (tr.take i)).length ≤ cap + 1

/-! ## Timing (tested, not proved: no model here has time) -/

/-- Lateness: microseconds from a tick (the timer's expiry) to its chunk's arrival at a client that reads promptly. A loop
that sends to its clients in turn makes the last one `n` sends late, so the bound grows with `n`, the clients this loop
serves at that tick (with `k` loops, each loop's own share): `lateBase` for the tick itself (wake-up, clock, render,
network) plus `latePer` for each client before this one. `latePer = 15` lets one loop serve all `N` within one period
(65536 · 15 µs ≈ 0.98 s); a design with `k` loops has `k` times the room. Conditions: the host runs nothing else heavy,
and the client takes the chunk (a client whose socket is full is dropped, not late). A black box cannot see the tick
itself, so conform measures the spread: each arrival after the first arrival of the same tick, which is a lower bound on
lateness that leaves out the first client's own. -/
def lateBase : Nat := 50000
def latePer : Nat := 15
def Timely (n lateness : Nat) : Prop := lateness ≤ lateBase + n * latePer

/-- The period, in microseconds: one tick a second (timerfd, CLOCK_MONOTONIC). -/
def periodUs : Nat := 1000000

/-! ## Worked examples (closed laws, proved by evaluation in `../impl/aarch64/loop.ilk.lean`)

Fds: one listener 3 (a single port, for brevity), epoll 4, timer 5. One client, fd 6, connects, asks for the page, gets the head and one tick's chunk,
and hangs up. -/

def exReq : Bytes := ascii "GET / HTTP/1.1\r\nHost: x\r\n\r\n"

def exTrace : Trace :=
  [⟨.epollWait 4 64, .events [3]⟩,
   ⟨.accept4 3, .ok 6⟩,
   ⟨.epollAdd 4 6, .ok 0⟩,
   ⟨.accept4 3, .err 11⟩,
   ⟨.epollWait 4 64, .events [6]⟩,
   ⟨.read 6 4096, .bytes exReq⟩,
   ⟨.sendto 6 head, .ok head.length⟩,
   ⟨.epollWait 4 64, .events [5]⟩,
   ⟨.read 5 8, .bytes [1, 0, 0, 0, 0, 0, 0, 0]⟩,
   ⟨.clockGettime, .time 1765480000⟩,
   ⟨.sendto 6 (render 1765480000 1), .ok 47⟩,
   ⟨.epollWait 4 64, .events [6]⟩,
   ⟨.read 6 4096, .bytes []⟩,
   ⟨.close 6, .ok 0⟩,
   ⟨.epollWait 4 64, .events [3]⟩]

/-- The example keeps the contract and the loop law; the client got `head` and one chunk carrying count 1. -/
def ex_loop : Prop :=
  kernelOk [3, 4, 5] exTrace = true ∧ follows N exact [3] 4 5 [] exTrace = true ∧
  delivered (sendsTo 6 exTrace) = head ++ render 1765480000 1

def lateByte : Trace :=
  exTrace.take 7 ++ [⟨.epollWait 4 64, .events [6]⟩, ⟨.read 6 4096, .bytes [65]⟩, ⟨.close 6, .ok 0⟩]

def ex_late_byte : Prop :=
  kernelOk [3, 4, 5] lateByte = true ∧ follows 43000 exact [3] 4 5 [] lateByte = true ∧
  verdictOf lateByte 6 = drop ∧ wireVerdict lateByte 6 = serve ∧
  delivered (sendsTo 6 (connSteps lateByte 6)) = head

/-- Rejected: sending the request back (an echo). -/
def ex_echo_rejected : Prop :=
  follows N exact [3] 4 5 [] (exTrace.take 6 ++ [⟨.sendto 6 exReq, .ok exReq.length⟩]) = false

/-- Rejected: waiting again while the tick's chunk is still owed. -/
def ex_wait_owing_rejected : Prop :=
  follows N exact [3] 4 5 [] (exTrace.take 10 ++ [⟨.epollWait 4 64, .events [6]⟩]) = false

/-- Rejected: a chunk with the wrong count. -/
def ex_count_rejected : Prop :=
  follows N exact [3] 4 5 [] (exTrace.take 10 ++ [⟨.sendto 6 (render 1765480000 2), .ok 47⟩]) = false

/-- A slow client: the chunk is taken only in part, so the client is closed next, and then the loop may wait. Keeping
it open and waiting is rejected. -/
def ex_slow_dropped : Prop :=
  follows N exact [3] 4 5 [] (exTrace.take 10 ++ [⟨.sendto 6 (render 1765480000 1), .ok 20⟩, ⟨.close 6, .ok 0⟩,
                                        ⟨.epollWait 4 64, .events [3]⟩]) = true ∧
  follows N exact [3] 4 5 [] (exTrace.take 10 ++ [⟨.sendto 6 (render 1765480000 1), .ok 20⟩,
                                        ⟨.epollWait 4 64, .events [3]⟩]) = false

/-- Another request gets the 404 and is closed; sending it the page instead is rejected. -/
def ex_not_found : Prop :=
  follows N exact [3] 4 5 [] (exTrace.take 5 ++ [⟨.read 6 4096, .bytes (ascii "GET /x HTTP/1.1\r\n\r\n")⟩,
                                       ⟨.sendto 6 notFoundResponse, .ok notFoundResponse.length⟩,
                                       ⟨.close 6, .ok 0⟩]) = true ∧
  follows N exact [3] 4 5 [] (exTrace.take 5 ++ [⟨.read 6 4096, .bytes (ascii "GET /x HTTP/1.1\r\n\r\n")⟩,
                                       ⟨.sendto 6 head, .ok head.length⟩]) = false

/-- Closing a client with no reason is rejected; so is any other system call (here 222, mmap). -/
def ex_no_reason_rejected : Prop :=
  follows N exact [3] 4 5 [] (exTrace.take 7 ++ [⟨.close 6, .ok 0⟩]) = false ∧
  follows N exact [3] 4 5 [] (exTrace.take 7 ++ [⟨.other 222, .ok 0⟩]) = false

/-- Four loops (`SO_REUSEPORT`), each holding `N / 4`: a chunk may count the other loops' clients, but never fewer than
this loop's own, and one tick's chunks are all alike. -/
def ex_among : Prop :=
  follows (N / 4) (among 4) [3] 4 5 [] (exTrace.take 10 ++ [⟨.sendto 6 (render 1765480000 7), .ok 47⟩]) = true ∧
  follows (N / 4) (among 4) [3] 4 5 [] (exTrace.take 10 ++ [⟨.sendto 6 (render 1765480000 0), .ok 47⟩]) = false
