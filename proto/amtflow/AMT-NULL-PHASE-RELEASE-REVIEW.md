# Independent check of simultaneous release

## Analytic freeze · AT202

Review [AT202](AMT-NULL-PHASE-RELEASE.md), working blob
`a0629241075a97782f601af2eaea579f2adc6b94` above `b2858d9`.
Use the [extra-clock comparison](AMT-NULL-PHASE.md) in the exterior
bath, carrying the initial slice, detector and bath together under boosts.
This is a mathematical check under [relativistic admission](../../.tasks/task-shatter-relativity.md),
not a physical run or source-law qualification.

* Check that the release gives the required compact phase primitives and
  that the sampled equations remain valid during overlap.
* Reconstruct the left mode, including its normalization, side of support
  and singular coefficient. Test cancellation against the actual released
  rate after transport to separation.
* Keep both causal cones. Require an absolute future error smaller than
  the projection at fixed pump amplitude as transverse frequency tends
  to zero. A fixed-time estimate alone fails this test.
* Trace the projection to a local magnetic measurement, then check taper,
  constraints, order of limits and nonlinear remainder. Identify the
  denominator of gain and which pulse, if any, the estimate selects.
