# Independent audit of planar continuation through zeros

## Analytic freeze · AT14

Review [AT14](AMT-PLANAR-ZERO.md) (visible draft, Git blob
`547173b98f06aa4e99832a69095001de68171981`). Reject if a singular
chart is needed for propagation, either sign escapes the fourth
compatibility coefficient, or a conformal factor survives the quartic
test. Check sharpness with a nonaffine harmonic difference passing
the lower tests. Use only the [AT13 free pair](AMT-PLANAR-GRADIENT.md)
and smooth open-disk data. No campaign or physical admission under
the [relativity gate](../../.tasks/task-shatter-relativity.md).

## Verdict · pass; fourth order is sharp for the local jet test

The reviewed text matches `f949cf9`. The conclusion is uniqueness of
the load in the common forward domain of dependence, conditional on
the paired free waves. Fourth order refers to time derivatives of
gradient compatibility at the initial slice, not extra measured load
rates or a sufficient existence criterion for general Clebsch data.

### Where continuation actually happens

The disk admits stream functions. After removing the time-only wave
defects, equal curl and equal slip make the initial half-difference
`u` harmonic with spatially constant rate; affine gauge kills that
rate. The static harmonic extension is the unique difference wave
inside the cone. If constant, it changes no velocity. Otherwise
`u_x−i u_y` is holomorphic and not identically zero, hence has isolated
zeros. On the complement both initial velocities have squared norm
`s(1+F′²)>0` by load equality. This justifies both quotient tests
locally even if the mean velocity vanishes.

* A single nonzero wedge value gives an open patch meeting this
  complement. The [AT13 classification](AMT-PLANAR-GRADIENT-REVIEW.md#the-remaining-equation-fixes-the-wave)
  makes the rescaled chart a similarity there, hence the original
  `u` affine there. Its holomorphic derivative is then constant on
  the disk. The **physical** derivative `grad u·grad M` solves the
  wave equation with zero Cauchy data by equality of load and rate.
  This propagates equality without continuing a traveling profile.
* With zero wedge throughout, `ΔM(0)=0`. The calculation below forces
  `ΔM_t(0)=sG″=0` on every regular patch. Smoothness extends this
  physical identity to all critical points. Thus `M(0)+t M_t(0)`
  solves the wave equation on the disk and agrees with M inside
  the cone. Both coefficients have zero derivative along `grad u`
  by the initial equalities; no commutator with a variable vector
  field is needed. No patchwise constants have to be glued.

In both cases the shared slip cancels in `α³(D₊−D₋)=4 grad u·grad M`.
Only the harmonic difference uses analytic continuation. Extending
smooth mean data by analyticity, or evolving separately inside small
charts and taking the union of their cones, would not justify this
domain of dependence.

### Fourth coefficient, including the moving tangent

Write `Wσ=Rσ,v ψσ,u−Rσ,u ψσ,v` with spatial derivatives. The
[local differential test](AMT-PLANAR-GRADIENT-REVIEW.md#chart-and-time-jets)
works modulo any fixed time order: `d log|l|=Rσ dψσ` requires
`Wσ=0`; conversely integrate the closed forms coefficientwise on a
small disk, first for `log|l|`, then for β from `r/l`. Only spatial
integration occurs, with nonzero initial multiplier.

For `F′=a`, set `d=1+a²`. Initially the numerator `PM` and its
second time derivative vanish, while the denominator has value d
and rate `2aG′`. Thus `R_t=G″/d=k` is constant by `W_t=0`, and
`R_tt=−4kaG′/d` is constant by `W_tt=0`. Its v derivative is
`−4ak²`; for nonzero k this removes a. Translation and gauge then
give `G=kv²/2`. With `[j]` denoting Taylor coefficients, the wave
recursion gives

    PM = kt + k(Ps)t³/6 + O(t⁵),
    Qσ = 1 + k²v²t² + σ k s_u t³/3 + O(t⁴),
    [3]Wσ = σ k B_v,                 B=Ps/6−k²v²,
    [4]Wσ = −k²(s_uv/3 + v B_u).

The last term comes from `−Rσ,u ψσ,v` since `[1]ψσ,v=kv`.
It has the same sign for both streams. Holding the tangent fixed
would wrongly remove it.

### Independent polynomial check

For nonzero k these equations give `B=B(u)` and
`s=A(u)+C(v)−3v²B/2`. Taking `∂uv` of
`A″−9B+C″=(6k²+3B″/2)v²` gives `3v B‴=0`; every open rectangle
contains nonzero v. With `B″=b`, separation leaves `A″=9B+const`
and `C″=(6k²+3b/2)v²−const`. Hence the quartic coefficients of
`u⁴,u²v²,v⁴` are `p=3b/8, q=−3b/4, h=k²/2+b/8`.

No angular argument is needed. In `s Ps−s_u²−s_v²` the pure sixth
powers have coefficients `2p(q−2p)` and `2h(q−2h)`. The first
is `−8p²`, forcing b zero; the second then equals `−k⁴`. Lower
degrees cannot cancel either. Polynomial equality on the patch
suffices even when the chart omits the origin.

### Counterexample to stopping at third order

Take `k≠0`, `c=3k²/8`, `u+iv=1/(√c (x+iy))` on a small disk
where `uv≠0`. Then `s=c(u²+v²)²` and `Ps=16c(u²+v²)`. Use the
free mean wave with `M(0)=0`, `M_t(0)=kv²/2`, and streams `M±u`.
The initial wedge vanishes and slip is common; `M_u=M_tu=0`
initially gives both load equalities. Now `B=k²u²`, so all tests
through cubic order pass, yet

    [4]Wσ = −3k⁴uv,
    [3] α³(D₊−D₋) = (2k/3) s s_u ≠ 0.

Exchanging the streams reverses the contrast. This pair fails
maintained orthogonality, as required; it defeats only the weaker
jet hypothesis. As a positive control through a genuine critical
point, take `u+iv=(x+iy)²`, `M=(a+dt)v`. Both streams are harmonic
and affine in time, with constant Clebsch multipliers and smooth
conjugates even at the origin. The common load continues there
although neither quotient is defined there.
