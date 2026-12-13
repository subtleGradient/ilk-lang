# AT252 · independent flat release audit

## Freeze

Target: [AT252](AMT-NULL-TWO-LOCK-RELEASE.md), draft seen before
freeze, blob `f90f6d651b5f40c6f9b1dfaf3fbf029e0045b48d`.
Use [AT250](AMT-NULL-TWO-LOCK.md) and the [AT251 band](AMT-NULL-TWO-SIDEBAND.md)
at `b7874de`. Check the reverser against every row, exact initial
constraints, growing projection and signed field from the constitutive
law. Controls: opposite parity, reversed seed and zero seed. Require
a pointwise remainder smaller than the signal, a uniform-in-center
smooth window including the taper, causal matching and work accounting.
Reject a hidden source, sign error, uncontrolled limit or chart exit.

Exact analytic comparison in the bath under [relativistic admission](../../.tasks/task-shatter-relativity.md)
and the [source distinctions](RELATIVITY.md). No physical run or
material admission.
