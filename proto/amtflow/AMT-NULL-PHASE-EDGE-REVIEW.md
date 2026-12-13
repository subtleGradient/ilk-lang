# Independent audit of the sonic transverse edge (AT208)

## Freeze

Review [AT208](AMT-NULL-PHASE-EDGE.md), draft blob
`1e3068c674fe56f97215326d0a84b5d6c145d7af`, against the
[AT193 comparison](AMT-NULL-PHASE.md). Analytic falsifier only.
Require all four checks:

1. Recompute the sonic current and bound the full exchange even where
   the longitudinal numerator changes sign.
2. Transform both Maxwell equations and check stationarity, slice
   measure and the clock rows in the same coordinates.
3. Verify the sign and coercivity of the common first-order estimate
   without longitudinal control of transverse clock derivatives.
4. Justify cutoff removal from finite work, the order of limits and
   elimination of any invisible planar remainder. Distinguish a quiet
   half-space from decay.
