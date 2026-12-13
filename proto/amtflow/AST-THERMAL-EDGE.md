# Does vanishing mobility give a causal cold start?

## Freeze E1 · analytic only

OURS, following [C1](AST-COLD-START.md) and the [pinned source
audit and covariant current](AST-HEAT-FLUX.md). Field-free flat η,
light speed one, additive [R1](SC1-RELAX.md), either mass, uniform
relaxed cold rest at unit label density. Keep symmetric heat momentum,
the full entropy correction and purely mechanical orthogonal forcing.
Take `e=sχ`, `β=b/e`, `Θ=T χ^p`, `0<p<1`, `T,b>0`, `R/β` zero or
bounded nonnegative. Test `b>p` with strict rest mechanical margin.
Only e and q are thermal data, `|q|≤M e` in material rest for fixed
finite M. No assigned drift on the vacuum set.

Derive the source and frozen principal terms including acceleration,
check rest and drifting limits, then test smooth one-sided onset both
away from and through a simple strain-rate node (compact gradient drive
locally proportional to `±x²` along x). Prediction: dilution selects
the outer drift but the node obstructs a regular joint Taylor start.
Use exact identities and necessary jets, including a control deleting
the singular rate correction. Distinguish failure of smooth onset from
weak nonuniqueness. No campaigns or [admission](RELATIVITY.md).

## E1 result · freeze `fcfbe0c`

**Neither resistance choice admits a joint C⁷ start for the frozen
drive.** This holds for arbitrarily small nonzero amplitude, even with
ample sound-speed margin. It is a failure of existence in that class,
not evidence of two solutions. A less regular causal solution would
need a separate existence and selection argument.

### Positive heat and the missing initial datum

Here e is **thermal** energy density only. Use the [current balance
and notation](AST-HEAT-FLUX.md#2-one-covariant-completion-and-its-exact-balance),
`θ=∂·u`, spatially projected derivative ∇, `h=(1+p)/2`, `l=1−h`,
`c_h²=p/b`, `ρ=R/β`. Write `j=q/e` only where `e>0`. Since
`D log s=−θ`, `D log(β/Θ)=−2h D log e−pθ`. Thus exactly

    De + eθ = Q − ∇·q − 2a·q,
    ΔDq − h j De + l θ q + c_h²(∇e − e∇log s) + (e/b)a = −ρ q,
    ΔDj + l j (Q − ∇·q − 2a·q)/e
         + c_h² ∇log χ + a/b = −ρ j.

The third line replaces the second. The first uses `∂·q=∇·q+a·q`.
In particular the source in the q rate after substitution includes
`+h j Q`, while the drift feels **dilution** `−l j Q/e`. The sign
difference matters. The old heat equation without flux is replaced;
memory still loses Q, and `u⊗q+q⊗u` still carries momentum. With
`ζ(0)=0`, the entropy current is

    S = (e/Θ){[1/(1−p) − b j²/2]u + j},   ∂·S=(Q+R q²)/Θ.

S tends uniquely to zero for bounded drift. Its divergence need not
stay bounded. This caloric choice abandons a positive temperature
floor. Neither the entropy identity nor a zero limit of S defines the
rate at vacuum.

At zero heat there is one state `(e,q)=(0,0)`. In an open cold patch
q vanishes and the energy balance requires Q zero. At a heating event
one cannot simply specify j there. Indeed the hot equation reads

    ΔD(q/e^h) + (ρ+lθ) q/e^h
      = −(c_h²/l)∇e^l + e^l(c_h²∇log s − a/b).

The initial trace of `q/e^h` must vanish (`≤M e^l` in norm).
In a nonrotating rest triad along a parcel this fixes the integration
constant whenever the right side is integrable. It does **not** give
uniqueness of the coupled spatial problem. In particular, multiplying
the original rate by e and declaring `0=0` at the edge loses this test.

### Principal test

Freeze in the instantaneous rest frame at relaxed strain. Denote
increments by `r=δlog s`, v, `E=δe`, spatial J of δq, and deviatoric
stress π. Retain derivatives only. Besides `r_t=−div v` and
`π_t=−2μ dev sym ∇v`, the rows are

    w v_t + J_t + K∇r + div π + q div v + (q·∇)v = 0,
    E_t + e div v + div J + 2q·v_t = 0,
    J_t − h j E_t + l q div v + c_h²(∇E − e∇r) + (e/b)v_t = 0.

Here `w=m₀s+s²+e`, `K=s²`. The two acceleration contributions in
the energy row include `δq⁰=q·v`. At q zero the [coupled rest
criterion](AST-HEAT-FLUX.md#3-compressible-rest-the-coupled-speed-test)
has `C=p/e`, hence `(w−K−4μ/3)(b−p)≥e` with positive mechanical
margin. This passes sufficiently near cold unit rest for both masses.

As e tends to zero with j fixed, the symbol in these increments is
block triangular: thermal derivatives still force momentum. For unit
direction n the thermal block has two transverse zeros and

    λ² − h(j·n)λ − c_h² = 0.

Thus `c_h²+h|j|≤1` is necessary in the limit for all directions.
For example `p=1/2,b=1` passes near cold rest but `|j|=3/4` fails
along j if allowed. This is a symbol control, not a reachable-state
claim. Different approach directions need not give one cold symbol.
Even a strict speed bound alone does not prove strong hyperbolicity
at coincident roots or finite support for a singular evolution.

### Forced jets off the node

Take a compact smooth potential equal locally to `w₀ d x³/3`,
`w₀=m₀+1`, `d≠0`. Hold its spatial gradient as lab force density
after switch-on, completing its time component by orthogonality.
Write `a₀=d x² n` with x along n. Suppose a joint one-sided C⁷
solution exists. The following are necessary Taylor coefficients in
the initial inertial frame; no small-velocity law is used.

Initially `q⁰=v·q_sp`. The energy equation gives `e_t=0`, hence
`q_t=0` by bounded drift and `v_t=a₀` by momentum. Strain starts
at order two, so Q begins at order four. Successive lower e jets
through degree four vanish: if spatial q starts at order k, both
its spatial divergence and `∂t(v·q_sp)` start no earlier than k;
bounded drift then advances the q order too. This induction uses
identities on an open patch. In particular `v_tt=0` by momentum
(initial stress rate zero, constant spatial forcing).

In the initial material axes the leading `dev Y` is

    t² dev [sym ∇a₀ + a₀⊗a₀] + O(t³).

Indeed the material map in label coordinates has spatial Jacobian
`I+t²∇a₀/2+O(t⁴)`; its rest spatial metric includes `γ_v² v⊗v`
pulled back by that Jacobian (`γ_v` Lorentz factor). Removing the
determinant gives the displayed trace-free term; natural metric
relaxation first enters at order three. That cubic coefficient
vanishes at x zero: the kinematic cubic is absent since `v_tt=0`,
the relaxation contribution is proportional to the quadratic strain,
and conversion to Eulerian position starts at order two in time.
Consequently

    Q = t⁴ Q₄(x) + t⁵ Q₅(x) + O(t⁶),
    Q₄ = μ₀(2d x + d² x⁴)²/(3τ),    Q₅(0)=Q₅′(0)=Q₆(0)=0,

where Q₆ denotes the sixth coefficient (both quadratic and cubic
strain vanish at the node). This uses `tr[(dev nnᵀ)²]=2/3`.

Thus `e=t⁵ A(x)+…`, `A=Q₄/5`. Wherever A is positive the order-four
q equation gives `(5−5h)q₅=0`, so the fifth spatial coefficient
vanishes, also at zero by continuity. At order five,

    (6−5h) q₆ = −c_h²∇A − (1/b+5c_h²) A a₀,    6 e₆=Q₅.

The term `5c_h²` comes from the time derivative in the projected
gradient. Thus the outer drift starts as `t q₆/A`, not an arbitrary
seed. Its longitudinal slope diverges like `−2c_h²/[(6−5h)x]`
near zero. This nonuniform expansion alone is **not** a contradiction.

### Joint node test

Scale x and t together toward zero, holding the other coordinates
fixed in the patch. Write `A₂=4μ₀ d²/(15τ)>0`. The only possible
homogeneous degree-seven terms of e and longitudinal spatial q are

    P = A₂ t⁵ x² + B t⁷,      J = C t⁶ x + D t⁷,
    C = −2c_h² A₂/(6−5h) < 0,             7B = −C.

Indeed `e₆` has no constant or linear term; the last identity is
the energy row at x zero through order six (`Q₆(0)=0`). Transverse
q₆ vanishes throughout the patch. Products with velocity, expansion
or acceleration cannot contribute at joint degree six. Hence P is
positive on every finite ray `x/t` for `t>0`, legitimizing the hot
rate along those rays. Taylor remainders in the differentiated rows
are little-o of degree six. The leading longitudinal equation requires

    P (J_t + c_h² P_x) − h J P_t = 0.

At x zero this gives `7(1−h)BD=0`, so D vanishes. The `t¹⁰ x³`
and `t¹² x` coefficients then demand respectively

    (6−5h) C + 2c_h² A₂ = 0,
    (6−7h) C + 2c_h² A₂ = 0.

Impossible since `h C≠0`. Dropping the singular correction sets h
to zero in this polynomial and admits `C=−c_h² A₂/3`, `B=−C/7`,
but breaks the stipulated entropy derivation. Bounded drag is one
degree too late to change either condition. The same contradiction
holds for `β=b/χ` at unit initial density: the gradient coefficient
becomes `c_h²/s`, acceleration coefficient `χ/b`, and the expansion
coefficient changes by `−1/2`; none changes the leading node rows.

The test leaves room for a nonpolynomial inner profile on `x∼t`,
even one with continuous first derivatives of the physical currents.
Such a proposal must match the forced outer coefficients, control
the drifting cone and select the solution without vacuum drift data.
E1 supplies no weak continuation rule.
