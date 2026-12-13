# Does a compact rate disturbance select the unstable scale by itself?

## Freeze AT190

In [AT189](AMT-NULL-TILT-GROWTH.md) remove the prescribed
periodic seed. Test a fixed compact smooth rate disturbance
on a broad tilted background, with an open class of profiles.
Resolve the angular degeneracy of the fastest wavevectors,
time prefactor, pointwise lower bound, nonlinear remainder
and global compact-data existence through departure.
Separate the scale of the seed from that of the tilt and
avoid any planted wavelength. Analytic only.

## Result · the growing band is selected without a periodic seed

In the [AT181 comparison](AMT-NULL-PUMP.md) a fixed
compact rate perturbation with no oscillatory carrier
can produce a seed-independent small load from zero
initial skew. An open set of rate profiles works. The
linear signal grows like `exp(γt)/t` rather than the
single-mode exponential. A smooth compact exterior need
only be prepared out to radius `O(log(1/|δ|))`.
This still requires **relative clock tilt**; the
experiment does not start from uniform rest.

### 1. A circle of fastest frequencies

Use the [AT188 tilt](AMT-NULL-TILT.md) with unit direction
n, fixed `μ=κg≠0`, sufficiently small fixed g, and
`k_*=k_max`, `γ=γ_max`. Initially perturb the σ rate
alone by `δ f(x)` with f smooth and compact, keeping
both gauge entries zero. First work on the uniform
tilt background. Write `p=r ω`, `u=n·ω`, and
`ω=u n+√(1−u²) θ` where θ runs over the perpendicular
unit circle. In the unstable band the positive growth
exponent is

    Γ²=√(r⁴/9+2μ² r²(1−u²)/3)−2r²/3.

Its maximum occurs on `r=k_*,u=0`. In coordinates
`r,u` the matrix `H=−∂²Γ(k_*,0)` is positive
definite: the mixed entry vanishes by evenness,
the u curvature is strictly negative and the radial
maximum is nondegenerate by the strict negative second
derivative of `√(x²+6x)` for `x=r²/μ²>0`.

Use Fourier inversion with factor `(2π)⁻³`. At each
fastest frequency the growing coefficient of b is
`B* n f̂(k_* θ)` by [AT189](AMT-NULL-TILT-GROWTH.md#1-setting-and-measured-threshold).
That of E follows from `b_t=curl E` and transversality:
`i(γ/k_*) B* (θ×n) f̂(k_* θ)`. Define

    C₀=2π k_*² B*/[(2π)³ √det H],
    b₀(x)=C₀ n ∫ exp(i k_* θ·x) f̂(k_* θ) dθ,
    E₀(x)=C₀ i(γ/k_*) ∫ exp(i k_* θ·x)(θ×n) f̂(k_* θ) dθ.

The integrals use angle measure, and are real by reality
of f. The first variation at any fixed bounded detector
is

    (b₁,E₁)(t,x)=exp(γt)/t [(b₀,E₀)(x)+O(1/t)].

Indeed near the circle the growing projector is smooth
and simple, the measure is `r² dr du dθ`, and the
two-variable Gaussian integral gives `2π/(t√det H)`.
The error follows by Taylor expansion about the interior
maximum with odd Gaussian terms integrating to zero;
equivalently use smooth Morse coordinates and bound
the second derivative of the transformed amplitude.
The complementary spectrum estimate is given below.
Thus the leading pattern is transverse to the tilt,
**not** a three-dimensionally localized eigenfunction.

For a fixed nonnegative nonzero smooth bump, even about
the detector, `E₀(0)=0`. With any such fixed bump one
can take the tilt small enough that `f̂` is positive
on the fastest circle by continuity at zero. No carrier
frequency is inserted into f. At fixed such tilt,
`|b₀(0)|>2|E₀(0)|` and `b₀(0)≠0` persist on an open
set under compact smooth profile changes, including
noneven profiles. Not every drive works: the leading
term vanishes if the transform vanishes on the circle.

### 2. Uniform linear and nonlinear bounds

Let L be the linearization in the full first-order
variables at uniform tilt. In addition to the compatible
frequencies of AT188 the unconstrained Fourier system
has only triangular zero-speed rows. For nonzero p,
the transverse clock gradients and longitudinal b are
constant; the longitudinal D can be forced by the
constant incompatible gradient components but has no
feedback into these rows. The restriction to their
zero subspace is the constrained system. At p zero
the spatial gradients and b are constant and the
other rates at most linearly forced. This uses the
linear charge zero and the linear S depending only
on b. No restriction to a finite harmonic set is made.

In a fixed linear energy basis the Fourier generator
has skew-Hermitian principal part and bounded constant
remainder. Its unitary triangularization therefore has
uniformly bounded strictly upper entries: they are
twice the upper entries of the transformed Hermitian
part. Successive integration gives a bound
`C(1+t)^m exp(t max Re λ)` for some fixed integer m
independent of p. Off a small tube about the circle
the spectral maximum has a uniform gap below γ, since
the unstable band is bounded. In the tube separate
the simple growing eigenvalue by its bounded spectral
projector; all other modes have a uniform gap there
as well. This proves the complementary estimate in
§1 and a global operator bound `C exp(γt)`.

Use Fourier norms `|V|_j=∫(1+|p|)^j |V̂(p)| dp`.
For each fixed j the Gaussian bound in the tube and
rapid decay of the initial transform give
`|U₁(t)|_j≤C_j exp(γt)/(1+t)` for the full first
variation. These norms control bounded spatial derivatives
and are product algebras. Construct the finite Taylor
approximation as in [AT189 §2](AMT-NULL-TILT-GROWTH.md#2-a-controlled-logarithmic-interval).
For each fixed order i and j its coefficient satisfies

    |U_i(t)|_j ≤ C_ij [exp(γt)/(1+t)]^i.

For i at least two use induction with one additional
derivative on lower coefficients. In Duhamel the ratio
after extracting the claimed bound is controlled by
`∫₀^∞ exp(−(i−1)γs)(1+s)^i ds`, since
`(1+t)/(1+t−s)≤1+s` for `0≤s≤t`. This uses only
finitely many derivatives for each finite approximation.

Define `a(t)=|δ| exp(γt)/(1+t)`. To avoid a growing
volume loss use a uniformly local H^m error norm, now
with integer `m≥5`. For each center y weight the squared
symmetrized derivative energies through m by
`exp(−√(1+|x−y|²))` and take the supremum of their
square roots. This is equivalent to the supremum of
H^m norms on unit balls by a summable lattice covering.
The weight derivative is bounded by the weight. Local
Sobolev multiplication on enlarged unit balls, summed
with these weights, gives the same error estimate as
AT189: under a fixed small bootstrap bound the error
norm is at most

    C_N exp(Kt)|δ|^(N+1)
       + C_N ∫₀ᵗ exp(K(t−s)) a(s)^(N+1) ds.

In detail one integrates the symmetric top derivative
by parts at each center; the derivative of the weight
costs bounded flux, and the commutators and coefficient
derivatives cost a constant times the squared local
error norm after taking the supremum. The residual is
`O_N(a^(N+1))` in the local norm by the Fourier derivative
bounds and smooth composition. The principal difference
multiplies only the approximate solution's derivatives.
The integrated energy inequality followed by the
supremum gives the displayed Gronwall estimate with K
independent of N, enlarging K for norm equivalence if
needed. Choose `(N+1)γ>K`. The same exponential versus
polynomial integral then bounds this by `C′_N a(t)^(N+1)`.
Choose η sufficiently small after N. The bootstrap
closes wherever `a≤η` from launch; uniform local bounds
control the Lipschitz continuation criterion. The true
solution minus its first variation times δ is `O(a²)`
pointwise, including all smooth field readouts.

### 3. Departure and compact exterior

Take the late crossing `a(Tδ)=η` at fixed η, `|δ|<η`.
The initial decrease if γ is small does not violate
the bootstrap since `log a` is convex. As δ tends to zero,

    γ Tδ=log(1/|δ|)+log log(1/|δ|)+O(1),
    (b,E)(Tδ,0)=sign(δ) η (b₀,E₀)(0)+O(η²+η/Tδ).

With the strict magnetic margin in §1, first fixing η
small and then |δ| sufficiently small gives
`|b|²−|E|²≥c_f η²` for some `c_f>0`. Hence the actual
load `1−q≥c_f² η⁴/8`, from `q²=1−R`. This is a fixed
small observable, not extrapolation to saturation.

Finally let `R_f` contain the entire seed. Replace the
affine tilt by the [AT188 cutoff](AMT-NULL-TILT.md#3-mechanical-access-and-finite-detector-control)
with uniform core radius L chosen larger than
`R_f+2Tδ+1` and `Tδ/T₀+1` for the unseeded scalar
lifespan constant there. One solution is the uniform
tilt plus compact seed just estimated, the other the
cutoff without any seed. The first equals pure uniform
tilt for `|x|>R_f+t`, the second for `|x|<L−t`.
These regions overlap throughout the interval by the
unit signal bound. Glue there to get a **global in space**
smooth compact perturbation through Tδ with the exact
initial zero skew and compatible Gauss. No stability
estimate over a growing taper volume is needed. L may
be chosen of logarithmic order but cannot be held fixed
in this argument. The total prepared work of the tilt
grows with its volume. Rates, scales and detector are
carried jointly under boosts. Analytic deduction after
`7d806f1`.
