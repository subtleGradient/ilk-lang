# Independent AT33 audit: two right rates on a radial return

## Analytic freeze

Check [AT33](AMT-MEMORY-RADIAL.md) (working blob `ded8ba28f4b9`)
against [R1](SC1-RELAX.md) and the [frame reader](AMT-FRAME-RECOVERY.md).
Require exact identities or local existence for all sufficiently small
amplitudes. No numerical tolerance or campaign.

1. Reduce proper strain, relaxation, heat, pressure and inertia to scalar
   functions. Reject matching only to leading order. Test the two shooting
   constraints for rank and nontriviality, including zero drive.
2. Check center extension in Cartesian variables for the whole drive,
   not just zero acceleration at return. Test timelike access, compact
   support, force removal and conservation.
3. Identify which source constraints allow the velocity split. Derive
   full slice right jets independently; test left rates and the first
   signed discriminator. Separate necessary derivatives from existence
   and [relativistic admission](../../.tasks/task-shatter-relativity.md).
