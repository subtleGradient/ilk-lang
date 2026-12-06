---
id: task-mayaz-weights-location
level: low
status: pending
blocked_by: []
---

# Make MayaZ-17M weights configurable and discoverable

Allow Mayaz to use weights stored outside the checkout. Preserve `MAYAZ_DATA`
and the current `golden/weights.f32` default, and add a direct override for
the packed weights file so moving it does not require moving `items.bin`.
Give reference and export tools a separate model-directory override for
the source ONNX model and tokenizer; keep the existing
`/var/lib/shared-models/decision/MayaZ-17M` location as a discovery candidate.

Use a documented search order: explicit caller path, configured override,
then known local defaults. Make the effective path visible in diagnostics.
An invalid explicit path should name the problem and how to fix it.
Reuse the same resolution rules across the live runner, Python model
loader, checks, and benchmarks instead of adding independent searches.

Done when the normal entry points work with the existing layout and with
weights in an external directory. Verify that default discovery works,
explicit overrides win, and check/build evidence is tied to the actual
weights content: moving identical bytes preserves the weights identity,
while changing the bytes invalidates evidence that used the old weights.
Document the overrides and search order.
