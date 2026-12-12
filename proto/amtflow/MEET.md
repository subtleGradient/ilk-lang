# Meeting at measured material states

Development freeze, 2026-12-12. [Random loading](RANDOM-LOAD.md) and [movable faces](MATERIAL-FACES.md) were separate. Join them in a small 3D prototype. Constructed states are instrument tests only. Never use them as initial conditions for emergence, select a crack location from them or optimize launch seeds against them.

## First test: can the dynamics open a face at all?

Reference cube side 1 in c=t_r=ρ₀=1 units. Split each cube of a 4³ mesh into six tetrahedra by all orderings of the coordinate steps. Give **every** internal face a center shared by both adjacent tetrahedra; cone each resulting surface triangle to its cell center. Pin outer boundary, so supports may exert impulse but do no work. This finite-box test cannot establish self-binding. Start uniformly pressurized, strain-free, at rest. Kick once with a random potential, a sum of eight cosines with integer wavevector components chosen uniformly from −2…2 (omit zero), independent random phases, times a product of sin²(πx) envelopes. Use its gradient, mass-weighted rms .1 and .2, seeds 12101–12104, PCG64. Also run undriven. Stop on speed ≥1 or invalid volume. No preselected structure or cut.

**PROPOSED mechanics.** Reference energy density

    ψ = −P_c(J−1) + K(J ln J−J+1) + G |dev E−Z|²
    E=(FᵀF−I)/2,  J=det F,  Ż=(dev E−Z)/t_r

uses P_c=.5, K=1, G=α. The first two terms give pressure .5−ln J. The last interpolates between a relaxed fluid and instantaneous elastic shear per [CM](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L828), with exact local relaxation loss at fixed deformation. Finite-strain extension, inertial law and fracture test are OURS. No literal crystallization transition, no causal guarantee. Test a zero-separation-work brittle limit: both sides of a face must have experienced rate De≥1 and both have positive normal tension in the same step. Release all qualifying centers together without changing velocity or mass. Stop at first opening measurement one drift later, invalid element, inward overlap or t=.25. A newly permitted displacement is not an opening. Measure signed normal separation, not just duplicated IDs. No contact continuation, no cavity lifetime claims. Require positive normal separation, positive missing volume, and relative energy error including relaxation below .001. Compare unbroken control to same observation time; halve step for first seed. These are engineering checks, not species evidence.

Record strain, rate, stress, memory, geometry, velocities and time. Store the independent dimensionless AMT inputs q=α_s², v_perp/c and t_p Ω only where supplied, per [PP §3.3](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L198). Test reconstruction with controlled samples including the singular boundary; never identify ordinary material curl with the Clebsch wedge. A separate pressure-only q estimate must be labelled. Compare forward and constructed states through these same observables, not a shape match.
