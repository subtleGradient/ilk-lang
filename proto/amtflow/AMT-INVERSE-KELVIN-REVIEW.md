# Independent audit of AT284 · can vacuum supply canonical vorticity?

## Freeze

Target: [AT284](AMT-INVERSE-KELVIN.md), Git blob
`cea693770513bc657ef4d71a48c058b2b899b700`. Exact analytic falsifier of
the [AT282](AMT-INVERSE-STRESS.md) symmetric law only. Test the stated
joint launch with locally C¹,¹ stress, allowing unbounded boosts approaching
vacuum and arbitrary zero sets.

Require independent checks of reconstruction, launch jets, both reflection
parities and quotient bounds; projected equations and transport of the
discontinuous indicator; initial and vacuum flux including possible defects;
and the regularity needed by [AT283](AMT-INVERSE-EDGE.md). Reject a false
identity or counterexample; mark unresolved any step needing stronger data,
including a flow through vacuum. Test incorrect reflection and unweighted
transport as controls. No physical admission or simulation.

## Verdict · passes under the stated stress regularity

The key conserved quantity is the label current **restricted to vortical
load**. Its flux vanishes at vacuum even if the velocity has no trace.
There is no need to assign a trajectory to the first point of a new
loaded component.

### Launch and reflection

In the rest frame `η⁻¹−T=diag(−1/q,q,q,q)`. Lorentz congruence preserves
the determinant `−q²`, also correct at zero stress. Thus q is locally
C¹,¹ since it stays positive on compact boxes. Write `A=q(T⁰⁰+1−q)`
and `M=q T⁰sp`. On load these are `h²(u⁰)²` and `A w` respectively,
so `|M|≤A` everywhere. Where A is positive, `w=M/A` is regular and

    T⁰⁰ = 1/q−1 + (1/q−q)|w|²/(1−|w|²).

Conservation extends continuously to launch, where `∂t T⁰⁰=−div T⁰sp=0`.
The velocity correction has zero first derivative at loaded rest. At
any launch zero, `0≤1−q≤T⁰⁰=o(t)` at fixed position. Hence `q_t=A_t=0`
on the entire slice. In contrast `M_t=q∇q` there by spatial momentum
balance. Even reflection of M would generally leave a kink.

Reflect A evenly and M oddly: the normal derivative of A and tangential
derivatives of M vanish on the seam, so all first derivatives match.
Splitting any crossing segment at the seam preserves the Lipschitz
bound on the gradient. For each nonnegative reflected `f=A,A±M_i`,
Taylor's inequality a distance `|Df|/L` downhill gives `|Df|²≤2Lf`.
On a smaller box take L large enough to bound the gradient Lipschitz
constant and keep these steps inside the larger box. Thus both `DA`
and `DM` are `O(√A)`. Differentiating `√A` and `M/√A` on load gives
bounded derivatives, since `|M|≤A`. Both extend continuously by zero;
on a segment meeting zeros bound each endpoint by its distance to the
nearest intervening zero times the derivative bound. This proves local
Lipschitz regularity of b and j even for accumulating interfaces.

### What the flow transports

On load set `n=h/q`. Then `n′/n=−1/(qh²)=E′/(E+P)` and
`P′/(E+P)=−q/h²=h′/h`. The energy and momentum projections therefore
give `div(nu)=0` and `h a♭+D_rest h=0`. With `u·u=−1` the latter is
`−i_u db=0`. For `Ω=db`, contraction with Z also vanishes; closure
then gives almost everywhere

    Z·∂ Ω_ab = −(∂a Z^c) Ω_cb − (∂b Z^c) Ω_ac.

In a loaded flow box Ω is Lipschitz and Z is C¹,¹. Changing to flow
coordinates preserves null sets locally. Along almost every trajectory
the absolutely continuous components obey this linear system. Equivalently
the pullback by the local spacetime flow is constant, since differentiating
its two Jacobian factors cancels the right side. Continuity extends that
identity to every trajectory and to loaded launch endpoints. Invertibility
preserves zero in both directions. At launch `b_sp=0` gives `Ω_ij=0`
and `i_Z Ω=0` gives `Ω_0i=0`. Thus the indicator I actually vanishes
in each loaded launch flow box; continuity of Ω alone would not imply
this trace for I.

### No hidden boundary source

In spatial flow coordinates `j⁰` times the spatial Jacobian is constant
by continuity balance. Multiplying by the fixed measurable indicator on
the transverse slice preserves this identity, proving `div(Ij)=0`
locally without differentiating I. For compact tests reaching launch,
cut off at `ρ=j⁰` as in AT284. At fixed ε the retained support in the
test box is compactly inside load relative to forward time, so finitely
many boxes suffice and there is no initial term. The product error is

    |I ζ′(ρ/ε) j·∂ρ/ε| ≤ 2√2 ‖ζ′‖∞ |Dρ| 1_{ε<ρ<2ε}.

This tends to zero in local L¹ even on a positive-volume vacuum set.
The currents converge there and elsewhere by domination. An unweighted
`IZ` would lose the factor ρ: even for the model profile `ρ=x₊` a
cutoff derivative across the layer has order-one integral. This control
tests the estimate, not a solution of the stress equations.

Extend the resulting current by zero to negative time. For a smooth
nonnegative increasing profile χ vanishing on negative arguments and
`s=√(|x−x₀|²+δ²)`, the distributional time derivative of
`∫ Iρ χ(R−t−s) dx` is `−∫ I χ′(R−t−s) (ρ+j_sp·∇s) dx≤0`.
The integral starts at zero and is nonnegative.
Enlarging R covers every compact forward box. Thus Ω vanishes almost
everywhere on load, hence everywhere there by continuity. On vacuum
the weak derivatives of b and j vanish almost everywhere by the
Lipschitz level-set property. No surface term remains.

### Edge check

Integrate `∂t b_i=∂i b₀` from launch in distributions. The resulting
potential has Lipschitz first derivatives, with `Ψ_t=b₀≥|∇Ψ|` and
`j=(Ψ_t,−∇Ψ)/q`. Its initial rate is h, compact and nonzero. On the
whole initial outer sphere `Dq=0` by the spatial maximum and launch
calculation. Hence in a sufficiently short full collar the wave forcing
is bounded by `Ψ_t/r`. The angular means `H,G` of `Ψ_t±Ψ_r` satisfy
`(∂t−∂r)H≤(3H−G)/(2r)` weakly. Lipschitz traces suffice for integration
on almost every incoming ray, then continuity gives the zero exterior
wedge of [AT283 §2](AMT-INVERSE-EDGE.md#2-incoming-rays-cannot-supply-the-required-positive-response).
An outgoing ray from positive potential arbitrarily near the inside edge
cannot reach that zero exterior monotonically. This excludes positive
duration for the frozen launch; it gives no exclusion for weaker stress
regularity, nonzero null stress at vacuum or additional momentum exchange.
