# Independent audit of material compensation

## Analytic freeze · AT91

Test [AT91](AMT-ROTATION-COMPENSATE.md), draft blob
`7256de86186bb58093bf4ebb449ee124b94fa9f5`, against the
[AT65 action](AMT-ROTATION-RECOIL.md) and [AT90 dilation](AMT-ROTATION-DILATION.md).
Require exact identities and uniform estimates:

1. Vary lapse and shift at nonzero drift. Check the sign of the
   longitudinal conjugate, an axis-sensitive control, and the cold
   inertia. Reject any uncancelled linear energy cost.
2. Check both forms, label integrability, number and entropy on the
   same slice. Distinguish fixed lab spacing from fixed proper density.
3. Reconstruct the six-charge Jacobian including its torque sign.
   Demand exact nonlinear matching even with overlapping tails, a
   justified order of limits and a cost beating zero-slope curvature.
4. Identify which topology, invariants and cone hypotheses are needed.
   No inference of accessibility, growth or [physical admission](../../.tasks/task-shatter-relativity.md).

**Pass for the stated initial-data comparison.** The frozen blob is
the one in `bf72f7a`. The velocity derivative of lab momentum also
controls the energy cost. This works even where the annulus intersects
a nonzero field tail.

## Lab current at drift

Use the [Hilbert convention](AMT-ENTROPY-EXCHANGE.md#2-all-components-of-the-hilbert-current)
but take the tetrad normal to the lab slice, keeping the spatial
legs fixed. For `δg₀₀=2l, δg₀ᵢ=k_i` its time leg becomes
`(1+l)∂t−k·∇`. At fixed covariant fields and label derivatives,

    δE=l E+k×b,    δw=l w−k·r,    δv=l v+k,    δ√−det g=−l.

Indeed the coordinate label velocity is unchanged and must be
resolved relative to the new normal. Suppress s on the dilated
entries. Set `z=(E,w)`, `c=N(d,−p)=ℒ_z`, `M=ℒ_v`, with the
stationary auxiliary scalar eliminated. The coefficients of l,k give

    T⁰⁰=c·z−ℒ+v·M,      T⁰_space=N(−d×b+p r)+M.

At v zero AT65's axis variation gives
`M=N(1−g²)(d×b−p r)`, recovering the rest flux including its
factor `g²`. For crossed nonzero d,b with `p=r=0` at a point,
omitting `v·M` leaves a spurious linear cost along `d×b`.

At fixed c,r,b and spatial material data, implicit differentiation gives

    D_v T⁰_space = D_v M = ℒ_vv−ℒ_vz (ℒ_zz)⁻¹ ℒ_zv =: W,
    T⁰⁰(v)−T⁰⁰(0) = ∫₀¹ t vᵀ W(tv) v dt.

The inverse exists uniformly near the cold zero-field state since
`ℒ_zz=N I` there. At zero field the mechanical action is
`−m−1/2+(m+1)|v|²/2+O(|v|⁴)` by the shape check below. Hence W
tends to `(m+1)I` as both field and velocity vanish. This proves
uniform positive quadratic cost on a sufficiently weak annulus
without assuming its integrated linear term vanishes by symmetry.

## Slice compatibility

For labels X the initial jet `X_t=−v·∇X` is realized locally by
`X(t,x)=X(0,x−t v(x))` to first order. Thus spatial coframes stay
exact and mixed derivatives agree. With unit lab label density,
proper label density and cold n are `Γ⁻¹`; both lab counts are
unchanged pointwise. Projecting lab connectors into the rest space
multiplies their Gram matrix from identity to `I+Γ² vvᵀ` in
initially orthonormal coordinates. By [AT36](AMT-ENTROPY-CURRENT.md)
the shape eigenvalues are `Γ^(−2/3), Γ^(−2/3), Γ^(4/3)`, so
`tr B−3=O(|v|⁴)`. Holding proper density fixed instead would
increase the lab count. Specific entropy and natural metric are
fixed on the slice; subsequent entropy production need not vanish.

The lab constraint is `div c_E+c_w=0`, including derivatives of
the moving constitutive response, since the solved c is prescribed
as a function of x. Taking `r_t=E+∇w` realizes `K=−dR` with
`b=curl r` and gives `b_t=curl E`. No rest-frame divergence or
additional freely chosen temporal potential is required.

## Six charges and the order of limits

Write `F=−d×b+p r` now for the original entries. With
`G_s=1−a(s³U+s⁵V)` the uncompensated charges are exactly

    (P_s,J_s)=N∫ G_s² (s F, x×F) dx.

Since `2|F|≤S` and S is bounded, the weighted moment controls
the s derivative without differentiating the tail. Put `h=s−1`.
The required change of `(P,J/R)` is therefore `O(|h|)` for `R≥1`.

For `q=A+B×y` the derivative of the annular correction at zero
parameters, paired with the same `(A,B)`, is

    ∫ χ(y) qᵀ W(0;Ry) q dy.

Here `B·(y×δT)=δT·(B×y)` fixes the sign. The factors `R³`
and `R⁻³` cancel. Radial averaging gives
`∫χ|q|²=|A|²∫χ+(2/3)|B|²∫χ|y|²`. Uniform convergence of W
therefore gives a positive lower bound independent of large R;
tail anisotropy need not leave the blocks diagonal at finite R.
For each such R the correction is smooth in s and parameters on
a compact annulus and vanishes identically at zero parameters for
every s. The implicit function theorem gives an exact root through
zero with derivative at one bounded by the inverse bound times
the target derivative. Shrinking the interval separately for each
R gives `|(A,B)|≤C|h|` with a common C.

Consequently `∫|v|²=R⁻³∫χ²|q|²≤C′R⁻³h²`. At zero slope choose
R so the resulting energy cost coefficient is less than
`−N E″(1)/4`, positive by AT90 for nonzero data and `a>0`.
Then take h sufficiently small on either side. At nonzero slope
the linear decrease on one side dominates. Keeping R fixed gives
convergence of the compact correction in every finite smooth norm;
the global dilation needs only continuity in the chosen energy or
available Sobolev norms, not a differentiable orbit there.

This excludes a minimum with the six specified charges in the
unbounded bath. It does not impose boost charges, circulation,
fixed support or dynamical reachability. Regular inversion alone
does not certify a signal cone; a cone-restricted comparison needs
an admissible neighbourhood such as AT65's strict weak regime.
No instability or formation conclusion follows.
