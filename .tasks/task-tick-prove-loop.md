---
id: task-tick-prove-loop
level: low
status: in-progress
blocked_by: ["task-tick-prove-cells"]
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
