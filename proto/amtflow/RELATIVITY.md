# What kind of medium are we testing?

**Decision · 2026-12-12.** Derive a relativistic, compressible bulk response with the source's additional structure accounted for. Neither an ideal incompressible fluid nor an ordinary compressible viscous fluid is the default theory. A condition on one state is not a prescription for advancing every state.

## Source distinctions at upstream 02617fb

| Evidence | Scope and discriminating check |
|---|---|
| [Preprint pressure expansion](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L447) | The dropped relative term is `v²/c²` relative to the leading term. At `0.8c` it is 64% of that term. Do not extrapolate the low-speed truncation into fast swirl. |
| [Compressible momentum, shear moduli, Maxwell response and static exterior](GOVERNING.md#L30) | The sources use different inertia readings. A finite bulk wave speed, a relaxing shear response and a static divergence constraint are distinct inputs. Do not take the divergence-free equilibrium problem as an instantaneous projection law. Test [front speeds](LAW-INERTIA.md) and [loss](AMT-LOSS.md) separately. |
| [Core limit](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2234) and [trace-free core argument](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2289) | The text invokes incompressibility in the core. Specify whether it is a solution property, an asymptotic limit or a separate phase with a formation law. Zero expansion on a trajectory need not imply infinite bulk modulus. |
| [Acoustic covariance](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2292) and [Lean theorem 132](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L6158) | The prose proposes contraction, increased internal frequency and accelerated Clebsch circulation. Lean assumes `L=L₀/γ` and unchanged area and proves `V=V₀/γ`. It does not derive a torque or circulation rate. Test the proposed coupling independently of the volume identity. |

## Two ways a solver can answer the wrong question

[PP 1973 explicitly asserts zero divergence of the continuous velocity](AST-ISOCHORIC.md), not just of slip or a core. It uses this assertion for spherical exterior flow. Restricting it to that calculation is our reconciliation with longitudinal sound, not an explicit restriction in that sentence. The skew equations do not imply it. Even the inverse-square radial example changes proper density along trajectories. A universal constraint on the same velocity would conflict with the compressive mode and still would not derive instantaneous pressure projection.

For positive conserved proper label density n, `∂_μ(n u^μ)=0` gives `u·∂ log n=−∂_μ u^μ`. In flat baseline coordinates `u=γ(1,v)` this expansion is `γ div v + (∂t+v·∇)γ`. A three-dimensional divergence-free projection does not generally preserve proper density. Conversely, steady circular motion with speed constant along each orbit has zero expansion even in a compressible material. Its pressure can still vary between orbits. For a physical curved metric use covariant divergence and its volume measure.

For a uniform translating parcel the conserved label count on a lab slice is `N=γ n V`. With the stated volume contraction this is exactly `n V₀` without changing proper density at all. A material clock of unchanged proper frequency completes **fewer** cycles per lab time by `1/γ`. A higher internal rate cannot be inferred from the smaller coordinate volume. Predict the rate in a specified frame, what provides the work, and the response when the drive stops. A rotating body has no single global rest frame; [ring timing](AST-RING.md) and [hoop support](AST-SWIRL.md) test different consequences.

## A regression that cannot pass with a passive density display

**OURS · prospective instrument, not a run.** In a local inertial rest frame (`c=1`), take an isotropic material with conserved labels, tangent inertia w, density n₀, positive bulk modulus K and instantaneous shear modulus G. Assume a single displacement ξ with no other leading derivative coupling. Linearize in signed drive amplitude ε, not in elapsed time alone. Start with zero displacement, velocity and memory perturbation. Switch on a force density `ε∇φ` constant in time just after onset, for a smooth compact scalar φ. Use right derivatives at onset. The following are coefficients of ε:

    w ξ_tt = ∇φ + G Δξ + (K+G/3)∇ div ξ  + relaxation corrections
    δn_tt(0+) = −n₀ Δφ/w
    δp_tt(0+) = −K Δφ/w
    v_ttt(0+) = (K+4G/3) ∇Δφ / w²

Indeed `ξ_tt(0+)=∇φ/w`, `δn=−n₀ div ξ`, and pressure is positive in compression. For a finite Maxwell arm the relaxation correction to stress starts at order `t³` because strain starts at order `t²`; it does not change these derivatives. For the [SC-1 reference tangent](SC1-CONE.md), `n₀=1`, `w=m+1`, `K=1`, `G=α` at cold rest. Other laws must derive their own predictions; an independent field or different drive can change the coefficients.

Choose regions with nonzero `Δφ` and `∇Δφ`. Compare opposite drives, shrinking amplitude, time refinement and spatial refinement on the actual execution path. Use reconstructed samples, not extra stored state. An ideal divergence-free projector removes the gradient drive. A passive density or pressure readout might reproduce the first two derivatives but cannot supply the K term in the third. Control that term by deliberately disabling bulk feedback with shear held fixed in a **diagnostic mutant**. Also test removal of all longitudinal motion and a deliberately wrong inertia. Each defect must be detected with frozen resolution and uncertainty; failure to resolve a coefficient is not a pass. This probes local response only; independent causal-support and boost tests remain mandatory.

## Task disposition

The [old solver's omitted compressibility and passive tensor readings](GOVERNING.md#L67) preclude physical admission. The [CFD queue](../../.tasks/task-amtflow.md), [ideal cavity ladder](../../.tasks/task-cavity.md) and [old alternative runs](../../.tasks/task-alt.md) are retired. The phase and director controls already found [speed failures](../../.tasks/task-alt-phase.md) and [loaded cone failures](../../.tasks/task-alt-director-cones.md). Existing records, synthetic controls and mathematical counterexamples retain their original scope. No promotion or new physical runs without [independent admission](../../.tasks/task-shatter-relativity.md).

At the cut, the two old drivers on tosh received STOP and STOP-NOW. Both logged STOP; the first wrapper was also terminated. No solver child was running at inspection. The final reporting cycle logged an empty-array index error; no final report is presumed valid. Both wrappers, drivers and that cycle were verified absent. No matching campaign was found on cake. Older deployed copies predate the local launch refusal: leave the shared stop files in place.
