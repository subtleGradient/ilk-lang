# Independent audit of AT96

## Freeze · 2026-12-13

Review [AT96](AMT-ROTATION-MOMENTS.md) (initial worktree blob
`b13ac64d96890e45de7080bb9b89420dd2e09016`), starting only from
[AT89](AMT-ROTATION-LONGITUDINAL.md). Record any revision checked.
Before analytic checks: require the precise domain, regularity and constraints
to survive each reduction; independently derive the elliptic estimates,
convolution bounds, induction (including endpoints and uniform constants)
and Carleman conclusion. Try degenerate modes and limiting cases. Fail any
unsupported implication, distinguish repair from extra hypothesis, and retain
only the scope proved. Mathematical review only; no campaigns.

## Verdict · pass for the threshold mode

Checked the frozen blob against AT89 blob
`6dc3bae25e7ef8a547f8886bc64f96ddd5a310e6`. No extra tail, moment,
or unique-continuation hypothesis is needed. The dichotomy concerns
**harmonic projections** of moments; trace moments need not vanish.
The full exclusion also uses the separate [subgap theorem](AMT-ROTATION-YUKAWA.md)
and [return reduction](AMT-ROTATION-RETURN.md). This audit starts at
their stationary AT89 problem, not at the proposed material action.

### 1. Elliptic estimates and the one-slice issue

Work on all of three-space, at rest, with smooth fields, uniform spatial
L² bounds, stationary `2/3<g≤1`, and bounded second spatial derivatives
of `S=(r,d,b,p)` on one slice. Use AT89's finite temporal spectrum,
absence of static parts and original constraints, not just its wave rows.
The negative frequencies are conjugates. At frequency one the spectral
shift is zero; all entries of the transformed matrix are bounded by

    C (|1−g| + |∇g| + |∇²g| + |∇g|²).

Indeed the reciprocal powers are bounded and
`Hess log g = Hess g/g − ∇g⊗∇g/g²`. On the selected slice
`1−g=a|S|²`; bounded fields and Hessians bound first derivatives by
line differences. L² and uniform continuity imply uniform vanishing
at infinity, then short line differences give vanishing gradients.
Thus even the `S ∇²S` term vanishes there. This proves boundedness and
uniform smallness at infinity before any rate estimate.

Write D for temporal differentiation on the finite array X of modes.
From `w=−gp`, `E=gd` and AT89 §1 the expanded rows are

    curl r=b,                 div r=−Dp/g−∇log g·r,
    curl d=Db/g−∇log g×d,     div d=p,
    curl b=−Dd/g−r−∇log g×b,  div b=0,
    ∇p=d−Dr/g−p∇log g.

In particular the sign in `div(gr)` comes from `w_t`, and the curl
of `gd` loses the gradient of w. All coefficients are bounded with
one bounded derivative. For each vector row the squared Fourier norms
of curl and divergence sum to `|ξ|²` times the squared vector norm.
This gives H¹ directly in distributions from L²; differentiating the
rows gives H² by the same identity. The scalar row needs no inversion.
Finite summation at the chosen time now gives `S∈H²`. Cauchy–Schwarz
on `S²,S∇S,S∇²S,(∇S)²` gives L¹ for the first three matrix bounds,
and boundedness of `∇g` handles its square. No L¹ field assumption.

For each transformed mode, L² and the equation give global H² by
Fourier transform, hence uniform continuity and decay. For each lower
frequency ν use `0<μ<√(1−ν²)` in [AT94 §1](AMT-ROTATION-YUKAWA.md#1-decay-of-all-modes-below-threshold):
the truncated exponential test leaves `1−ν²−μ²>0` to absorb the exterior
matrix norm. This works separately even with a threshold mode present;
no Hermitian sign or common positive gap including one is available.
Interior H² from L², then boundedness and interior W²,⁴ give C¹ control
on smaller balls, preserving exponential or fixed power rates. Undoing
the weights and using `b=curl r,d=(Dr−∇w)/g,p=−w/g` therefore gives
`X=O(R⁻ˢ)` whenever the top Y has that bound.

For cutoffs on nested fixed balls the L⁴ norm of a vector gradient is
controlled by L⁴ curl and divergence via double Riesz transforms.
Cutoff errors cost X, then ∇X on the second pass; differentiating the
rows costs only the bounded first coefficient derivatives. Thus X has
local W²,⁴ norm `O(R⁻ˢ)` uniformly in the center, giving the same C¹
rate. Products give `1−g,∇g=O(R⁻²ˢ)` and local `‖M‖₄=O(R⁻²ˢ)`.
Pointwise `S∇²S` only gives `O(R⁻ˢ)` using the original slice. This
weaker estimate suffices below; no third derivative enters.

### 2. Newton inversion and the base case

`f=MY∈L¹∩L∞`. For any tail h of f, convolution against the absolute
Newton kernel costs at most `C(d²‖h‖∞+‖h‖₁/d)` uniformly, by radial
integration inside d and the kernel supremum outside. Take d small,
then the tail distant; the compact remainder decays. Thus `K*f` tends
to zero, solves the same Poisson equation distributionally and differs
from Y by an entire vanishing harmonic function. The same split for
the matrix tail gives small operator norm on bounded functions. The
weight ratio costs only the additional `C‖Mₑ‖₁` by the triangle
inequality in AT96 §2. The compact source with the actual Y fixed
gives bounded weighted data. The weighted fixed point is bounded,
so uniqueness in the larger space gives `Y=O(R⁻¹)` without assuming it.

Now `|y| |f|≤C|M|` at infinity. The interior mean-value error and
the missing exterior monopole are each at most `C R⁻² ∫|y||f|`.
For the actual exterior convolution the split gives

    C R⁻ˢ (d² R⁻ˢ + 1/d),   d=R^(s/3).

The error at s=1 is uniformly smaller than `1/R`; a nonzero vector
monopole would make the radial L² integral diverge. With that coefficient
zero the map `s ↦ min(2,4s/3)` gives `1 → 4/3 → 16/9 → 2`.
No borderline second moment is used to reach two.

### 3. Differentiated induction and angular obstruction

At integer `m≥2`, `RᵐY` bounded gives an absolute m-th source moment.
Differentiate the kernel **before** splitting: its first derivative is
locally integrable, and local boundedness of f and L¹ tails justify
the convolution derivative (truncate the singularity and pass locally).
There is no moving-boundary term. For `j=0,1` Taylor's remainder on
the inner half-ball costs `C_m R^(−1−j−m)|y|ᵐ`. Extending coefficient k
costs `C_m R^(−1−j−k) R^(k−m)` times the moment, also for k zero.
Where both distances exceed half R the kernel bound times the tail
mass gives the same order.

In the remaining ball around x the local L⁴ source norm is `O(R⁻³ᵐ)`.
Even for j=1 the singular integral uses `∫₀¹ r^(2−8/3) dr<∞` by
Hölder. At distance k≥1 the shell costs `C R⁻³ᵐ k^(1−j)` by area
and kernel size. Summing gives `O(R^(2−j−3m))`; relative to the target
the exponent difference is `3−2m≤−1`. Constants can depend on m,
never on direction. The base has only the monopole removed. At each
step lower homogeneous sums vanish identically, hence so do their
derivatives. The new sum is harmonic of degree `−m`, giving spherical
eigenvalue `−m(m−1)` by the polar Laplacian.

Undoing the weights costs `O(R⁻³ᵐ)` even for one derivative.
`iW=g div(gZ)` then gives `W=O(R^(−m−1))`, killing the scalar
coefficient; the differentiated expansion independently controls ∇W.
Thus [AT95](AMT-ROTATION-EDGE.md) applies with `l=m−1`, including
uniform errors and `∇g=o(1/R)`. In particular no division by W at
its nodes is necessary. To check the open-patch argument: if the
leading spatial square is nonzero on a patch, AT89's `iZ·Z=Z·∇W`
where W is nonzero forces W identically zero there far out. Then
`div(gZ)=div(Z/g)=0`, and `curl Z=hZ` locally by the axis equation.
Substitution in `curl(g curl Z)=(1/g−g)Z` and dotting with Z give
`(gh)²=1−g²` and `∇(gh)×Z=0`. Thus ∇g is parallel and orthogonal
to non-null Z, hence zero. The limiting g one contradicts nonzero Z.
For null amplitude AT95's rational direction has equal antipodal parity
in numerator and denominator; the spherical null-gradient identity
makes it holomorphic or antiholomorphic, so parity forces constancy.
The homogeneous axis equation then gives planar Cauchy–Riemann on
every noncentral parallel plane, where decay forces zero. Hence the
new sum vanishes, closing the induction for Y and ∇Y.

### 4. Flat tail and order of limits

In `dt dΩ`, `t=log R`, conjugation replaces `∂t` by `∂t−τ`.
At angular degree l the squared symbol modulus is

    (ξ²+(τ+l)²)(ξ²+(l+1−τ)²) ≥ τ²/4

for positive nonintegral half-integers, including l zero. Plancherel
and summation give the claimed inequality for complex vectors. Set
`B=sup R²‖M‖<∞` by the s=2 pointwise estimate and bounded core.
On a cutoff shell of radius L the weighted commutator costs at most
`C (2L)^τ sup_shell(|Y|+L|∇Y|)` since its log-volume is constant.
Send the outer L to infinity **at fixed τ** using any order above
`τ+1`; no estimate uniform in the induction order is needed.
With the inner cutoff at ε, absorption leaves

    (τ/2−B) ρ^τ ‖Y‖_{R≥ρ} ≤ C_ε (2ε)^τ,    ρ>2ε.

Send τ through the half-integers to infinity, then shrink ε.
Continuity covers the origin. Zero Y removes Z and W and hence every
top field component by reconstruction. This contradicts a top frequency
one, without imposing a boundary condition at a finite radius.
