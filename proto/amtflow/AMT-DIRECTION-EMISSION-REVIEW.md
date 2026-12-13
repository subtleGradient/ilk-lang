# Independent check of mechanically emitted radiation

## Freeze · AT57 review

Target: [AT57](AMT-DIRECTION-EMISSION.md), draft blob
`d70ce47197813d2b25586ad771c770c58e46a6bd`, under the proposed
[AT54](AMT-DIRECTION-LOCAL.md) weak η law. Use exact identities on
flat 3+1 space, smooth compact profiles, cold compatible rest and a
fixed finite observation before the small-amplitude limit.

1. Recover the signed force, material return and axial coefficient
   from the tangent and angular law. Check zero net impulse and torque,
   commuting shapes and sign reversals.
2. Test the moment against a transverse **positive frequency** pair;
   reconstruct the energy normalization and outgoing flux. A local
   source alone fails.
3. Check mechanical versus wave support and bound the coupled error
   including the energy conversion. Fail if the error can mask the
   leading shell signal. Keep coefficient support distinct from
   nonlinear support.

Analytic only, no tolerance or campaign. Under [relativistic
admission](../../.tasks/task-shatter-relativity.md) this tests a
comparison in its bath experiment, not physical admission, PP velocity
reconstruction or late-time scattering.

## Verdict · passes at fixed separated time

The source has nonzero transverse spectral weight arbitrarily near
zero frequency. The resulting outward **net** flux is positive at
coefficient order. The actual coupled field has positive integrated
rest contribution on the chosen lab shell for sufficiently small
nonzero drive. The shell is not asserted to be empty of material.

### Mechanical signs and memory

Write ξ for first displacement, D for trace-free Hessian. From
[the rest tangent](AMT-ENTROPY-CURRENT.md#4-front-and-release-controls)
and [the two shape rates](AMT-ENTROPY-COMMUTATOR.md), the required
spatial input at unit amplitude is

    F₁=(m+1)ξ_tt + grad h₁ − α div B₁,
    h₁=−div ξ,    A₁=2 dev sym ∇ξ,    B₁,t+B₁/τ=A₁,t.

Heat production is quadratic, so δζ is zero. With `ξ=grad X` and
`X=(1+τ∂t)P`, the causal relaxation inverse cancels the same
operator in `A₁,t`, leaving `B₁=2τD P_t` without a homogeneous
tail (all initial jets zero). Thus `div B₁=(4τ/3)grad ΔP_t`:
both Laplacians in the force have minus signs. After T, ξ and its
derivatives, both shape increments and the natural metric increment
`A₁−B₁` vanish. For `F₁=grad q`, `∫x_i F₁,j=−δij∫q` is symmetric
and `∫F₁=0`. Work need not vanish: multiplying by `ξ_t` and
integrating in space and time leaves `α∫|B₁|²/(2τ)` after the
kinetic, compression and `α|B₁|²/4` storage endpoints cancel.

### Axial orientation and moment

For trace-free `S=A₁`, the unit-line dyad variation averaged over
the sphere is `S/3−⟨ω⊗ω(ω·Sω)⟩=S/3−2S/15=S/5`
by the [angular law](AMT-REFERENCE-DIRECTION.md). Both background
matrices are scalar. Hence only the product of first variations
enters the second-order commutator. In fact

    [A₁,B₁]=4τ[D P,D P_t]=4τβ u²[Dφ,Dψ].

Multiplication by `κ(ΔX)²/5` and taking the axial vector gives
exactly AT57's J₄. Scalar Hessian subtractions drop out. The 12
entry, not 21, supplies z. With the stated nested supports,
`(x+y)²(x−y)=x³+x²y−xy²−y³`, so moving both derivatives onto
this polynomial gives

    M_z′(0)=(8κτ/5)(∫u² f² dt)(∫(x−y)ψ d³x).

The time factor is positive near a nonzero extremum, the space
factor positive by support. Thus small signed β selects the sign
relative to κ; the whole expression need not be odd in β. Whole
drive reversal preserves J₄. Commuting Hessians or β zero kill this
coefficient; κ zero removes the source at every order.

### Independent spectral norm and flux

At rest the field equations are homogeneous through order three:
`L−I` multiplies a field and the only additive polarization begins
at order four. A boost of that source costs another power. Drop
subscripts 4 here. With spatial transform `exp(−ik·x)`, set
`C=i k×`, `ω=|k|>0`, `Π=C²/ω²`, `I(k)=∫exp(−iωs) Ĵ(s,k) ds`.
On the transverse space `C²=ω²`. Since `b̂_t=C d̂` and
`d̂_t=−C(b̂+Ĵ)`, differentiating
`exp(−iωt)(C d̂+iω b̂)` gives `−exp(−iωt) C² Ĵ`.
Integrate from rest to any time after T, square and integrate over k.
The cross term is odd under `k→−k` by reality. Parseval gives

    ℰ₄ = 1/[2(2π)³] ∫ ω² |Π I(k)|² d³k.

Compact smooth support gives rapid decay. Uniformly in direction
`I(k)=M+O(ω)` by bounded first moments. On the belt
`|k·M|≤ω|M|/2` the projection retains at least `√3|M|/2` of M.
Thus a punctured low-frequency region of positive measure contributes,
despite the two powers of ω. No static mode is counted.

In real space `∂t (|d|²+|b|²)/2 + div(−d×b)=−d·curl J`;
the integrated exchange is `−∫J·b_t`. After T the right side
vanishes. The wave sources `−curl curl J` and `−curl J_t` have
the same support bound, so the retarded sphere condition
`|x−y|=t−s`, `|y|≤R`, `0≤s≤T` gives AT57's shell. A ball of
radius `a>T+R` contains all energy at T and none for `t>a+T+R`.
Its signed outward flux integrates to ℰ₄, without a pointwise
flux sign assumption.

### Fixed-time transfer

The largest mechanical tangent speed is c_L (above the shear and
stationary speeds); relaxation is lower order. Pick
`t_* > (2R+T)/(1−c_L)` before shrinking ε. This places the inner
wave radius strictly beyond the mechanical tangent cone. R bounds
the compact **coefficient** source, not all subsequent polarization.

In AT54's smooth symmetric coordinates let U be deviation from rest.
On a compact regular neighbourhood the differentiated energy norm
Y equivalent to `‖U‖_{H^k}`, `k≥4`, satisfies
`Y′≤C(Y+|ε|)` while `Y≤1` and the range stays there: the source
vanishes at unforced rest, and Sobolev control bounds first derivatives
and coefficient commutators. From zero, continuation to the fixed
time follows by taking ε sufficiently small. For the fourth-degree
approximation V each coefficient solves a constant linear system
with smooth data, hence has bounded extra derivatives on this interval.
In the difference equation the terms `(A(U)−A(V))∂V` cost at most
`C(t_*)‖U−V‖_{H^k}` by the product estimate. The residual starts at
degree five, so Gronwall bounds the difference by `C(t_*)|ε|⁵`.
This avoids assuming analytic dependence of the solution map.

At observation the material deviations are second order in both
L² and supremum norm. Thus [the mixed coefficient](AMT-ENTROPY-EXCHANGE.md)
has `L−I=O(ε⁴)` and `J_dir=O(ε⁸)` in those norms. The rest field
pair on the shell is `ε⁴(d₄,b₄)+O_{L²}(|ε|⁵)` since the boost
correction to the leading field costs two extra powers. In
`W=(d·L d+b·L b)/2+J_dir·b`, the integrated L correction and
polarization term are each `O(|ε|¹²)` by Hölder. The quadratic
cross error is `O(|ε|⁹)`, leaving `ε⁸ℰ₄` dominant. This uses lab
slice measure and rest fields, not the entire energy current or a
uniform bound as the observation recedes.
