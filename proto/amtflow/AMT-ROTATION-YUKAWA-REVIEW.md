# Independent check of AT94

## Analytic freeze · 2026-12-13

Review [AT94](AMT-ROTATION-YUKAWA.md), working blob
`54ab63c68c15baf3d005bf741fcf76f66733546b`. Accept only if:

1. The stated one-slice bounds give the exponential source margin for
   every strictly subgap top frequency, with lower modes included.
2. Kernel remainders and the free recurrence justify every order used
   on an open patch, without extra differentiability or radial assumptions.
3. The patch contradiction uses local identities on their valid domains.
   Take the [AT93](AMT-ROTATION-TAIL.md) angular winding step as a
   separate dependency.
4. Zero far amplitude cancels all relevant complex poles and yields
   arbitrarily fast exponential decay without a loss that stalls iteration.
5. The commutator, measure, Hardy constant and cutoff limits force zero
   under those bounds.

Record any failed implication and the weakest repair found. Mathematical
comparison only; no threshold extension, physical admission or campaign.
