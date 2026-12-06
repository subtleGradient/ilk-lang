---
id: task-mayaz-task-adapters
level: low
status: pending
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
