# How much remodeling would ballistic material transport require?

**No ballistic parcel under uniform velocity regularity.** A bounded
long-time average of the spatial Lipschitz seminorm of velocity suffices;
the cumulative flow derivative can grow exponentially. There is also a
test with **no velocity derivative assumption**: bounded heat per label
and positive reduced stiffness suffice for the `c(χ)=χ` witness.

With only pointwise bounds on density, speed and the material metric,
and heat bounded only in integral, I obtain a necessary concentration
condition, not an unconditional exclusion. To carry positive material
mass ballistically, a positive fraction of fixed-duration windows must
concentrate a nonvanishing stretching integral on sets of vanishing volume.
An isolated late burst is insufficient.

## Freeze · 2026-12-12

Before checks. Test the [AST-HEAT](AST-HEAT.md) positive-production
case beyond the [endpoint displacement bound](AST-DISPLACEMENT.md).
Work on smooth full-space lab slabs with uniformly positive bounded
label density, bounded Lorentz factor, uniformly elliptic bounded
spatial material metric G, uniformly finite relative energy and finite
total heating. Distinguish bounded state values from uniform spatial
regularity and from a uniform bound on the cumulative flow derivative.

* Try fixed late windows rather than the entire orbit. Control the
  pullback metric by the **actual** rate `γ⁻¹Dγ`, including the thermal
  denominator. Test whether late dissipation alone controls displacement,
  or whether thin regions of large derivatives remain a loophole.
* Seek a quantitative cost for a positive amount of ballistically
  transported material. Test stronger hypotheses such as uniform
  velocity regularity or bounded rates on finite windows, and challenge
  their necessity. Separate an estimate counterexample from a spacetime
  flow and from an actual solution.
* Analytic argument, both masses, no physical runs. If executable
  controls are needed, use exact arithmetic only. Keep trajectories
  distinct from propagating patterns with replacement.

## 1. A cheap and a costly part of each flow map

Use the far-rest lab coordinates and material velocity `w=u_sp/Γ`.
Assume the [relative energy budget](AST-DISPLACEMENT.md#work-in-the-far-rest-lab-frame)
uniformly in time, not just decay at spatial infinity. Write `ρ=sΓ` and
`G=PᵀγP`, `P=∂_xψ` in **lab** coordinates. Assume throughout

    0<ρ_*≤ρ≤ρ^*,    Γ≤Γ^*,    0<λI≤G≤ΛI.

Use smooth complete flows on each finite slab. For `[a,a+h]` denote the
flow from a by X, its endpoint displacement by `U(x)=X(a+h,x)−x`, and
`dν=ρ(a,x)dx`. Label continuity transports ν to `ρ(t)dx`. As in
[AST-DISPLACEMENT](AST-DISPLACEMENT.md),

    |U|≤h,       ∫|U|² dx ≤ B h²

with the **same** B on every slab. These control net displacement, not
the distance a parcel travels on a loop. Constants below may depend on
the uniform bounds, R1 parameters and total budgets, never on a or h.

Let `L=γ⁻¹Dγ`, `D=u·∂`. It is self-adjoint for γ. For any vector e,
the pullback length squared `|D_xX e|²_G` equals
`(P(a)e)ᵀ γ(t,X) (P(a)e)` by label transport. Its logarithmic derivative
has absolute value at most `ℓ=√tr(L²)/Γ`. Consequently, writing

    l(x)=∫_a^(a+h) ℓ(t,X(t,x)) dt,       K₀=√(Λ/λ),
    ‖D_xX(a+h,x)‖ ≤ K₀ exp(l(x)/2),

gives a fixed bound `‖∇U‖≤K=1+K₀ exp(1/2)` away from
`S={l>1}`. The threshold one is just a split in the proof. Nothing
in the equations is truncated.

### Why S becomes small

Use the [reciprocal rate](AST-HEAT.md#a-failure-of-the-unmodified-memory-equation)
on the positive-denominator branch. Write `d=s−U_χ`, where `U_χ`
denotes the field's thermal derivative called U there. Along the flow

    ℓ² = [2d/(μτΓ)] (d/dt)χ(t,X),       μ=αs².

One cannot replace d by s. Define `D_a` as the increase of χ integrated
over ν on this slab. These nonnegative numbers sum to at most the total
heating budget on disjoint slabs. This follows also from monotonicity
and a uniform bound on `∫ρχ`, using the full-space material change of
variables. If finite dissipation is given directly as `∫ℓ² dν dt`,
the simpler bound `ν(S)≤h∫ℓ² dν dt` suffices instead.

For `c=χ` (also bounded `|c′|` and `c≥0`), `d≤C(1+W)` where W is
the η-volume Maxwell energy in material rest. Indeed the rest spatial
material metric H is bounded by the lab G bound after undoing the
rotation-free boost, and the optical principal pressures are bounded
by W. Also `∫ W dx≤C` uniformly: in rest axes the lab time covector
has optical spatial norm at most `Γ|w|` and time component Γ.
The Maxwell energy measured on it is at least `Γ²(1−|w|)²W` by
the dominant energy condition (decompose into two opposite future
null covectors). The total relative energy controls this lab energy.

Apply Cauchy–Schwarz on the material tube over S, first restricting
to bounded subsets if needed. For `b=ν(S)` one obtains

    b ≤ ∫_S l dν ≤ C [h(b+1) D_a]^(1/2),
    |S| ≤ C [√(h D_a) + h D_a].                              (1)

No pointwise heat, field or strain-rate ceiling was used in (1).
For every fixed h, S shrinks at late times; its volume averaged over
the first n disjoint h-slabs is `O(√(h/n)+h/n)`.

## 2. From small exceptional volume to sublinear travel

For a ball of radius R about any p, integrate the fundamental theorem
of calculus along its radii, then use the displacement budget on its
mean. With `g=1_S ‖∇U‖` this gives

    |U(p)| ≤ C₀ h R^(−3/2) + K R
             + (1/4π) ∫_{|x−p|<R} g(x)/|x−p|² dx.             (2)

Indeed the radial derivative at radius r gets weight
`(1−r³/R³)/(4πr²)` per unit volume. Dropping that numerator is safe.
The first two terms are `O(h^(2/5))` for `R=h^(2/5)` in normalized
units. For `M_a=1+Lip(X(a+h,·))`, the last term is at most
`C M_a |S|^(1/3)` by filling the nearest ball first.

**Fixed windows.** If `M_a` is bounded uniformly in a for each fixed
h, the last term goes to zero, uniformly in p. Sum displacements over
successive h-slabs, with a last remainder at most h. Divide by total
time T, take `T→∞` first and then `h→∞`. The result is

    sup_x |X_{0,T}(x)−x| / T → 0.

There is no multiplication of Lipschitz constants across slabs.
In particular `M_a≤1+exp(∫ Lip_x w dt)` by the flow equation, or
`M_a≤1+K₀ exp(∫ sup_x ℓ dt/2)` by metric transport. Uniform bounds
on either rate permit exponential growth of the full map. Under a
pointwise rate ceiling, averaging (1) in (2) and taking `h=ε log T`
with ε small also gives `O(T/(log T)^(3/5))` net displacement:
the mean exceptional term is bounded by
`C exp(C h)[h/√T+h²/T]^(1/3)` for `T≥2h`.

**Long-time averages suffice.** Even if only `∫₀ᵀ Lip_x w dt=O(T)`,
discard windows whose integral exceeds `A h`. Their fraction is at most
`C/A` and speed is at most one. On all others take `M_a≤1+exp(Ah)`.
The same argument, T first, then h, then A, gives zero mean speed.
The same proof works with `sup_x ℓ` instead. This is a local regularity
condition, not a bound on the material map over its history. In the
velocity estimates one can use just the positive part of the largest
eigenvalue of `sym ∇w`, maximized over space: differentiating the
squared length of a material tangent eliminates the skew part.

### No derivative assumption for a bounded thermal state

For the [positive static stiffness branch](AST-HEAT.md#3-why-the-strain-obstruction-does-not-apply),
uniform boundedness of `c(χ)` already gives a uniform ℓ bound. To see
this, in material rest let `M=I+cH`. H has eigenvalues bounded above
and away from zero by the G and Γ assumptions. For `c>0`, choose an
optical unit principal stress axis p of pressure +W (Maxwell always
has one). The η-unit normal `n=M^(1/2)p/|M^(1/2)p|` then has
`T_f(n,n)=W/(pᵀMp)`. Positive stiffness requires

    Q₀(n) > T_f(n,n) (I−M⁻¹)

in quadratic-form order. The [SC-1 stiffness](SC1-CONE.md) is bounded
above independent of heat at bounded density and elastic strain.
Since `I−M⁻¹ ≥ const·c I` for bounded c, this bounds **cW**.
The natural-frame norm of `Jγ` is at most `C cW` by its definition;
`μ dev Y` is bounded as well. Hence `L=2 dev(μY/2+Jγ)/(μτ)` has
bounded γ-norm. At c zero J vanishes. This proves the fixed-window
hypothesis without any velocity-gradient bound. It applies to bounded
χ for the witness, or bounded c with bounded derivative. Uniform W
alone also suffices even with unbounded c: the field contribution is
bounded by W times `‖cH(I+cH)⁻¹‖≤1` in the natural frame (up to
fixed norm factors).

## 3. What an escaping positive-mass patch would have to do

Now drop all those extra regularity bounds. Fix a population of finite
positive label measure m and follow **the same** labels. Average (2)
over its current positions at the start of a window. Their density
is at most `ρ^*`, so by Fubini the final term is at most

    (ρ^* R/m) ∫_S ‖∇U‖ dx.                                    (3)

This only needs uniform integrability of the derivatives on the small
exceptional sets, not Lipschitz control. For example, on each fixed
window length h a bounded long-time average of `∫_S ‖∇U‖^p dx`
for **any** `p>1` suffices by Hölder over space and windows and (1).
No integral of the identity matrix over all space is required.

Conversely suppose the mean absolute displacement of these labels
exceeds `vT` along arbitrarily large T, `v>0`. Fix h large enough
that the first two terms of (2) total at most `vh/4`. Along that
sequence a positive fraction of the windows must have mean absolute
displacement at least `vh/2`: the triangle inequality adds the window
means, and no window contributes more than h. On each such window,

    ∫_S ‖∇U‖ dx ≥ m v h/(4ρ^* R),        |S|→0.                 (4)

In particular the stretching integral stays bounded **below**, its
average on S diverges, and the `L^p` costs for `p>1` diverge. The
pointwise pullback bound requires `∫_S exp(l/2) dx` bounded below
as well, despite (1). This also tests a moving ball retaining a fixed
positive mass of original labels: its displacement is at least the
center displacement minus the initial and final radii.

**Why not assert more from dissipation alone?** On a set of volume
`δ`, a scalar dose `l=2 log(1/δ)` costs only
`4δ log²(1/δ)` in squared dose but integrates `exp(l/2)` to one.
Even volume-preserving endpoint shear maps locally exhibit this
failure: on a unit box `(x,y,z)↦(x+f(y/δ),y,z)` with a smooth step f,
the derivative excess has order-one integral across a layer of thickness
δ, while the integral of squared log distortion tends to zero. This is
**not** a dynamical counterexample. Interpolating by ordinary steady
shear may cost far more than the endpoint logarithm. It identifies the
gap in using only that inequality. Finite `∫ρχ` does not supply a
uniform upper bound on χ; regular timelike speed does not by itself
give spatial Lipschitz regularity.

Thus for a uniformly regular velocity in the derivative sense the
answer is no, even for one parcel. If “regular” means only uniform
state-value bounds, (4) is a necessary obstruction and the fully
concentrating case remains unresolved here. None of these arguments
excludes a wave, a shape continually exchanging material, localized
rotation, or arbitrarily long finite transients. This is a paper
estimate under freeze `d693e65`, not an evolution or admission test.
