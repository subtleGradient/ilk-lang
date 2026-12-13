# Independent dilation audit

## Analytic freeze · AT90

Review [AT90](AMT-ROTATION-DILATION.md) draft blob
`e8cac4a96bb1c4a5a8dce966b8b4bf651c1714cd`. Recompute the energy
curvature by monomial degree, with the free and sheet limits as
controls. Recover the active rotation generator and its longitudinal
sign from [AT64](AMT-ROTATION-MASS.md). Require compact periodic
variations with no assumed first moment for the virial, checking
the derivative hypothesis against [AT89](AMT-ROTATION-LONGITUDINAL.md).
Independently vary the shift and clock in [AT65](AMT-ROTATION-RECOIL.md).
Reject any inference from canonical to total fixed charges, or from
negative curvature to growth. Exact identities only; no compensation
construction, run or [physical admission](../../.tasks/task-shatter-relativity.md).

**Pass within the stated scope.** Every nonzero snapshot has nearby
lower-energy data at the same canonical rotation charge. The periodic
statement concerns the mean energy of trial loops. Only when the
energy curve is phase independent (in particular for a rigidly
rotating relative equilibrium) does the mean argument directly give
negative curvature at every phase.

## Generator and energy

Write `Y=Ω×x`. Active rotation gives the same skew operator
`A=Ω×−Y·∇` on both vectors. Indeed `J=∫d·Ar` generates
`(δJ/δd,−δJ/δr)=(Ar,Ad)`. The product rule gives

    Ar = Y×b − ∇(Y·r),
    J  = ∫Y·(−d×b+p r).

The second equality needs the stated boundary condition; the plus
sign comes from moving the gradient onto d. For `r=∇φ` this reduces
to `Ar=−∇(Y·∇φ)` and dropping p would lose the entire charge.
The L² dilation is unitary and commutes with A, so it fixes J and
the loop kinetic integral even before this integration by parts.
Translations acquire one extra power of s.

In AT90 notation the integrated quadratic terms have dilation degrees
0 and 2. The quartic terms `−a(U²,2UV,V²)/4` have degrees 3,5,7:
four amplitudes give six powers, the volume removes three, and each
derivative adds one. At one, `∂s²−∂s` multiplies degree n by
`n(n−2)`. Thus the quadratic contribution cancels and the quartic
weights including multiplicity are `3,30,35`. Strict negativity
requires `a>0` and nonzero data. At `a=0` the slope is just `∫V`.
For the [sheet](AMT-ROTATION-SLAB-STABILITY.md) the degrees become
1,3,5 and the weights `−1,6,15`, so the sign argument fails.
The uniform margin bounds S and keeps nearby dilates regular;
`H≥5S/12` supplies integrability. Continuity in the indicated energy
norms suffices for the snapshot test without a differentiable
dilation orbit in those norms.

## Periodic cutoff

Let `D=X·∇+h`, `h=div X/2` for AT90's compact cutoff, equal to
the dilation generator inside R. Spatial integration by parts gives
`∫[(Dd)·r_t+d·D r_t]=0` at each time. Periodicity cancels the time
endpoints in stationarity. With repeated j summed,

    δb = Db + ∇X_j × ∂j r + ∇h × r,
    δp = Dp + ∇X_j · ∂j d + ∇h · d.

Transport integrated over all space contributes `−2h H` to the
integrand. The common amplitude contributes `h g S`; the two
commutators pair with `g(b,p)`. Inside R this totals
`gV−3aS²/4`, precisely the slope density. On the annulus the
absolute integral over one period is bounded for `R≥1` by a fixed
constant times the spacetime tail of `S+|∇r|²+|∇d|²` since
`∇X=O(1)` and `∇h=O(1/R)`. Hence no weighted moment or boundary
trace sequence is needed. The mean slope vanishes, and the degree
test gives strict negative mean curvature for a nonzero loop.

For AT89, stationary g and finite time spectrum give `w_t,b_t`
in spacetime L². The one-slice bounds on entries and second
derivatives bound first derivatives there by finite differences,
so `∇log g` stays bounded by stationarity. From `w=−gp`,
`p_t=−div(g r)` and `b_t=curl(g d)` one recovers

    div r = w_t/g² − ∇log g·r,
    curl d = b_t/g − ∇log g×d.

Together with b,p these control both full gradients by Fourier
curl-div decomposition. For general periodic states the extra
gradient assumption remains part of the test.

## Rest-slice metric check

Use the [Hilbert convention](AMT-ENTROPY-EXCHANGE.md#2-all-components-of-the-hilbert-current)
at fixed covariant R,K and labels. Stationarity eliminates δg of
the auxiliary scalar. A metric shift k tilts the spatial triad,
so `δb=k×E`, `δr=w k`, with E,w unchanged. A clock variation
`δg₀₀=2l` scales E,w by `1+l` and the volume by `1−l` to first
order. Thus the field contributions per N are

    T⁰ⁱ/N = [−g(E×b+w r)]_i = [g²(−d×b+p r)]_i,
    T⁰⁰/N = d·E−p w−ℒ_f = H.

The momentum matches AT64's energy flux. Relative to canonical
momentum per N the difference is `(1−g²)(d×b−p r)`, exactly
the AT65 axis derivative, vanishing in the free limit. Under
dilation the angular integral cancels all explicit powers of s
except those inside `g_s²`. Rest data can satisfy Gauss by resetting
w, but this does not fix the weighted integral. With drift even
Gauss uses the lab components `∂i D^{i0}+j⁰=0`. A fixed-total-charge
test therefore needs its own admissible path and energy accounting.
Neither dynamical growth nor a coupled minimum is decided here.
