---
id: task-tick-prove-loop
level: low
status: pending
blocked_by: ["task-tick-prove-cells", "task-tick-loop-trace", "task-tick-loop-productivity", "task-tick-setup-proof", "task-tick-nonreturning-gate", "task-tick-nonreturning-admission"]
---

# Prove the AArch64 event loop under the system-call contract

Add `svc` to the Lean model as a call to the assumed contract, and prove the loop's laws: arena-only buffers, bounded clients, the count invariant,
no blocking on one client, never exiting. List the contract in the trusted base.

Done when the whole server is `proved (draft law)` under named assumptions, and a mutant that waits on a slow client is rejected.

## Evidence (2026-12-12, lane/tick-prove-loop)

- `ed60a16`: [word extraction](../proto/tick.ilk/laws/loop_words.py) checked all 594 words against the shipped
  ELF (SHA-256 `4f4eceb5b313edd67e34a5309abf8f4266e3ff876139be674bb6ffa24844d764`), including all three embedded
  cells against the Lean terms. At `e9dfe97` the actual L5–L17 span is **[137,324)**, not the older offsets below.
  The 187 words are the proof input. `ilk checks` on tosh matched `e9dfe97` for all six checks. `ilk align` aligned.
- `5a1d252`: [draft binding](../proto/tick.ilk/laws/loop.aarch64.ilk.lean), [proofs](../proto/tick.ilk/impl/aarch64/loop.ilk.lean)
  and [named assumptions](../proto/tick.ilk/README.md#post-setup-proof-boundary-2026-12-12). On cake the subset,
  Lean and axiom gates accepted the trap argument blocks, cap decisions, slot initialization, both free paths,
  count arguments and all send continuations. `slowDrop` constructs an EAGAIN transition and proves that every
  non-47 chunk result reaches close of the same fd in four pure instructions. These are local statements from
  arbitrary block entries; e.g. `countArgs` does not show that x25 covers all live slots.
- [Mutant](../proto/tick.ilk/laws/loop_mutant.py) on tosh: unmodified path accepted, word 318 `aa1003e0` →
  `17ffff4b` (branch back to L5 instead of dropping the slow client) rejected in `chunkPath_proof` with regenerated
  decode. This is a word mutation, separate from the closed trace example `ex_slow_dropped`.
- `noExit`, `controlProgress`, `trapReturn` on cake: for every finite reachable control prefix, fetch remains
  inside the loop, every trap has x8 in `{21,22,57,63,113,206,242}` **before** any reply, and each PC has a
  pure step or is an identified boundary. Both sides of conditional branches were checked. The control projection
  allows arbitrary register and memory changes on return from traps, BLs and the one LDR X, with only PC+4 fixed.
  It proves neither call termination nor absence of Linux data aborts (the model's memory is total).
- `eebcee6`: `nonblockingSend` establishes x3 = 16448 (MSG_DONTWAIT | MSG_NOSIGNAL) at every reachable send,
  without assuming send flags in a kernel hypothesis. `ex_late_byte` exhibits why the [draft Wire law](../proto/tick.ilk/laws/loop.ilk.lean)
  now uses the verdict at the first send, not a later `drop` verdict.
- `prefixSafety` on cake: completed prefixes with actual `svc` events project to the control proof and satisfy
  `kernelOk`. `watchAfter` records successful ADDs and removes closed fds. Exact BL and LDR X bindings are
  additional package-level trusted semantics; no new Lean axioms, subset admissions or shared ISA changes.
  `loadedClock` reassembles signed-nonnegative seconds; `parseArgs`, `renderArgs`, `promote` and `highWater`
  check local transitions, including x25 := max(x25, fd+1) on both paths with a 43064 bound.
- Rechecked the slow-client word mutation on tosh with `prefixSafety` and the embedded bodies present:
  only `chunkPath_proof` failed. The [generator](../proto/tick.ilk/laws/loop_blocks.py) is not trusted;
  each instruction lemma and the independent block postconditions go through Lean.
- `firstWait` on cake: from arbitrary registers and memory at L5, construct the seven-step prefix, witness
  EINTR, and for every permitted reply construct the eight-step prefix and prove its `follows 43000 exact`.
  The axiom gate rejected generic Nat BEq reflexivity via `Nat.instLawfulEqOrd`; the proof uses decidable
  equality directly. The full `ilk prove` reused the three current cell records and refreshed the loop record.

The [state and buffer induction](task-tick-loop-state.md) and [trace refinement](task-tick-loop-trace.md)
are checked through `exactLoop` (`e9bf706`).

### Progress and footprint (from `0a20677`)

- `1e86391`: [loopProgress](../proto/tick.ilk/laws/loop_progress.lean) extends every reachable
  prefix from `ready`. The proof exhibits a permitted reply at each trap and checks resumption
  for **all** `kernelReply` results. The clock witness writes a zero timespec; other calls
  admit EINTR in the model. An actual wait can remain pending; see the
  [syscall assumptions](../proto/tick.ilk/README.md#trace-and-syscall-assumptions).
- `f254787`: [loopFootprint](../proto/tick.ilk/laws/loop_frame.lean) covers every reachable
  data access from `traceStart`, including all BL first-return logs, both words of the
  seconds load and raw syscall buffers. Kernel and instruction steps preserve the full
  complement of the arena. Read-only response sends use the mapped image.
- [postSetupLoop](../proto/tick.ilk/laws/loop.aarch64.ilk.lean) combines these with exact
  trace safety, no exit, send flags and extensions by arbitrary finite numbers of steps
  from the actual cut state. [loopNonvacuous](../proto/tick.ilk/laws/loop_witness.lean)
  constructs the registers, empty modes, literals, a successful first wait reporting
  the timer, and arbitrarily long continuations. This does not assume `kernelOk`,
  `follows`, callable embedded bodies or the existence of a setup witness.
- Cake rejected the regenerated [slow-client mutant](../proto/tick.ilk/laws/loop_mutant.py)
  at word 318 (`aa1003e0` → `17ffff4b`) in exactly `chunkPath_proof`,
  `closeTickArgs_proof`, `line318`, `sweep318` and `visit318`.
- Cake: package aligned; `prove proto/tick.ilk --col loop` checked 92 draft laws
  including the four new results in 113.68 s with subset and axiom gates.
  `postSetupLoop_proof` uses `propext` and `Quot.sound`. Refreshed the
  [proof ledger](../proto/ledger.json). No trusted-base, gate or proof-limit change.

[Progress to observable calls](task-tick-loop-productivity.md) now bounds
every silent path to a trap and every wake to the next wait under normal returns.

The [setup proof](task-tick-setup-proof.md) derives the loop preconditions and
initial watches from process entry and checks the failure exit separately.

The [nonreturning gate](task-tick-nonreturning-gate.md) checks a composed theorem for
the pinned ELF. **Still open:** [verdict admission](task-tick-nonreturning-admission.md).
Scheduling, peer receipt and wall time are separate. No whole-server label earned.

## Nonreturning gate review (2026-12-12, `0a20677`)

[labels.py](../ilk/labels.py) uses lexical checks (`about_cell`, `tier_law_kinds`) for
the returning-cell shapes in [labels.toml](../ilk/labels.toml). A BL returning inside a
server, or text mentioning `Returns`, `footprint` and `functional`, cannot establish
that a server refines its contract. Keep this gate intact. A separate nonreturning
claim would need all of the following:

1. Bind a canonical checked statement to the actual program, entry, mappings, operation
   semantics and contract. Check its type against that fixed statement, not a name or
   tokens in the proof. Version these inputs, the subset and axiom checks, and the gate
   in the evidence identity. Reject stale or mismatched program, proof and ledger data.
2. Supply a reachable entry witness. For a whole ELF, start at process entry, account
   for setup errors and prove establishment of the loop invariant on successful setup.
   A satisfiable post-setup state alone cannot do that.
3. Cover every reachable prefix and every permitted reply. Require mapped accesses,
   a frame outside the writable ranges, no exit/fault, and a next internal step or a
   valid pending call with an inhabited return relation. Exclude vacuity from impossible
   premises, successful-run filters, and unproved atomic calls.
4. Require the trace refinement and the observable promises at that scope. A silent
   self-loop can satisfy finite safety and step availability. For a continuing service,
   require a well-founded bound to the next observable action under stated returns;
   any fairness or wall-clock promise needs its own environment model.
5. Negative controls must include empty entry/reply sets, a stuck or exiting branch,
   silent spin, out-of-range accesses and bad responses, alongside positive programs.
   Keep [ratification](../ilk/lean/RATIFY.md) separate from checking the proof.

## Inputs from task-tick-a64 (2026-12-11): contract gaps the loop proof will meet

The loop is [demo/tick.linux.ilk.a64.htm](../proto/tick.ilk/demo/tick.linux.ilk.a64.htm) (words 136 to 326: the loop, from
`wait`; setup before it is outside the loop law). What it needs that the contract and the model do not have yet:

- **K-nofile.** Slots are indexed by fd (65 600 slots). Memory safety needs "accept4 returns a fd below RLIMIT_NOFILE",
  which setup sets to N + 64 with `prlimit64`. The loop also closes at once any accepted fd at or past the slots' end;
  under `allowed` as written that close has no reason (`mustClose` is false), so either the contract gains K-nofile
  (and the branch is dead) or `overCap` gains "fd past the table".
- **K-regs.** A system call changes only x0 (Linux arm64 restores every other register). The loop keeps its state in
  x19..x28 and x12..x16 across `svc`.
- **epoll_wait is epoll_pwait.** arm64 has no `epoll_wait` system call; the loop calls `epoll_pwait` (nr 22) with a
  null signal mask and timeout -1 (`mov w3, #-1`). The contract's `epollWait` should say so.
- **Timer phase.** Setup arms the timerfd for the next whole realtime second + 1 ms; no law fixes the phase. Harmless to
  the trace law; recorded because generator lateness depends on it (task-tick-protocol-sync).
- **AllocLaw binds to nothing.** A fresh fd's slot is free by K-fd, so alloc needs no search; the slots cell is the
  count (`CountLaw`) only. Free is the one `str wzr` to the mode word in the loop.
- **Encodings the model lacks**, in the loop: `svc`, `bl` (to the three embedded cells), `adr` (head, 404), `ldr` x with
  an immediate offset (tv_sec, 64 bits). Setup only: `str`/`ldr` immediate, `cbnz`, `tbnz`, `orr` immediate, `movk`,
  `sub` register. In the cells: `adr`, `ldrb`/`strb` register offset, `udiv`, `msub` (task-tick-prove-cells).
- **The cells' contract and the Lean laws differ in one place:** spec.ilk's render `\cap` says `t ≥ 0` as a signed
  long, while the Lean `Functional (t c : Nat)` bound to x1 as a natural number covers every 64-bit value. The blind
  mutant R8 (`sdiv`) is wrong only at t ≥ 2^63 (see task-tick-a64's Evidence): the proof will reject it, `ilk check`
  cannot, and the server never passes such a t (K-clock: tv_sec ≥ 0 as a signed number). Decide which contract the
  proof states.

## Inputs from task-tick-renegade (2026-12-11)

- The design to prove is still one loop, now `LoopLaw 43000 exact`: the cap line is `mov x17, #43000` and setup sets
  RLIMIT_NOFILE to 43 064 (cap + 64), so K-nofile makes the loop's "fd past cap + 64" close dead code. No new encodings.
- If a tuned renegade brings back one loop per core (`bench/variants.py` k4), the proof needs `LoopLaw (N/k) (among k)`,
  setup's fork, mmap and prctl (outside the loop law), and loads from a page other processes write: the loop clamps each
  of them to N/k, so `among k` holds whatever it reads, and the model only has to treat those loads as unconstrained.
