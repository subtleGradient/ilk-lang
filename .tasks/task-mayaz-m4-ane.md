---
id: task-mayaz-m4-ane
level: low
status: done
blocked_by: []
---

# Add a Mayaz path for the M4 Neural Engine

The [`ane` tier](../proto/mayaz.ilk/impl/ane/README.md) is empty. On `cake`,
start with Core ML and a conversion of the existing Mayaz model. Check
supported operators, shapes, precision, and CPU fallback before committing to
how much of the graph to place on the Neural Engine.

Done when a selectable Mayaz path uses the Neural Engine in a live run,
verified with Core ML runtime profiling or equivalent device evidence, and
passes the applicable decision evidence against the existing golden outputs.
Record any CPU-partitioned work and the end-to-end cost. A compute-unit
setting or successful model conversion alone does not verify ANE execution.

## Evidence (2026-12-06, `cake`, macOS 27.0.1; published unit daee8ddce17e190c, first measured at 304b30d793ade150)

- **The path.**
  - `decide_npu` is a new hardware-neutral driver column. Its `ane` cell lives in `impl/ane/`, a device tier of the
    new `coreml` backend, whose shared code holds a graph builder (`_graph.py`) instead of shaders.
  - It is selectable as `bin/mayaz golden npu`, `decide --engine npu`, `mayaz_ctypes.Model(engine="npu")` and
    `bench latency npu`. The runner offers it as `npu: ane` after `bench selftest npu` passes.
- **Partition.**
  - The CPU runs the bound `embed`, `rope_gather` and `bias` cells (padded to the bucket), then `pool` and the
    head.
  - The Neural Engine runs all seven layers, `final_norm`, the head layer and `head_norm` as one Core ML
    prediction.
  - Nothing in the graph falls back to the CPU. `MLComputePlan` puts 289 of 289 ops on the Neural Engine (L32, the
    function it plans). The trace shows every prediction as a single ANE program (`Op0`).
- **Shapes.** Eight fixed lengths (32 to 576) are functions of one multifunction package sharing its weights. Rows
  longer than 576 are refused (−1), a `\cap` precondition.
- **Precision.** fp16 throughout: weights, activations, residual, softmax, norms.
- **Device evidence.** A live `xctrace` recording (Neural Engine and Core ML instruments) of the published
  `bench latency npu` shows 1,218 ANE hardware `Prediction` intervals. That is exactly 8 warm-ups plus 22 items × 55
  calls, and each length's count matches the items routed to it.
- **Decision evidence.** `ilk check` passes `decide_npu/ane` with golden 22, golden-poisoned 22 and pairs 462: max
  |Δlogit| 1.34e-2 and 0 argmax flips, against a drafted, **unratified** tolerance of abs 5e-2 (a labeled fp16
  approximation in `\cap`). The ANE cannot meet `decide`'s abs 1e-4. A full `check` on `cake` passed all 39 cells
  before `build`.
- **End-to-end cost** (warm medians, C):
  - 0.40 ms at 23 tokens, 0.48 ms at 71, 2.56 ms at 272 and 4.86 ms at 565.
  - The ANE is busy 0.18 ms of the 23-token call and 4.24 ms of the 565-token one. The rest is the CPU partition
    and Core ML dispatch.
  - Through ctypes, `decide_npu` beats the CPU and Metal at every golden length except 272 tokens (bucket 384),
    where Metal is 1% faster.
  - `mayaz_npu_open` takes 11.0 s cold (compile into `~/Library/Caches/mayaz-ane/`) and about 0.5 s warm.
  - Details: `proto/notes/bench-latency-m4-npu.txt`.
- **Weights.**
  - `mayaz_npu_open` writes the fp16 weight file from the model handle. The shipped library carries the graph
    only (949 KB).
  - `ilk build`'s `weightcheck` confirms the C writer reproduces coremltools' weight file byte for byte.
- **Fallback.**
  - Without `libmayaz_ane.dylib`, the runner reports `npu: none`, and `golden npu` and `decide --engine npu` refuse
    (exit 2). `golden gpu` still runs on Metal (1.45e-5).
  - Without either device library, `golden cpu` runs at 8.94e-6.
  - A handle from another model returns −5, and a 600-token row returns −1.
- **Routing.** `devices=ane metal` would have sent `gpu` to the ANE under the old first-word rule. The runner,
  `bench` and `mayaz_ctypes` now find each engine's library by its driver symbol (`bench route gpu|npu`). Older
  published folders keep the old rule (checked on the M1). The general fix is queued as
  `task-ilk-engine-routing-pit-of-success`.

Not done here:
- `decide_auto` does not use the NPU. Its tolerance differs, so mixing engines needs the intent holder's call.
- Rows above 576 tokens have no bucket yet.
- The portable `darwin-arm64` folder was not republished.
