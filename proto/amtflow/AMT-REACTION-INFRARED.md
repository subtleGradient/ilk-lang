# Can a regular wave energy pay the pure-slip rotation bill?

## Freeze AT160

Drop [AT159's specific stress](AMT-REACTION-SHEAR.md).
Keep positive integrated weight on the instantaneous load,
permit signed quadratic finite skew jets and no assumption
on spatial stress. Test compact saturated pure-slip starts
of arbitrary scale for arbitrarily short individual existence
times. Require an all-lift bound, exact spectral cost and
a discriminating control for possible changes to induction
or cold dispersion. Analytic coefficient test only.

## Result · a launch-time obstruction independent of spatial stress

No conserved energy of the following class covers all
smooth compact saturated pure-slip starts, even if the
allowed duration depends on the start. This uses the
rotational **velocity** charge, not the cost of its curl.
Unlike the [all-lifts stress classification](AMT-PACKET-STRESS.md)
only one successful lift per start is requested.
Compared with [AT49](AMT-ROTATION-INERTIA.md), the new
test needs no propagation over a wavelength, but imposes
a particular signed work form and initial surplus rate.

### 1. Necessary work identity

In the [AT4 launch bath](AMT-RECOIL-PULSE.md#1-restore-the-temporal-recoil)
use the signed matrix curl convention and dimensionless
space and time. At exact coefficient order require

    e_t=−curl b,     b_t=curl e,     div e=div b=0,
    b=curl r,        a D ≥ |e|²+|r|²,     a=α³.

Here `r=α R₁/c` as in the [PP lift](AMT-PACKET-STRESS.md).
Allow any square-integrable r, without imposing a single
Clebsch chart or specifying its longitudinal part. Start
with smooth compact solenoidal `e=f`, `b=r=0`, `aD=|f|²`.
Require the integrated surplus `S=∫(aD−|e|²)` differentiable
with `S′(0)=0`. This follows for squared smooth velocity
channels initially zero with common compact slab support,
or from two-sided differentiability and nonnegativity.
A one-sided source with nonzero initial surplus rate
is a different preparation.

Assume a source-free integrated coefficient conservation
law, after division by the positive load weight,

    ∫ a D + J(e,b) = constant,

where J is the spatial integral of any fixed real quadratic
form in finitely many spacetime derivatives of e,b,
including order zero, with constant coefficients. No
positivity, isotropy or independent conservation of J is
needed. This includes the threshold temporal recoil
`2D−Z` after rescaling. Spatial divergences can be dropped
under compact support. Independent rates of D in the
integrated energy, hidden stores and uncompensated work
are not assumed to reduce to J.

### 2. Exact cost and an arbitrarily short test

In unitary spatial Fourier variables let `k=|p|`. Then
`ê=cos(kt) f̂` and `b̂=i p×f̂ sin(kt)/k`. The transverse
projection of any r is fixed: its transform is
`f̂ sin(kt)/k`, since curl is invertible on the transverse
plane for nonzero p. The origin is a null set and the
multiplier extends continuously there. Hence

    S(t) ≥ ∫ |f̂|² sin²(kt)/k² dp.

This is the exact minimum rotational cost over unrestricted
lifts, attained by `r=∫₀ᵗ e ds`. It implies `S″(0)≥2‖f‖₂²`
by dominated convergence and the zero initial rate. The
second derivative exists by the conserved identity.

Set `G=‖e‖₂²+J`. Necessarily `G′(0)=0` and
`−G″(0)/2≥‖f‖₂²`. Replace f by
`f_L(x)=L^(−3/2)f(x/L)`, `L≥1`, for any nonzero compact
solenoidal f. Free evolution scales exactly with `(t,x)/L`.
Group the terms of G by total derivative count j on both
factors, writing `G_j` for their values on the undilated
history. Then

    ‖f‖₂² ≤ −½ Σ L^(−2−j) G_j″(0)
           ≤ L^(−2) Σ |G_j″(0)|/2.

This fails beyond a finite explicit scale for every fixed
choice of coefficients. No limit in duration or interchange
of wavelength and amplitude expansions was used. For
example `J=μ‖e‖₂²+ν‖b‖₂²` gives the exact requirement
`(1+μ−ν)‖curl f‖₂²≥‖f‖₂²` on the original profile.
A zero or negative factor fails for every nonzero start.

### 3. What changing the clock buys

As a discriminating **OURS** control, keep `r_t=e`,
`b=curl r`, but take `e_t=−curl b−m²r` on solenoidal
states. The signed work identity becomes conservation of
`∫(|e|²+|b|²+m²|r|²)` by curl integration by parts.
For `m=1`, `aD=|e|²+|r|²` and `J=‖b‖₂²` it meets
the requested energy test identically. In fact the
minimum lift now has multiplier `sin(ωt)/ω`,
`ω²=k²+1`; the electric acceleration at release includes
the missing order-zero term. Signal speed is one by the
Klein–Gordon principal part and the group speed is
`k/ω<1`. The constant here fixes the example in these
units, not a measured physical mass.

This comparison changes the first divergence equation
and needs a primitive in its local state. It does not
establish a PP lift, a loaded optical cone or spontaneous
onset; [massive comparisons](AMT-ROTATION-INERTIA.md)
already have separate gates. Slowing a scale-free curl
pair by a fixed positive constant alone retains the
`L⁻²` work scaling while a nonzero constant induction
factor still demands order-one lift acceleration cost.
The complete bath and launch are carried under joint
boosts. No finite-amplitude estimate or general rejection
of dispersive laws follows. Analytic deduction after `a3de502`.
