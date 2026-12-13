# Independent check of periodic clock rigidity

## Freeze ATR86 · 2026-12-13

Target: [AT86](AMT-ROTATION-CLOCK.md), working-tree Git blob
`7cb566b8fdb78c1a297cac5710fb422fddd606bf`. Exact analytic checks
under the [relativity gate](../../.tasks/task-shatter-relativity.md)
in the [AT85](AMT-ROTATION-BAND.md) bath rest slicing. Transform
the bath and slice with the fields. No runs or physical admission.

1. Reconstruct the signed work current and stationary response
   independently. Reject a missing factor, unsupported flux bound,
   or division at a zero of either current.
2. Test recurrence on infinite volume, including escape, convergence
   to stagnation and finite returns. Reject reliance on finite total
   volume or recurrence of every orbit.
3. Check phase transport by varying the initial phase. Reject a wrong
   Riccati sign, finite accumulated steepening on recurrent paths,
   or a gap at the zero set. Test loss of strict steepening as a
   control. Separate clock rigidity from spectral or vector rigidity.
