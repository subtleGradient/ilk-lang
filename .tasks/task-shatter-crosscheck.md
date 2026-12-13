---
id: task-shatter-crosscheck
level: low
status: pending
blocked_by: ["task-shatter-mesh", "task-shatter-baseline"]
---

# Cross-check the same law in an independent representation

Reproduce the [bulk feedback discriminator](../proto/amtflow/RELATIVITY.md#a-regression-that-cannot-pass-with-a-passive-density-display) from independent equations. Two solvers sharing a projection or omitting the same source term can agree and both be wrong.

Compare independent representations on the same intact law, rest, wave, slip and matched random impulses. Vary supports, orientation and resolution independently. Check for spurious localization and false opening. Stop at domain exit; [surface continuation](task-shatter-surfaces.md) must separately cross-check gap and recontact.

Only agreement within frozen convergence uncertainty unlocks the runner. Localize discrepancies and reblock affected claims. Changing the constitutive law between methods is not a cross-check.
