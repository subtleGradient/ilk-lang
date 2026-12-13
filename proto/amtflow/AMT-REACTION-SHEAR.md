# Can threshold pressure cancellation admit the free shear branch?

## Freeze AT159

Extend [AT158](AMT-REACTION-LONGITUDINAL.md) by restoring
the skew and [AT4](AMT-RECOIL-PULSE.md) weak-scale torsion.
Test the resulting second-order viable support slopes,
including the electric speed coefficient, with a
nonnegative compact temporal load. Compare with compact
solenoidal pure-slip release and its exact free Maxwell
support. Check the effect of a pre-existing load halo
and distinguish coefficients from finite-amplitude fronts.
Analytic only.

## Result · the compact longitudinal control cannot launch pure shear

For the changed stress of [AT158](AMT-REACTION-LONGITUDINAL.md)
the joint coefficient support from compact data expands
at most at speed `v₀=√(a/(2+a))`, `a=α³`. The free
electric field released with zero magnetic entry reaches
unit speed in outer radius. No nonzero such release with
coincident outer radii fits for any positive time.

### 1. A forward cap

Use [AT4](AMT-RECOIL-PULSE.md#1-restore-the-temporal-recoil)
including its smoothness, support and frame scaling. The
added tension changes the symmetric entries by `D,−D I`;
its connection contraction starts beyond second order.
Thus the necessary scalar equation is exactly

    (2D−Z)_tt + ΔZ = 0,     Z=(|b|²−|e|²)/2,    |e|²≤aD.

The first skew is still free Maxwell. For `ξ=(−s,n)`
with unit n add its divergence-free stress M as in the
[corrected square](AMT-RECOIL-CAUSAL-REVIEW.md#worst-boost-and-corrected-contraction).
The test matrix `Q=diag(2D−Z,Z I)+M` gives

    Q[ξ]=2Ds²+(s²−1)|e_parallel|²+|n×b ± s e_perp|².

The split is along n. For `s≥v>v₀` the first two terms
control D strictly: below one the coefficient is at least
`(2+a)v²−a`, above one at least two. This is a sufficient
test band, not an asserted sharp propagation speed.

On any bounded closed interval of such slopes use the
[fixed reflection](AMT-RECOIL-FRAMELESS.md#2-a-fixed-multiplier-repairs-precisely-the-null-directions)
to add `ε M(ξ,Rξ)` with R reversing spatial covectors.
Indeed on `D+|b|²=1` the only zeros have D=e²=0 and
b parallel to n, where this perturbation before scaling
equals `(1+s²)/2`. Compactness gives uniform control of
`D+|b|²` for small fixed positive ε. The symmetrized
matrix still has zero double divergence.

Suppose the initial joint support lies below `n·x≤r`
and `D_t=0` outside that half-space initially, as for
smooth squared velocity loads. For any target time inside
the slab take a smooth g starting at `r+δ`, with slope v
through the target, then increasing steeply enough to
clear the entire common support ball before the slab ends.
The slopes stay in a finite interval for this test.
Test with `(n·x−g(t))₊^k` cut off beyond the support
and in the empty final collar. The initial pairings vanish:
the matrix and its first derivatives vanish on the initial
active half-space by the rate condition and quadratic
field dependence. In the cap, writing `f=n·x−g(t)`,
the integrand after removing `k f^(k−2)` is bounded below by

    [(k−1)c−C f |g″|] (D+|b|²)

with c positive. Large integer k forces the cap empty.
Send δ to zero and v down to v₀. Intersecting all
directions gives radius at most `R_D+v₀t` for initial
joint enclosing radius `R_D` about any specified center.

### 2. Independent free support check

Let `b(0)=0` and e initially smooth, compact, solenoidal
and nonzero, with smallest enclosing radius `R_e` about
the same center. Then `e_t(0)=0` and each component
solves the unit wave equation. Its plane integral at
signed displacement p along n is

    [F_n(p−t)+F_n(p+t)]/2

where F denotes the initial plane integral (integrate
the transverse Laplacian away). By the Radon support
theorem for compact smooth functions, over all components
and oriented planes there are nonzero initial integrals
at p arbitrarily close to `R_e` from below: otherwise
the initial field would be supported in a smaller ball.
At displacement `p+t` the second summand vanishes for
`p>R_e−2t`. Thus the electric support radius is exactly
`R_e+t`, using also ordinary finite propagation. This does
not presume a nonzero field value on the outer sphere.

Consequently `(1−v₀)t≤R_D−R_e`. A prepared load halo
buys at most this much time; the inequality does not
construct a halo solution. Pure slip has `D=|e|²/a`
initially, hence no slack. Conversely zero skew permits
any stationary nonnegative D at this order with zero
second skew, consistent with vanishing cold sound.

These speeds are in the launch bath, with baseline light
one and the whole preparation and detector carried under
boosts. This is a coefficient incompatibility, not a
finite-amplitude front estimate. It rules out extending
the threshold control by merely reinstating the original
free skew and torsion. Analytic deduction after `43014e2`.
