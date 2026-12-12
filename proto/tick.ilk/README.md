# tick: a law-driven HTTP server (laws, reference, conformance)

A browser that opens `GET /` gets a page whose HTML never ends. Once a second the server sends one more chunk, a
`<script>` that shows the current time and the number of clients being served. Anything else gets a fixed 404. The
project is [task-tick](../../.tasks/task-tick.md). This folder holds what comes first: the laws, an executable reference
that obeys them, and a black-box test that checks any server against them. The three pure AArch64 cells have
machine-code proofs against draft laws.

Like [hello](../notes/ilk-mc-hello.md), this package is an experiment that is exempt from the C99 and `spec.ilk` rules. It
holds Lean laws, machine-code listings and binaries, plus a Python reference and test in `ref/`, and C only as test code
(the load generator in `baseline/`, the bounded harnesses in `laws/`). Linux only, no libc. It has a `spec.ilk` for
`ilk check` and has no `impl/c99/`: a machine-code package (the `ilk/ilk.py` docstring).

| file | what | label |
|---|---|---|
| [laws/_tick.ilk.lean](laws/_tick.ilk.lean) | sizes, the pure cells (parse, render) and the loop monitor (`allowed`, `follows`) | `draft` |
| [laws/parse.ilk.lean](laws/parse.ilk.lean), [render](laws/render.ilk.lean), [slots](laws/slots.ilk.lean), [loop](laws/loop.ilk.lean) | the laws: shapes for the cells and the loop, and closed laws | `draft` (UNRATIFIED) |
| [impl/aarch64/*.ilk.lean](impl/aarch64/) | closed laws, three `law_aarch64` proofs, `setupBound`, `setupWitness` and `postSetupLoop` | lean-ok; no whole-server label |
| [impl/aarch64/{parse,render,slots}.ilk.a64.htm](impl/aarch64/) | the pure cells, machine-code listings | `proved (draft law)` |
| [demo/tick.linux.ilk.a64.htm](demo/tick.linux.ilk.a64.htm) | the whole server: setup, the event loop, the cells embedded, the bytes it sends | conform 11/11 under qemu; 10/11 on renegade |
| `bin/linux-aarch64/tick` | the static ELF, built by `ilk elf` from that listing (no assembler, linker or libc) | built |
| [spec.ilk](spec.ilk), [hooks.py](hooks.py) | the cells' contract for `ilk check` and `bounded`, with `\law` from the reference | `sampled`, `bounded` |
| [laws/*_bounded.{c,py}](laws/) | the bounded harnesses (test code) | PASS on cake |
| [ilk/lean/IlkLean/Linux.lean](../../ilk/lean/IlkLean/Linux.lean) | the base system-call contract (trusted base) | definitions |
| [ilk/lean/IlkLean/Linux/Uring.lean](../../ilk/lean/IlkLean/Linux/Uring.lean) | what io_uring would add to it (trusted base, unused) | definitions |
| [ref/tick_ref.py](ref/tick_ref.py) | the executable reference: one epoll loop, stdlib only | passes conform on tosh |
| [ref/conform.py](ref/conform.py) | the black-box conformance test | catches 9 of 9 broken servers ([mutants.json](ref/results/mutants.json)) |
| [ref/xcheck.py](ref/xcheck.py) | Lean's definitions evaluated against the reference and conform | agree |
| [ref/browser_check.mjs](ref/browser_check.mjs) | headless Chromium opens the page and reads it twice | renders |
| [ref/mutants.py](ref/mutants.py), [ref/conform_ref.sh](ref/conform_ref.sh) | runners | |
| [ref/results/](ref/results/) | the JSON each runner wrote | |

## The split that makes proof practical

- **Pure cells** make no system calls, and each one is a function of its inputs:
  - **parse** (`step`, `feed`, `verdict`): one byte at a time into a 3-number state, so a client's request is never stored;
  - **render** (`render t c`): 47 bytes from two numbers;
  - **slots**: a fixed table of `N` modes (free, waiting, serving), with alloc, free and count.
  Their laws are `Functional` shapes, and a proof binds them to registers and memory the way `mayaz:bias` does.
- **The loop** only moves bytes and calls the kernel. Its law is a relation over the trace of system calls it makes
  (`LoopLaw` in [loop.ilk.lean](laws/loop.ilk.lean)): every step is one that `Tick.allowed` permits after the steps
  before it. `allowed` is executable, so the same definition checks the reference's real runs (xcheck) and is what the
  loop's proof establishes about the machine code.
- **No echo, by type.** A send may carry only `head`, `notFoundResponse` or `render t c`. None of them is a function of
  request bytes: `t` comes from `clock_gettime` and `c` from the slot table. A request decides only which of the three
  it gets.

## Laws, and what backs each one (2026-12-12)

Every law is `draft`: not run through `ilk ratify`, whose agent gates need
other model families. No rank 1 or 2 anchor exists for a new program. The anchors are the user's words in task-tick
(rank 3), RFC 9112 (quoted below), and this README's decisions (rank 4, the agents' own).

**Proved (draft law)** on tosh: each call returns, respects the stack and calling convention, and meets its
functional and memory footprint clauses. [Parse](laws/parse.aarch64.ilk.lean) writes only the packed state and
verdict, [slots](laws/slots.aarch64.ilk.lean) only the count of serving slots. [Render](laws/render.aarch64.ilk.lean)
reads only its template and writes `render t c` plus a zero byte for any two unsigned 64-bit register values.
Parse and render assume the loader puts their literal tables in data memory at the corresponding code addresses.
Render requires disjoint output; parse reads its table before the final stores and only requires the two output
words to be disjoint from one another.
These clauses rule out copying request data into a response in the cells. The
[post-setup proof](#from-the-count-to-the-wire) checks the arguments and the bytes sent by the loop.
All [24 blind mutants](laws/proof_mutants.result.json) were rejected.

**Closed laws** (Lean, `ilk prove proto/tick.ilk` 4/4 lean-ok on tosh; axioms `propext`, `Quot.sound` or none). These are
facts about the law's own definitions, not about any machine code:
- `split_any_way`: `feed st (a ++ b) = feed (feed st a) b`. The verdict depends on the bytes alone, however reads cut them.
- `verdict_range`: every state has one of the four verdicts.
- `render_length`: every update is 47 bytes, whatever `t` and `c` are. `render_chunk`: every update is one RFC 9112
  §7.1 chunk.
- 28 worked examples, checked by the kernel evaluating them (`decide +kernel`, admitted as A-0012). 14 are verdicts
  (served, bare CR, bare LF, other target, HTTP/1.0, lowercase method, query, empty lines, pipelined, binary, ...), 5 are exact bytes
  (`render`, `head`, the 404, hex sizes), 1 is the slot table, and 8 are whole traces the loop law must accept or
  reject: a normal exchange; an echo, a wait while a chunk is owed, a wrong count, a slow client kept open, the page
  sent to a 404 request, a close with no reason and a foreign system call (`mmap`) are each rejected; with 4 loops a chunk
  may count other loops' clients but never fewer than its own.

**Tested** (conform against the reference on tosh, 13 of 13 checks; xcheck; Chromium):
- `Wire`: each client receives a prefix of what it is owed: nothing, the 404, or `head` and then the chunks of
  consecutive ticks. Checks page, split, 404, undecided, limit, binary, drop, many, storm.
- No echo: 200 random binary requests (some carrying `<script>alert(1)</script>`) and 13 crafted non-served ones get
  exactly the law's bytes.
- `SplitInvariant` on the wire: two requests cut at every byte, and sent one byte at a time (293 connections).
- `Limit` and `DecidedBy classify`: a request of exactly `R` bytes is served, `R + 1` gets the 404, and `R` bytes with
  no end get the 404. The kernel cannot evaluate 16 KiB, so these are tested and not proved.
- Count (`tickCount`, `exact`) and render once: 2000 clients at once all get the same chunk at each tick, counting 2000.
  Afterwards a lone observer counts 1.
- `AtMostN`: with a cap of 100, client 101 is closed with nothing sent, and a new client is served after one leaves.
- Drop of a slow client (`mustClose`, a send not taken whole): a client that never reads was dropped after 94 s. A
  reader beside it never waited more than 1.003 s for an update.
- Age-out: unfinished requests get nothing and are closed at the 5th tick (4.3 to 4.6 s after connecting).
- Never waits for a client, never exits: 4000 connections opened and closed every way (immediate close, partial
  request then close or RST, full request then close or RST, 404s). An observer's updates never came more than 1.001 s
  apart, the count went back to 1 (no slot leaked), and the server still served afterwards.
- Period (tested only): updates arrive 1.0 s apart, and the time is within 1 s of the host's clock.
- `Timely` (tested only): with 2000 clients spread over the 8 ports, one tick's chunks all arrived within 27.8 ms, under
  the law's 80 ms for 2000 clients (`lateBase + n · latePer` = 50 ms + 2000 · 15 µs).
- The loop law on a real run: the reference's 87-step trace from a scenario (served, 404, aged out, hang-up,
  pipelined, split across a tick) satisfies `kernelOk` and `follows N exact` in Lean. Three mutated copies (count + 1,
  one page byte changed, the listener closed) are rejected.
- The bytes and the verdicts: Lean's `head`, `notFoundResponse` and `render` on 5 samples, and `classify` on 421
  requests, equal the reference's and conform's own copy.
- A browser renders it: headless Chromium 158 shows the time changing and the count 1. The page stays `loading`,
  because the HTML never ends, and only one `<script>` element remains, because each update removes itself.

**Assumed**: the kernel contract below (K-*), and for the loop proof, the AArch64 model and the machine binding
(HOOKs in the law files). Time is in no model, so the period and `Timely` can only be tested, never proved.

**Post-setup safety**: [exactLoop](laws/loop.aarch64.ilk.lean) derives `kernelOk`, the conclusion
of `LoopLaw 43000 exact`, `Wire` and `AtMostN 43000` together from the executed prefix. This
leaves a whole-server proof label and `DecidedBy classify` in general open.

### Whole-program gate: `TickLinuxA64V1`

The [checker profile](../../ilk/labels.toml) fixes one binary, one listing and one
pre-proof Lean environment. [The driver](../../ilk/prove.py) declares the required
type before reading implementation proofs. The final kernel check has type
`checkedProgram : TickLinuxA64V1`; both that theorem and `wholeProgram_proof`
go through the axiom audit. A theorem about a returning BL, or even a proof of
`postSetupLoop` alone, cannot supply this type.

| Required conjunction | Scope |
|---|---|
| `loaderBound`, `setupBound`, `setupWitness` | [Process entry](#from-process-entry-to-l5), checked failures and success reaching a continuing loop |
| `postSetupLoop`, `loopProgress`, `loopFootprint`, `noExit` | Every reachable cut, nonempty replies, every permitted reply, real internal successors, mapped accesses, outside-arena frame and syscall whitelist |
| `exactLoop`, `slowDrop` | Contract traces, wire prefixes, live-client count and close on a short chunk send |
| `trapBound`, `nextWaitBound` | [Bounded progress](#progress-at-the-next-instruction) through internal steps and normal returns |

These are the precise [draft terms](laws/loop.aarch64.ilk.lean), including the
entry/fd restrictions below, K-regs, the [Linux contract](#trace-and-syscall-assumptions)
and `kernelReply`. K-block supplies the peer-I/O interpretation of nonblocking
calls. K-ready, scheduling, successful delivery and time bounds are not conclusions.
Setup may terminate on an error. Only the successfully initialized service is
nonreturning.

`ilk status` reads the local proof receipt. `lean pass (draft law)` means that
Lean checked the conjunction under those assumptions. **No whole-server rung**
is awarded: a new verdict requires [cross-family admission](../../ilk/lean/ADMISSIONS.md).
The proposed `proved (draft law)` would apply to this exact Linux AArch64 image
and contract only. It would neither ratify the law nor grant any cell credit.

The [word extractor](laws/loop_words.py) is the independent check pairing the
two file hashes with the generated word lists. Run it before reviewing **any**
pin change. The environment hash includes the full header of the generated
proof through its last law, including embedded words, callee laws and all
operation definitions. A model or law change requires review of the pins.
Proof source edits require replay. `prove`, reuse, merge and `status` compare
the current identities and recorded obligations. The ledger is trusted local
checker output, not signed evidence from another party.

### From process entry to L5

The [setup binding](laws/loop.aarch64.ilk.lean) uses the same word indices as the loop.
[loop_words.py](laws/loop_words.py) compares the listing with the shipped file, checks the
ELF header, entry and all three program headers, and emits the setup, exit and data words
beside the loop and cells. Run it separately before `ilk prove`: the Lean gate checks the
generated terms, not the ELF loader. [A-0017](../../ilk/lean/ADMISSIONS.md#a-0017-2026-12-12-admit-isa-setupexec-exact-aarch64-words-lib)
adds 31 exact words to the trusted setup executor. [loop_boot.py](laws/loop_boot.py)
supplies proof hints; Lean checks fetch, execution, access range and syscall arguments.

`processEntry` assumes Linux mapped the RX bytes at the linked addresses, zero-filled
the RW arena and entered at `0x4000e8` with SP at or above the arena end. Registers,
flags and other memory are arbitrary. `loaderBound` checks the parser and renderer
tables, both response payloads and every initially vacant slot. Setup CPU accesses
stay in arena offsets [1040,1248); the only kernel write is a 16-byte timespec at +1040.

`bootPlan` assumes fds 0–2 occupied, no others inherited, lowest-free allocation and
the Linux effects of the specified calls, including the new limit, socket options,
binds on ports 8080–8087, listen, timer arm and successful ADDs. Open lists track
server fds only. Returns preserve memory and registers except for x0, PC and the
clock output. The model requires a successful realtime sample (any seconds and
0–999999999 nanoseconds): word 86 **ignores errors** and an unsuccessful sample is
outside the theorem. The first delay is 1,001,000,000 minus the sample's nanoseconds,
normalized into seconds and nanoseconds; the interval is one second.

`setupBound` requires the successful continuation at every call and, except for the
clock, a path for every sign-bit-set error through words 324–326 to `exit_group(1)`.
There is no return from that trap in the model. Nonconsecutive allocation is excluded.
The successful path takes at most 600 completed setup transitions, including syscall
returns. `setupWitness` uses one entry for both a denied limit change and success:
listeners 3–10, epoll 11, timer 12, initial watches `[12,3,4,5,6,7,8,9,10]`, and
arbitrary finite loop extensions. This measures neither kernel time nor readiness.

### Post-setup proof boundary (2026-12-12)

The [draft Linux/AArch64 binding](laws/loop.aarch64.ilk.lean) is for the one-loop ELF at cap **43,000**.
[loop_words.py](laws/loop_words.py) checks the shipped ELF against the listing and the three embedded Lean cell
terms. Its word numbers start at zero at `0x4000e8`. Contrary to the original task offsets, L5 is word 137 and
L17 is 324: 324–326 are the setup error exit, not part of the loop. The instruction immediately before L5
initializes x25. The executable loop slice is [137,324). A fault or an unsupported word is a proof obligation,
not a successful termination.

**Loop precondition**, supplied by the successful setup path: execution reached L5. The image and literal
bytes are mapped read-only as built, the writable arena is `0x10000000` plus 1,060,864 bytes, the slots are
zero, x24 and x25 are zero, x26 points at arena+8192 and x27 at the arena. x19 is the epoll fd, x20 the armed
nonblocking timerfd and x21 the first of eight consecutive nonblocking listeners. These ten fds are distinct;
only the timer and listeners are watched initially, with data equal to the fd. Setup left the accept flags at
+1176 and the ADD event mask and zero high data word at +1232 and +1244. No other thread changes the descriptors,
limits or user memory. No external kill, signal handler, seccomp rewriting or debugger intervention is modelled.

**Trusted syscall interface:** `svc` treats exactly `0xd4000001` as the Linux trap at a fetched PC. `request`
reads x8 and x0–x5 before the trap (an invalid flag pattern becomes `other`); `kernelReply` constrains the
answer and `resume` returns to PC+4. This is a package-level assumption, not a new pure ISA admission.

`prefixRun` threads the open descriptors and watched set through the returned calls. Start it with the setup
descriptors above. A failed ADD leaves the set unchanged; close removes all watches for that fd even on error.
The package also gives exact-word semantics to the three BLs (relative target, x30 = PC+4, first `Returns`
of the embedded body) and the unsigned-offset LDR X (two little-endian words). These are additional trusted
ISA bindings. Counting a completed call as one step does **not** prove a return exists for every reachable call.
`controlStep` is a coarser projection: it forgets all data on these returns and after traps, retaining only PC+4.
The data-independent control checks cover both conditional successors.

`kernelBuffers` checks the raw register ranges at all twelve reachable traps, before `request` interprets
them. It reconstructs the argument instructions leading to each trap, including the two image sends.
`fixedAccess` and `secondsAccess` check the flags, ADD data word, count and clock accesses. Mapping a
buffer says nothing about the validity of its contents, in particular the accept flags and ADD event mask.

The tier law's `-- @calls parse render slots` links the three cell proofs into the same Lean check.
`completes` uses their first-return semantics at the embedded offsets. The local call preconditions are
the argument layout, bounds on fd/read length or high water, and the loader's parser and renderer literals.
For the stack check, SP must be at or above the arena end (`269496320`); use that end as the lower limit
because all three cells are frameless and their buffers are below it. `prefixSP` checks SP preservation
through completed calls as well as the loop. `prefixWater` follows the unsigned fd test and bounds x25 by
43064 even when ADD fails. `reachableCount` uses these invariants to discharge the count call at word 284.
It counts mode-2 words below x25. The [history induction](#trace-snapshots-at-the-parser-and-count-calls)
identifies the generations those words count.

`ready` in the [binding](laws/loop.aarch64.ilk.lean) uses only the entry PC, x25–27, SP lower bound,
parser table, renderer template and three setup words. `indexedAccess` tracks the event cursor, checked
client fd, allocation and tick scan through `prefixRun`. It preserves every image byte and the accept
flags, ADD mask and high data word. The low data word is mutable: `replyFrame` checks that the store
matches the actual fd before using the ADD reply frame. `reachableParse` and `reachableRender` give
first-return witnesses and the cell guarantees at words 183 and 289. The signed W guard excludes
errors and zero; the parser receives 1–4096 bytes in the full X register copied by the caller.

[loop_index.py](laws/loop_index.py) supplies a register assertion at each PC. [loop_blocks.py](laws/loop_blocks.py)
regenerates the Lean proof. Each row checks the fetched instruction and proves that every successor establishes
its own assertion. The induction covers all 187 words, including both edges of conditional branches.
The generators are outside the trusted base. [loop_mutant.py](laws/loop_mutant.py) regenerates the decode
for changes to read dispatch, the close path, unsigned fd guard, ADD data address, x24 increment,
count load and serving-client branch. Replacing the first word at L5 by `b .`
also tests rank descent at a reachable self-branch. Word 455 changes the first
response byte from `H` to `I`; the loader proof must fail in `loadHead`.
Pass one word index to the script to run only that negative control.

### Progress at the next instruction

[loopProgress](laws/loop_progress.lean) starts from `ready`, with arbitrary initial open and
watched lists. At **every** reachable prefix it constructs another step of `prefixRun` and
extends the original run. This strengthens `controlProgress`: at an embedded BL it uses a
first return of the actual target, and at the seconds load it uses the eight-byte access.
It checks the external word's site against the fetched code before using those results.

At a trap the proof establishes the user buffer bounds and excludes `other` **before**
selecting a reply. The result relation is inhabited: a zero timespec witnesses the clock
case and `-EINTR` witnesses the other cases in the model. Every `kernelReply` can resume
via `svc`. The witnesses establish consistency of this abstraction; they do not predict
which errors Linux can actually return. To apply the step to a running process, the
kernel must return normally under the [syscall assumptions](#trace-and-syscall-assumptions).
In particular a wait for readiness may stay pending indefinitely.

[loopFootprint](laws/loop_frame.lean) checks data permissions at every reachable
`traceStart` prefix. Ordinary loads and stores and both halves of the seconds load
stay in the arena. The full first-return logs of the three embedded calls allow
reads from the arena or image and stores only to the arena. `userBuffers` checks
the raw syscall arguments, including the two read-only image sends. Every internal
step and permitted kernel return preserves **every byte outside the arena**, as
does the whole prefix. Instruction fetch uses the separate immutable code lists.

[postSetupLoop](laws/loop.aarch64.ilk.lean) combines these results with `exactLoop`,
fetch safety, syscall identity and the nonblocking send flags. From **each** cut state
and its current fd and watch lists, the run can extend by any finite number of loop
steps. The [nonvacuity witness](laws/loop_witness.lean) constructs a `traceStart`
state with epoll 3, timer 4 and listeners 5–12, then executes seven instructions and
a successful wait reporting the timer. Its data memory places the specified response
bytes and tables at their required addresses. This proves consistency of the entry
conditions; it does not derive them from the loader or the setup instructions.

An extension of length `k` counts loop steps, including each completed BL as one.
It need not contain `k` syscalls. [trapBound](laws/loop_bound.lean) gives a separate
bound: from every reachable `ready` cut, a trap is reachable within 2,000,000
internal transitions, and **every** internal path spends at least one unit of
`loopFuel` per step. At words 154 and 295 the event and scan cursors start
strictly below their limits and advance by one, paying for the back edges. The
[generated obligations](laws/loop_rank.py) check both branch outcomes against
the actual decoder. This is a loose bound on model steps, not an instruction
count inside the callees or a latency estimate.

### Progress to the next wait

[nextWaitBound](laws/loop_productive.lean) applies at every `traceStart` cut.
It reaches an `epoll_pwait` trap for the setup epoll fd with capacity 64.
If already there, the distance is zero; **after any permitted return** from
that wait, the bound applies again to the following wait. `waitWithin` requires
a successor at every non-wait node and covers every successor, including errors.

The decreasing quantity is `(100000 - sinceWait) × 2000001 + loopFuel`.
The [wake invariant](laws/loop_wake.lean) reserves at least one call at every
non-wait trap, even for the mandatory clock and accepted-fd operations that
`wakeCheck` exempts. A return spends one reservation, more than enough to
reset the internal rank. The resulting ceiling is **200,002,100,000 loop
transitions**. It is deliberately conservative.

For execution on Linux, assume the process continues to take steps and each
intervening syscall returns normally under the [syscall contract](#trace-and-syscall-assumptions).
The proof stops **before** the wait returns. It implies no readiness, successful
I/O, delivery, scheduling deadline or elapsed-time guarantee. The
[nonreturning gate review](../../.tasks/task-tick-prove-loop.md#nonreturning-gate-review-2026-12-12-0a20677)
separates these results from whole-server evidence.

### Open clients and occupied slots

`clients` counts open generations, including an fd returned by accept **before** the loop tests the
cap. The epoll watch list is different: a failed ADD leaves the fd unwatched, but the code still
installs the slot. `generations` proves that close retires the current generation even on error and
that a later accept on the same number starts with an empty history.

`balance` describes the state **on entry** to a word. Normally x24 is the open-client count, and
mode 1 or 2 identifies exactly the open clients. The exceptions explain why the cap on open fds
has one extra place:

| Words | Difference from the ordinary state |
| --- | --- |
| 236–237 | Negative accept result: no change. Success: one extra open fd. |
| 238–255, 267–268 | The new fd has no occupied slot yet. At 268 the loop closes it without decrementing x24. |
| 256–261 | Its mode word is installed; x24 still needs the increment. |
| 220–221, 321 | The kernel released the fd; the slot and x24 still include it. |
| 222, 322 | The slot is clear; x24 still needs the decrement. |

`liveBalance` proves the table above, x24 ≤ 43000 and `AtMostN 43000` (≤ 43001 open clients
on every trace prefix). `excessClose` sharpens the latter: **at any reachable syscall with more
than 43000 clients**, the instruction is word 268 and the request closes the extra fd, whose
mode is still zero. This is a safety property; no scheduling or eventual-return assumption.

`countLive` proves every live fd is below x25 at word 284. Every first return of the count body
writes the number of open generations whose mode is 2, bounded by x24.

These results use `vacantStart` (`ready`, x24 zero and zero mode words below 43064), distinct
setup descriptors and `prefixRun` from those descriptors. Initial watches are arbitrary. The
[state proof generator](laws/loop_state.py) checks the current mode before treating an event as
live; a stale event does not establish membership. `kernelOk` follows from the run. The syscall
contract below supplies fd freshness and the bound on successful accepts.

### Trace snapshots at the parser and count calls

The [route induction](laws/loop_route.py) proves which syscall produced the data at each call.
At 183, `parseInput` identifies the last event as a read from the current generation of x28.
The bytes returned are exactly the bytes at the parser's buffer, with the length in x3.
`parseTransfer` applies the embedded parser to those bytes and the packed entry word, preserving
every age and every other parser word. At 284, `countClock` identifies a successful clock event
and proves that every live generation's age advanced by one, with `got` and `served` unchanged.
The slot scan has yet to apply that tick to waiting clients.

`freshAllocation` starts at reachable word 253. The current generation has no reads, sends,
hangup or ticks. The nine allocation instructions overwrite the old parser state and age,
including when the same number was used before. `setupSurvives` shows that no setup fd
becomes a client and that x20 is preserved. With x20 initially naming the timer, the
eight-byte timer read is disjoint from all client reads.

`generationIO` characterizes the first successful send and later sends. A whole header makes
`served` true before word 202 sets mode 2. A positive read after the header or a short chunk
can make `served` false while the client remains open. The [serving task](../../.tasks/task-tick-loop-serving.md)
therefore compares modes with `served` at a stable snapshot.

`serviceStart` adds two facts to `vacantStart`: x20 names the timer and the 449 bytes at
`0x400804` equal `Tick.head`. With distinct setup descriptors and arbitrary initial watches,
[walkHistory](laws/loop_history.lean) follows one fd through every prefix. The [rows](laws/loop_history.py)
apply to any fd below 43064. They use the prefix already executed to recover the checked
registers, client list and syscall arguments. The induction starts with no clients.
Only the fd being processed can have a transient parser or send mismatch.

- `parserHistory` at 183 relates the packed word to the history **before** the final read.
  Feeding its actual payload gives the state for all bytes of this generation. Pending
  requests and EAGAIN return to the loop with the waiting invariant restored.
- `waitingFrontier` gives the current age at words 137, 149, 171 and 280. At 291, waiting
  fds below x15 are current; the rest lag by one clock. While the cursor advances, x16
  identifies the fd still being processed. A fifth tick takes the close path.
- `servingSnapshot` at 284 identifies the exact list of mode-2 clients with the live list
  filtered by `Tick.served` **immediately before the clock**. Every first return from
  the embedded count writes `Tick.tickCount` for that trace at `268436480`.

### From the count to the wire

`traceStart` adds the epoll register, eight consecutive listeners starting at x21, setup fds
below 43064, and the 101 literal 404 bytes at `0x4009c8`. These results start with the timer
and listeners watched. The [prefix induction](laws/loop_trace.lean) recovers the earlier
invariants from the actual run, without a `follows` premise.

- `exactScan` follows the clock and count through both loads and the render call. At 315
  the requested bytes satisfy `tickChunkOk exact` and the fd owes this chunk. The
  [scan rows](laws/loop_trace.py) keep a frontier: every previously served fd below it
  has had a send attempt; ahead of it, service is unchanged and no send has occurred.
  A short write counts as an attempt, not a full delivery. At 144 and 274 no chunk is owed.
- [clientDuties](laws/loop_duties.lean) checks eligibility at the client read and identifies
  the first bytes due at both response sites. At wait, no client owes a close, first
  response or chunk.
- [generationWire](laws/loop_wire.lean) derives `kernelOk` and `Wire` for every fd at every
  prefix. A stream that can still be extended covers a suffix of ticks, possibly with the
  last tick still pending. The next clock requires the previous scan to have discharged it.
  Close preserves the byte prefix; reuse starts an empty history. `delivered` counts only
  bytes accepted by the kernel. Actual receipt uses K-wire; scheduling and latency are separate.
- [immediateDuties](laws/loop_order.lean) shows that word 144 requests the setup epoll fd and
  `busy` is false. Exactly an eight-byte timer read requires the clock next. A newly accepted
  fd requires ADD or overflow close; these three immediate calls satisfy `allowed`.
- [closeDuties](laws/loop_close.lean) checks the reason at both ordinary close sites. In
  particular, on the serving path EAGAIN differs from a positive read: another byte changes
  the verdict to `drop`, while EAGAIN leaves the generation alone.

[traceReduction](laws/loop_follow.lean) proves `follows 43000 exact` **equals** `wakes` on every
prefix. [exactLoop_proof](laws/loop_exact.lean) discharges that last check. Its induction
starts with only the setup watches. At a trap it proves the wake check from the current
state, uses `reduceCall` to obtain `allowed`, then updates the watches. In particular the
proof that an ADD watches a live generation uses the call just checked.

The [wake invariant](laws/loop_wake.lean) relates the unread suffix of the returned batch
to the event words at arena + 16·i + 8. Every untouched fd is in that suffix or in hand.
Closing a client counts as attending to it even if the fd is reused before the cursor gets
there. An error from wait resets the call counters but preserves attendance for the last
successful report.

The [instruction rows](laws/loop_wake.py) reserve 128 calls per remaining event (64 accepts
plus ADD or close), and 87,000 extra for the one possible timer event (read, clock and at
most two calls per fd below 43,064). Even a full batch fits in 100,000 calls, below
`wakeMax 8` = 132,290. Distinct reported listeners and x16's limit of 64 give the separate
512-accept bound. These bounds count completed calls, not time to the next wait.

The [trace task](../../.tasks/task-tick-loop-trace.md) records the negative controls:
`changedCountOrSkipped` checks two kernel-valid traces and the machine mutants change
words 288 and 298, regenerating the instruction proofs in each case.

### Trace and syscall assumptions

`Wire` classifies the request bytes read before the connection's first send. At `e9dfe97` it used the final
verdict, which forbade an already-sent header after a later byte made the connection `drop`. The checked
`ex_late_byte` in [the trace law](laws/loop.ilk.lean) demonstrates that case. Later reads still affect close.

- **K-regs:** on normal return only x0 changes among the integer registers; `-errno` is in −4095…−1. The
  binding also preserves SP, flags and SIMD state. **K-mem:** on valid mapped buffers the kernel writes the
  returned read bytes, events (arm64 stride 16, fd at +8), or timespec and nothing outside that result. Errors
  here leave memory intact. These assumptions do not establish that the program supplied a valid address.
- **K-nofile:** successful `accept4` returns a fresh fd below the unchanged soft limit 43064 (Linux
  `getrlimit(2)`, RLIMIT_NOFILE). The table has 65600 slots. Allocation is direct indexing; no search law
  applies. A failed epoll ADD does not create a watch; the listing initializes the slot even then.
- **K-watch:** the single epoll set reports a batch of distinct registrations that were watched at the wait;
  no duplicated file descriptions or aliased data. An event may go stale during processing. `epollWait` here
  means arm64 `epoll_pwait` (22), low 32 timeout bits all ones, null sigmask, sigset size 8. **K-clock** assumes
  a successful realtime query with nonnegative signed seconds, since the loop ignores the return code.
- **K-block** concerns waits for peer I/O, not scheduling time. It applies to nonblocking descriptors and
  nonblocking sends with SIGPIPE suppressed; the program must establish the flags. **K-ready**, timer progress,
  scheduling fairness and eventual delivery are separate liveness assumptions. Timer phase (next whole second
  plus 1 ms), lateness and the empirical cap are not safety theorems. Short sends and resets do not guarantee
  receipt of every byte accepted by Linux; wire delivery additionally depends on K-wire.

## The system-call contract

The loop's proof assumes it, and it is trusted the way the AArch64 semantics are. Base:
[IlkLean.Linux](../../ilk/lean/IlkLean/Linux.lean). `kernelOk` is the part a trace can show: accept4 returns a fd that
is not open (K-fd); read returns at most `max` bytes; epoll_wait returns between 1 and `max` open fds; sendto accepts
at most what it was given; any call may fail with an errno. The rest is named in words:

| name | assumption |
|---|---|
| K-block | Only epoll_wait may block. Client sockets come from accept4 with `SOCK_NONBLOCK`, sendto passes `MSG_DONTWAIT`, and the listener and timer are nonblocking (`err 11`, EAGAIN) |
| K-wire | The peer of fd f receives exactly `b.take n` of each `sendto f b → ok n`, in order, and nothing after `close f`. `MSG_NOSIGNAL`: EPIPE, no SIGPIPE |
| K-recv | A connection's reads return, in order, the bytes its peer sent. `bytes []` is end of stream |
| K-ready | Level-triggered epoll reports a readable or hung-up fd, and reports it again later while it stays readable |
| K-timer | The timerfd (CLOCK_MONOTONIC, period 1 s) becomes readable once a period, and an 8-byte read returns at least 1 |
| K-clock | `clock_gettime(CLOCK_REALTIME)` gives `tv_sec ≥ 0` |
| K-close | close releases the fd even on error, and removes it from the epoll set |
| K-mem | Each call writes only to the buffer it was given, within its size, and reads only its input buffers |
| K-fd | accept4 returns a fd not open in the process (checked by `kernelOk`) |

What [io_uring would add](../../ilk/lean/IlkLean/Linux/Uring.lean), kept separate so the speed work can weigh its proof
cost: **U-enter** (`io_uring_enter` takes K-block's place), **U-op** (each operation keeps its call's contract, with
the result in its CQE), **U-order** (sends in flight together are unordered, so at most one per socket, or linked),
**U-buffer** (a send's bytes must not change until its CQE, so a shared chunk can be rewritten only after every send of
the tick completes), **U-dontwait**, **U-cq** (the ring has room for everything in flight), **U-mem** (the rings are
memory both sides write, which the machine model does not have yet) and **U-kernel** (Linux 5.6 or later, not
disabled). Its `completed` maps an io_uring trace back to a base trace, so `Wire` carries over. The io_uring loop
monitor is not written.

## Designs the laws allow

The loop law covers one event loop with its own listener, epoll instance and timer. `LoopLaw cap shown` takes the
design as two parameters:
- **One loop**: `LoopLaw cap exact` (shipped cap 43000, design ceiling `N`). The count each chunk carries is exactly this loop's count of clients being served.
- **k loops, one per core, each with its own `SO_REUSEPORT` listener on every port**: each loop keeps `LoopLaw (N / k) (among k)`.
  A chunk may count the other loops' clients but never fewer than its own (`ex_among`). The exact sum, with each loop
  publishing its count in shared memory, is a law for that design to add.
- **io_uring batching**: its trace is submissions and completions. The base laws carry over through
  `Uring.completed`, but the loop monitor for it is not written (above).
- **Render once** holds in every design: all chunks of one tick are the same bytes (`tickChunkOk`).

The laws a client can observe (`Wire`, `AtMostN` and everything conform checks) do not depend on the design.

## Decisions, each with its reason

| decision | value | reason |
|---|---|---|
| clients at most | `N = 65536` in all (with k loops, `N / k` each). The AArch64 server's one loop takes **43 000** (`LoopLaw 43000 exact`, a design choice the law's `cap` parameter allows), because one A53 loop reaches about 45 000 clients in a period ("Speed on renegade") | Tens of thousands fit in 4 GB. The server keeps 12 bytes per slot (768 KiB), and an idle TCP socket costs the kernel a few KiB, so 65536 sockets use well under 1 GB. The count fits 5 digits. Setup raises RLIMIT_NOFILE to N + 64 or refuses to start |
| update period | `T = 1 s` (timerfd, CLOCK_MONOTONIC) | The time is shown to the second. A late timer is read once, and its tick renders one chunk |
| request limit | `R = 16384` bytes, request line and header section together | Node's default limit, so the comparison is fair. RFC 9112 §3 recommends at least 8000 for the request line alone |
| unfinished request | closed with nothing sent at its `A = 5`th tick (4 to 5 s) | Bounds what a client that never finishes (slowloris) can hold. A browser sends its request in one packet |
| what is served | exactly `GET / HTTP/1.1` CRLF, any header section, the empty line, nothing after | The smallest useful request. Only HTTP/1.1 (`HTTP/1.1` is case-sensitive, §2.3), because §6.1 forbids a chunked response to HTTP/1.0. No query string and no absolute-form |
| what is not | one fixed 404 for everything else (`Content-Length: 10`, `Connection: close`, `not found\n`), then close | One constant, nothing taken from the request. See the deviations below |
| when the 404 is sent | when the header section ends, or at `R` bytes | The client has stopped sending by then, so the close is a FIN and the 404 arrives. A close with unread bytes is a reset, which may lose it |
| line endings | CRLF only. A bare CR is a byte of its line; a bare LF ends nothing | §2.2: a recipient MAY take LF alone, and a bare CR is to be rejected or replaced with SP. Replacing it costs nothing |
| a byte after a request to be served (pipelining), or any later byte, or end of stream | close | The response never ends, so a second request could never be answered. And a read that returns anything is how a hang-up is found |
| hang-up | a read returns 0, or an error other than EAGAIN | Events are hints; a read decides. So an event for a fd that was closed and reused does no harm |
| a slow client | dropped when a send is not taken whole; no per-client output buffer | Fixed memory, and nobody waits. The only slack is the kernel's buffer: `SO_SNDBUF = 4096` on the listener, inherited and doubled by Linux to 8 KiB. A client may fall 8 KiB plus its own receive buffer behind (measured: 94 s). A setup choice the speed work may tune: no law depends on the size |
| over capacity | accept, then close at once with nothing sent | Leaving clients in the backlog would let it fill with clients that cannot be served. A browser shows a connection error |
| sending | `sendto(fd, b, len, MSG_DONTWAIT \| MSG_NOSIGNAL)` | Nonblocking whatever the fd's flags, and no SIGPIPE to handle. A `write` design must ignore SIGPIPE at setup |
| the head | `200 OK`, `Content-Type: text/html; charset=utf-8`, `Transfer-Encoding: chunked`, `Cache-Control: no-store`, `X-Content-Type-Options: nosniff`, then the page as the first chunk, in one send | The charset in the header means the browser renders without sniffing. Nothing is cached. One send, so the head is whole or the client is dropped |
| the page | 297 bytes: `#t` and `#n`, and `t(s, n)`, which shows `new Date(s*1000).toLocaleString()` and `+n` and then removes the `<script>` that called it | The browser shows local time without the server knowing the zone, and the DOM stays one script long however long the page runs |
| an update | `<script>t("TTTTTTTTTT","CCCCC")</script>\n`: time mod 10^10 and count mod 10^5, zero-padded strings, so every chunk is 47 bytes (`29` CRLF ... CRLF) | Fixed width makes the render cell 47 constant bytes with 15 digits written in. The numbers are strings because `0010` is an octal literal in sloppy-mode JavaScript |
| the count | clients being served at the tick: head sent whole, not closed. Clients still sending their request are not counted | "The number of connected clients" a page shows to people. A half-open connection is not a client yet |
| render once | every chunk of one tick is the same bytes | The fast designs send one buffer to everyone |
| ports | 8 listeners, 8080-8087, all in the one loop (with k loops, each loop has its own `SO_REUSEPORT` listener on every port) | One client address reaches only about 17,000 connections to one port (Linux's ephemeral ports, less TIME_WAIT; measured by the baseline lane), so a load generator spreads its clients over 8 ports. A server that listens on one port tops out there, whatever its own limits |
| lateness | `Timely n late`: `late ≤ 50 ms + n · 15 µs`, with `n` the clients this loop serves at the tick; tested, not proved. **Proposed (2026-12-11, not applied):** a per-host constant, 21 µs on the A53, under a stated clock condition ("Speed on renegade") | A loop that sends to its clients in turn makes the last one `n` sends late, so a fixed bound would fail every correct server at some size. At 15 µs per client one loop reaches all `N` within one period, and `k` loops have `k` times the room. A black box sees only the spread of one tick's arrivals, a lower bound on lateness |
| per wake-up | read 4096 bytes, at most 64 events, at most 64 accepts, at most `wakeMax` calls between two epoll_waits | Level-triggered epoll brings the rest next time. The bound is how "never stalls" is stated |
| listeners | IPv4 `0.0.0.0`, backlog 4096, `SO_REUSEADDR` (the reference takes `--port` and `--nports`) | Minimal. IPv6 would double the listeners. 4096 is Linux's somaxconn |

### Where tick departs from RFC 9112, and why

- §3.2: "A server MUST respond with a 400 (Bad Request) status code to any HTTP/1.1 request message that lacks a Host
  header field". tick does not read header fields, so it serves `GET /` without Host. Checking Host would mean parsing
  field lines, and the response depends on nothing they say.
- §3: "Recipients of an invalid request-line SHOULD respond with either a 400 (Bad Request) error or a 301". tick
  sends its one 404 instead. A single constant response is part of the no-echo law. §3 also has a 501 for an unknown
  method and a 414 for a long target, and those get the 404 too.
- §2.2: "a server that is expecting to receive and parse a request-line SHOULD ignore at least one empty line (CRLF)
  received prior to the request-line". tick does not, so a leading CRLF gets the 404. A browser never sends one:
  "An HTTP/1.1 user agent MUST NOT preface or follow a request with an extra CRLF".

What tick does follow, and where the RFC says it (RFC 9112, rfc-editor.org text, sha256
`e4f426ba…d8937`, fetched 2026-12-11):
- §3: "request-line = method SP request-target SP HTTP-version". tick matches one request-line exactly, byte for byte.
- §2.1: "HTTP-message = start-line CRLF *( field-line CRLF ) CRLF [ message-body ]". A request ends at the empty line.
- §2.2: "A recipient of such a bare CR MUST consider that element to be invalid or replace each bare CR with SP".
- §7.1: "chunk = chunk-size [ chunk-ext ] CRLF chunk-data CRLF", "chunk-size = 1*HEXDIG". tick never sends the
  `last-chunk`, so the body never ends.
- §6.1: "A server MUST NOT send a response containing Transfer-Encoding unless the corresponding request indicates
  HTTP/1.1 (or later minor revisions)."

## The AArch64 server (2026-12-11, untuned first version)

Listings only: three cells under [impl/aarch64/](impl/aarch64/) and one program,
[demo/tick.linux.ilk.a64.htm](demo/tick.linux.ilk.a64.htm), that embeds them. `ilk elf` turns the program into
`bin/linux-aarch64/tick`, a static ELF of 2608 bytes: 594 words (137 of setup, 190 of loop with the 3-word exit setup jumps to, 128 of cells, 139 of the
head, the 404 and the request line as data), a read+execute segment at 0x400000 and a zero-filled read+write segment of
1 060 864 bytes at 0x10000000 (the arena). The convention is [ilk/mc/elf.py](../../ilk/mc/elf.py)'s docstring: a cell is
embedded between `<ilk-gen use="cell" src="...">` and `</ilk-gen>`, and `ilk elf` refuses the program unless those words
are the cell's own listing, so the cell's checks and proof are about the words the server runs.

- **One loop**, the simplest design the laws allow (`LoopLaw 43000 exact`): level-triggered `epoll_pwait` (arm64 has no
  `epoll_wait`; `epoll_pwait` with a null signal mask is the same call), 8 listeners on consecutive fds (setup checks),
  one timerfd. Setup: `prlimit64` to N + 64 descriptors, the listeners (`SO_REUSEADDR`, `SO_SNDBUF` 4096, backlog 4096),
  epoll, and the timer armed for the next whole realtime second + 1 ms (baseline/protocol.h); any failure exits 1.
- **Slots are indexed by fd**: 65 600 slots of 16 bytes (mode, parse state, verdict, age), so a fresh fd's slot is free
  by K-fd and alloc needs no search. The count of open clients is a register (the cap test); the count of clients
  served is the `slots` cell, run over the slots up to the highest fd seen, once per tick.
- **Render once**: at a tick, read the timer and the clock, count, render one 47-byte chunk into the arena, then walk the
  slots: each serving client gets that one buffer (`sendto`, `MSG_DONTWAIT | MSG_NOSIGNAL`; anything short of 47 drops
  it), each waiting client ages and is closed at its 5th tick.
- **Fixed memory**: the arena is all there is (no `mmap`, no `brk`, no stack use beyond the kernel's). RSS on renegade:
  12 kB at start, 20 kB with one client; under load see task-tick-a64's Evidence.
- **A client event**: read 4096 into the one read buffer; EAGAIN does nothing, 0 or an error closes; bytes go to `parse`
  (waiting) or close the client (serving: any byte after the request is a drop). A served verdict sends `head` in one
  call and marks the slot serving only if all 449 bytes went; a 404 verdict sends the 404 and closes.

[Admission A-0013](../../ilk/lean/ADMISSIONS.md) covers the last five encodings the cells needed:
`adr`, `ldrb` and `strb` with register offset, `udiv` and `msub`. Additional bindings outside the pure cell decoder:

| where | encodings |
|---|---|
| the loop | `svc`, `bl` (to the cells), `ldr` x, immediate offset (tv_sec, 64 bits) |
| [setup](#from-process-entry-to-l5) | Linux `svc`; A-0017 for `str` immediate, `ldr` immediate, `cbnz`, `tbnz`, `orr` immediate, `movk`, `sub` register |

The loop uses admitted forms where possible (`ldr w`/`str w` with a register offset, `subs w`, `mov w3, #-1`,
the accept flags loaded from the arena). See the [post-setup proof boundary](#post-setup-proof-boundary-2026-12-12)
for the separate Linux trap relation and trusted assumptions.

## Speed on renegade (2026-12-11, task-tick-renegade; untuned kernel)

Measured with no root: governor `ondemand`, the NIC's defaults. The root settings and the rerun are ready
(`baseline/tune-renegade.sh apply|undo`, `baseline/retick-tuned.sh`); every number here is the untuned half.

**Where a client's time goes**, per tick, with one loop (`baseline/tickprof.py`: `/proc` and `/sys` only, no perf):

| part | µs per client per tick | how measured |
|---|---|---|
| tick's own code (the slot walk, count, render) | 0.2 | the server's user time |
| entering the kernel for `sendto` | 0.47 | `bench/sendto_ebadf`: 10 M calls failing at the fd lookup (`getppid`: 0.41) |
| the TCP send path, inline (to the driver's queue) | about 17.5 | the server's system time (18.0 in all) less the entry |
| the clients' ACKs and transmit completions, softirq on cpu0 | 12.6 | `/proc/stat` softirq; the NIC has one queue and one interrupt, on cpu0 |
| kernel memory per connection | about 4 KB of slab | `/proc/meminfo` before and during (tick's own: 16 bytes) |

At light load the `ondemand` governor runs the cores at 680 to 950 MHz, and the same work costs 27 µs per client
(47 µs measured as arrival spread by conform at 2000 clients).

**Candidates, one at a time** (`bench/variants.py`; every result in `baseline/out/`):

| candidate | result | kept? | proof cost |
|---|---|---|---|
| batching sends through io_uring | at most the entry cost, 0.47 of 18.5 µs (2.5%), before io_uring's own per-op cost | no, not built | the separate contract (`IlkLean.Linux.Uring`, U-*), a loop monitor not yet written, ring memory both sides write |
| `write` instead of `sendto` | inside the same 2.5% | no | SIGPIPE ignored at setup, and a contract line for it |
| instruction choices | user time is 0.2 µs per client (1%) | no | none |
| one loop per core (`k4`: fork, `SO_REUSEPORT`, counts shared through one page) | 10 000 clients: p99 154 ms against 266. 40 000: 26 connects failed, 6889 clients short, p99 20 s | no | `LoopLaw (N/4) (among 4)`; the shared page as memory others write (the clamp keeps `among` provable loop by loop); counts lag up to one tick (conform's exact checks fail right after a client leaves) |
| loops pinned (`k4pin`, `k3pin` off cpu0, `k2pin` on cpus 2-3), two loops (`k2`) | `k2`: p99 at 40 000 468 ms against 764, but 80 connects failed, 55 short | no | as `k4` |
| one loop pinned off cpu0 (`v0pin3`) | the same as unpinned (the scheduler already kept it off cpu0) | no | none |
| **one loop capped at 43 000** | offered 50 000 and 65 000: 43 000 served on time, the rest refused at once, against 56 635 of 60 000 short uncapped | **yes** | none: `LoopLaw 43000 exact` is an instance of the existing law; RLIMIT_NOFILE is cap + 64 |

**Why more loops lose here.** Every send makes an ACK come back, and renegade's NIC receives on one queue drained by
cpu0. One loop sends at about 54 000 packets a second and loses 5.8% of the inbound packets at 40 000 clients, which
TCP recovers within the second. Two loops send twice as fast and lose 40% (1.1 M of 2.7 M inbound in one 40 000-client
step): connects and chunks then wait for retransmission timeouts. Four loops also overflow the 1000-packet qdisc
(31 604 drops in one step, read by rtnetlink). The driver counts none of the inbound loss; it shows as tosh's sent
packets less renegade's received (`.link` files). RPS and a longer transmit queue (in the tune script) are the
untested remedy; the ring size and interrupt coalescing would need `ethtool`, which renegade lacks.

**Proposed `Timely` for the A53** (not applied to `loop.ilk.lean`; the decision is the intent holder's): `late ≤ 50 ms
+ n · 21 µs`, with `n` this loop's clients, under the condition that the cores run at full clock (governor
`performance`, or a load that keeps `ondemand` at the top). Basis: one loop's intact runs cost 17.2, 18.65, 18.67,
18.7, 18.75, 18.9 and 20.3 µs per client ((max lateness - 50 ms) / n, `baseline/out/*40000*`, `*45000*`, `v0cap45-*`):
21 is the largest rounded up, not a margin to pass. It is the same form, with a host's constant in place of x86's 15.
The cap follows from it: a loop meets its period only for `n ≤ (1 s - 50 ms) / 21 µs ≈ 45 200`; the server takes
43 000. Untuned, the condition fails at light load: 2000 clients spread 93.7 ms against the proposed 92 ms.

## The wire format, for a load generator (`baseline/protocol.h`)

- Request: `GET / HTTP/1.1` CRLF, any header lines, CRLF, and nothing else, at most 16384 bytes, to any of ports
  8080-8087.
- Response: `head`, 449 bytes that never change: the status line and headers, then the page as one chunk (`129` CRLF,
  297 bytes, CRLF). After that, one 47-byte chunk per tick:

  | bytes | content |
  |---|---|
  | 0-3 | `29` CRLF (0x29 = 41 bytes of data) |
  | 4-14 | `<script>t("` |
  | 15-24 | the time: Unix seconds mod 10^10, 10 ASCII digits |
  | 25-27 | `","` |
  | 28-32 | the count: clients being served at that tick, 5 ASCII digits |
  | 33-44 | `")</script>` and LF |
  | 45-46 | CRLF |

  The response never ends: there is no `0` CRLF CRLF.
- Anything else gets the 101 bytes of the 404 and a close. A request still unfinished at its 5th tick is closed with
  nothing sent.

## Running it

```sh
python3 proto/tick.ilk/laws/loop_words.py                                # check ELF and embedded words
tools/ilk-remote tosh -- ilk prove proto/tick.ilk                          # cells, examples and loop lemmas
tools/ilk-remote --no-merge tosh -- python3 proto/tick.ilk/laws/loop_mutant.py  # or post-only, or a word number
tools/ilk-remote tosh -- proto/tick.ilk/ref/conform_ref.sh                 # reference vs conform (~2.5 min; --skip slow: 1 min)
tools/ilk-remote tosh -- python3 proto/tick.ilk/ref/xcheck.py              # Lean vs reference, and the loop law on a real trace
tools/ilk-remote tosh -- python3 proto/tick.ilk/ref/mutants.py             # conform against broken servers (~12 min)
python3 proto/tick.ilk/ref/conform.py HOST:PORT [--cap N] [--remote]      # any tick server, black box
ilk elf proto/tick.ilk/demo/tick.linux.ilk.a64.htm proto/tick.ilk/bin/linux-aarch64/tick   # the ELF from the listing
tools/ilk-remote tosh -- env RUN=qemu-aarch64-static NETNS=1 proto/tick.ilk/ref/conform_tick.sh   # conform, qemu (~2.5 min)
proto/tick.ilk/ref/conform_tick.sh                                          # conform on an AArch64 Linux host (renegade)
tools/ilk-remote cake -- ilk check proto/tick.ilk                          # the cells against spec.ilk
tools/ilk-remote cake -- ilk-python proto/tick.ilk/laws/parse_bounded.py   # bounded (also render, slots); then record_bounded.py
node proto/tick.ilk/ref/browser_check.mjs http://HOST:PORT/ chromium      # a real browser
```
