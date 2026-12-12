---
id: task-tick-setup-proof
level: low
status: done
blocked_by: ["task-tick-loop-trace"]
---

# Derive the tick loop entry conditions from the shipped ELF

Bind the [listing](../proto/tick.ilk/demo/tick.linux.ilk.a64.htm), loader mappings and
setup instructions through word 136, with explicit setup syscall assumptions.
Derive [traceStart](../proto/tick.ilk/laws/loop.aarch64.ilk.lean), open descriptors and
initial watches on success, including response bytes and setup writes. Cover the
failure exit separately and show a successful path exists from process entry.

Done when Lean checks both outcomes, the setup footprint and the success witness,
and rejects a changed initialization or literal. Record any trusted-base additions.

## Evidence (from `b95e320`)

- `b466902`: [A-0017](../ilk/lean/ADMISSIONS.md#a-0017-2026-12-12-admit-isa-setupexec-exact-aarch64-words-lib)
  adds [setupExec](../ilk/lean/IlkLean/A64/Setup.lean), 31 exact AArch64 words
  outside the cell decoder. Cake compared 3,163,488 cases with hardware, zero
  mismatches. `211a7c0` refreshed nine other proof records. `ilk checks` matched
  master; the shared Lean library and subset identities changed.
- [ELF extraction](../proto/tick.ilk/laws/loop_words.py) checks the header, RX/RW
  mappings, stack flags, entry and all 594 words against the shipped file
  `4f4eceb5b313edd67e34a5309abf8f4266e3ff876139be674bb6ffa24844d764`.
  The [package assumptions](../proto/tick.ilk/README.md#from-process-entry-to-l5)
  add Linux loading, lowest-free allocation with only 0–2 inherited, normal
  syscall effects, register preservation and a successful realtime sample.
- `0a96429`: the [setup proof](../proto/tick.ilk/laws/loop_boot.lean) and
  [generated steps](../proto/tick.ilk/laws/loop_boot.py) use the actual words
  at 0–136 and 324–326. `bootTree` checks CPU accesses in arena offsets
  [1040,1248), arguments and buffers for 54 calls, the timespec split, and
  `exit_group(1)` on sign-bit-set errors at all 53 checked calls.
  `setupWitness` projects both denied `prlimit64` and success from one entry,
  with listeners 3–10, epoll 11, timer 12 and watches `12 :: [3,…,10]`,
  then uses `postSetupLoop` for arbitrary finite extensions.
- Negative control: rebuilt the ELF with word 455 `50545448` → `50545449`
  and regenerated the terms on cake. The changed image
  `240c2a7221d5188381672edea95a6c537bb3167a619afdb4760f3d49ac1e181f`
  disagreed with `Tick.head` in `loadHead` alone in the loader fragment.
  Cake also rejected [loop_mutant.py](../proto/tick.ilk/laws/loop_mutant.py)
  `455` in exactly `loadHead` in the complete proof.
- Cake `prove proto/tick.ilk --col loop`: 97 draft laws, 150.03 s, subset and
  axiom gates intact. [Ledger](../proto/ledger.json): `lean pass`, no rung.
  Tosh aligned tick and ran `ilk/test_ilk.py` (150 tests, 5 skipped, no failures).
  Cake's separate `ConsumerCheck` scaled GEMM failure reproduces on `b95e320`;
  its path and Python-dependent sharing and merge tests passed with resolved
  `TMPDIR` and the test interpreter on `PATH`.
- Outside the contract: nonconsecutive allocations, failed `clock_gettime`
  at word 86 (the code ignores its return), kernel implementation, scheduling,
  readiness, delivery and elapsed time. The 600-transition ceiling counts
  completed setup steps, not time spent inside Linux. Ratification and the
  [nonreturning evidence gate](task-tick-nonreturning-gate.md) remain open.
