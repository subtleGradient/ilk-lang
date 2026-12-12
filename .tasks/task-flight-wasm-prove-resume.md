---
id: task-flight-wasm-prove-resume
level: low
status: done
blocked_by: ["task-flight-wasm-model", "task-flight-wasm"]
---

# Close Flight's one-node fixed-root path across chunk boundaries

Continue [the literal caller proof](../proto/flight.ilk/ref/wasm/Next.lean) at the chunk test (PC 389).
Cover both the branch back to the node loop and the saved-cursor return. Establish the loop entry
from checked `prepare`, `start`, `out` and the pass-0 path of `next`, including `0:`. Prove that
resuming after a yield does not repeat the scalar, emits the final newline and reaches the zero return.

Done when a single fixed-literal root on the [representable domain](../proto/flight.ilk/impl/wasm/README.md#checked-caller-one-fixed-literal-root)
has a checked concatenation, termination measure and footprint across arbitrary chunk thresholds,
including the exact-threshold case. Record the replay and a result-changing control in Evidence.

## Evidence — 2026-12-12

- [Resume.stream](../proto/flight.ilk/ref/wasm/Resume.lean), `cedaf27`, covers all i32 chunks for the
  four canonical no-heap fixed roots, fresh instance. [Domain, assumptions and fuel](../proto/flight.ilk/impl/wasm/README.md#checked-streams-four-canonical-fixed-roots).
  `496b54f` checks yield, newline and exhaustion; `fb2c574` and `a9f638f` establish entry; `c882508`
  composes the first call; `2d824dd` checks the bytes of each buffer. The decreasing list of nonempty
  results ends with an actual zero call. Every write log is fixed by the schedule.
- `dfbeabe`: [replay](../proto/flight.ilk/ref/wasm/prove.py) on tosh, checked `wasm:ede65051cdc2c112`,
  74 audited theorems, only `propext` and `Quot.sound`; [receipt](../proto/flight.ilk/ref/results/wasm-lit.json)
  matches. All 28 original Node traces matched. At chunk 6 for null, saving local 4 instead of 1
  (byte 1269) repeats the scalar in piece two. Lean rejects `Resume.yieldPath`; leaf and address
  controls still rejected. No general encoder label.
