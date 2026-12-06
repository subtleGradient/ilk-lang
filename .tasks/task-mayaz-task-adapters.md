---
id: task-mayaz-task-adapters
level: low
status: done
blocked_by: []
---

# Improve MayaZ on specific tasks with small adapters

Keep one frozen MayaZ-17M base model and store only a small, selectable
artifact per specialization. Start with one real task and a held-out
evaluation set. Compare the unmodified model and a prompt or calibration
baseline before trying weight changes, so any measured gain is attributable
to the specialization.

Check whether the source weights can be used in a trainable implementation
that reproduces the base logits. If so, try LoRA (train and save small
low-rank updates to selected weight matrices). Compare with a small
decision-head update or sparse weight delta if either is simpler for this
model. Start with one working approach; measure quality, adapter size,
load time, memory use, and steady-state decision latency.

For the winning approach, make adapter selection explicit and reversible.
Store the base-weights identity and the adapter's format and parameters.
Reject mismatched bases and keep the original model callable with no
adapter. Show how the adapter loads through a normal Mayaz entry point
without retaining a full fine-tuned checkpoint per task.

Done when one reusable adapter improves the agreed held-out task metric
over the baselines, with its quality tradeoffs and cost recorded. If the
pilot does not improve the task, report the result and leave the base model
as the default.

## Evidence (2026-12-06, tosh: i7-7700K + GTX 1080; pilot = task-mayaz-aop-interview-finetune)

- **Trainable implementation:** `proto/adapters/mayaz_torch.py` is written from `ref/spec.py` and reads
  `golden/weights.f32`. It reproduces the onnxruntime golden logits to 5.3e-6 (CPU) and 8.6e-6 (CUDA),
  batched with padding (`adapters/parity.py`).
- **Approach:** LoRA (rank 8, alpha 16) on every Wqkv/Wo/Wi/mlp.Wo matrix and on proj_q and proj_v. Base
  weights stay frozen. The artifact is 217,088 params in an 889 KB `lora.npz` plus `adapter.json`
  (format `mayaz-lora-v1`, base `weights.f32` sha256 `839e7eeb…94a1`, targets, rank, alpha, temperature,
  task prompt, training record, npz sha256). A decision-head-only variant was not tried; it is the next
  comparison if a smaller or less invasive adapter is wanted.
- **Quality:** on held-out AOP Di/De (33 people), macro-F1 is .632 [.552, .701] vs .441 for frozen +
  calibration, .357 for frozen and .340 for majority. Paired Δ +.191 [+.069, +.297]. ECE is .037.
  Full table in the pilot task.
- **Selection is explicit and reversible:** `mayaz_ctypes.Model(adapter=DIR)`. The default `Model()` is the
  base. Loading checks the base sha256 and the npz hash, merges in memory (memfd; no checkpoint on disk) and
  uses the adapter's temperature. Mismatched base: `AdapterMismatch` (verified). Tampered npz: rejected
  (verified). The base stays callable beside it (golden 6.7e-6).
- **Cost:**
  - Load: 0.32 s vs 0.09 s for the base.
  - RSS: peak 240 MB vs 172 MB (the merge is transient); steady 175 MB vs 172 MB.
  - decide() p50: 57 ms in both, because merged weights cost nothing per decision.
  - Storage: 0.89 MB per task vs 70.7 MB for a full checkpoint.
  - Training: 2.7 min on the GTX 1080.
- **Tradeoff:** the adapter retunes the whole encoder for its question (golden logits move by up to 9.6).
  Use it only for its task; the base remains the default.
- **Tiers exercised:** linux-x86_64-x86_64_v3 (tosh, full entry_check) and linux-aarch64-t8103 (gold: adapter
  loads in 0.87 s on the shared M1, base golden 8.9e-6, adapter decision differs from base as expected). Not
  run: darwin, GPU and NPU engines. The merge happens before `mayaz_open`, so those tiers receive ordinary
  weights. The non-Linux temp-file fallback in `lora.InMemoryFile` is untested.
