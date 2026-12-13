# Independent check of the AT93 angular obstruction

## Freeze

Review [AT93](AMT-ROTATION-TAIL.md), working blob
`be7e1de01915d7ecc1046806a2269224bd7ad354`, against
[AT89](AMT-ROTATION-LONGITUDINAL.md) and the local part of
[AT84](AMT-ROTATION-HARMONIC.md). Use the material rest slice,
`exp(iωt)`, `0<ω<1`, and the stated expansion, decay and regularity
hypotheses. Analytic falsifier only. Whether the expansion is necessary
is outside this review.

Reject the deduction if any of these checks fails:

1. Recover the signed leading axis equation and both recurrences,
   controlling derivatives of the errors.
2. Obtain the null estimate on all three parts of the spatial domain:
   nonzero W, interior zeros, and boundary zeros. Do not apply a
   single-frequency constitutive identity to the full field.
3. Recompute the second-order angular coefficient with ambient normal
   derivatives included.
4. Test the quotient at arbitrary analytic zero germs, including
   common factors and possible poles, before assigning zero indices.
5. Compute both chart windings with their own positive orientations.
