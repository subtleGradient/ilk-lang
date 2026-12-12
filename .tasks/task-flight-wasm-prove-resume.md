---
id: task-flight-wasm-prove-resume
level: low
status: in-progress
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
