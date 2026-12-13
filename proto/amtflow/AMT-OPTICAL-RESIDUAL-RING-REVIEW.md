# Independent check of AT127 · circular coverage

## Freeze

Review [AT127](AMT-OPTICAL-RESIDUAL-RING.md) (working blob
`d88ba5eb222f8d41ab966c9236a6b54221a6a1cb`) from the
[AT126 Hamiltonian](AMT-OPTICAL-RESIDUAL-SPLIT.md#3-an-explicit-reciprocal-control-ours).
Analytic only. Require:

1. Close the cylindrical equations including curvature and constraints;
   derive the defect directly, testing the endpoint κ and zero jets.
2. Check the reduced operator, source measure, vertex mass, cone
   distributions and transport constants against an exact flat control.
   Demand a uniform local bound for the causal correction, including
   poles near the initial slice and field support edges.
3. Establish localization without assuming the desired sign, then test
   all principal speeds and distinguish a per-datum result from uniform
   survival or physical admission. Reject if any step requires a
   strictly positive source, a spatial projection or a positive 3D tail.

## Verdict after `5779a3a`

Pass for each specified smooth datum on a possibly data-dependent
nonzero interval. One terminology correction: the disk integral is
**flux of b**, equal to circulation of r, not circulation of b.

### Reduction and sign

Write `r=f e_θ`, `d=u e_θ`. On a meridional reflection plane the
combined reflection and skew sign change fixes only normal components
of polar r,d and tangential components of axial b. The scalar pair is
even. Rotation and smooth uniqueness propagate these restrictions.
Explicitly,

    b=(-f_z,0,f_ρ+f/ρ),
    f_t=A u,   u_t=∂z(M f_z)+∂ρ[M(f_ρ+f/ρ)].

Thus `b_t=curl(A d)` propagates the constraint, and both azimuthal
divergences vanish even with variable A. Integrating `ρ b_z` radially
from the regular axis gives `ρ f`; reconstruction is not evolution.
For the scalar cylindrical L in AT127, subtraction gives

    Lf=M_ρ f/ρ−M f/ρ²,               Lφ=Z/κ,
    LW=Z/κ−2aA u²+2aM(f_ρ²+f_z²+f²/ρ²)+2a f² φ_ρ/ρ.

Here `A⁻¹ W_t=π/κ−2a f u` vanishes initially along with W.
Inserting `φ=W+a f²` moves `−2a f² ∂ρ/ρ−2a u²` to the left
as operator terms. On the right the coefficient of `u²` is
`1/(2κ)−2a+2a² f²+8a²Y`, nonnegative even at equality in κ.
Besides `(B+P+U)/κ`, the remaining terms divided by `2a` are

    M f_z² + M(x²+y²) + 2a f² x y,    x=f_ρ, y=f/ρ.

The least planar eigenvalue is `M−a f²`, initially `1−2φ`.
Thus even the weaker bound in AT127 suffices by continuity. No
division by f or u, or strict acceleration at a node, is needed.

### Retarded inverse

Put `s²=AM`. For `g=dt²−s⁻²(dρ²+dz²)`, the wave operator is
`∂tt−(∂t log s²)∂t−s²(∂ρρ+∂zz)`. The multiplied defect operator
differs by

    (M_t/M)∂t − A ∇M·∇ − A(M+2a f²)∂ρ/ρ − 2aA u².

In particular the cylindrical weight is already in the drift.
The forcing `AS dvol_g` equals `(S/M) dt dρ dz`, with positive
weight. For constant s the leading kernel integrated over the
future disk at time separation τ with spatial measure `s⁻² dρ dz`
gives τ, hence unit initial velocity mass.

In normal coordinates X about the pole put `E=X·∂`, `h=□Γ+VΓ`
with V the drift. Differentiating a power of Γ gives the coefficient
`4(j−1/2)[E+j+(h−6)/4]u_j` at power `j−3/2`. Thus

    u₀(X)=exp(−∫₀¹ (h(λX)−6)/(4λ) dλ),
    u_j(X)/u₀(X)=−∫₀¹ λ^(j−1)(Q u_{j−1}/u₀)(λX) dλ / [4(j−1/2)].

Smoothness follows from `h(0)=6`. Off the tip Γ is a regular
coordinate on the null surface; continuing the one-sided powers
through noninteger exponents introduces no independent surface mass.
At the tip the leading flat distribution has degree −1 in dimension
three. Two derivatives allow only a delta there; the flat disk test
fixes its coefficient with the external `1/(2π)`. Smooth coefficient
differences vanishing at the pole, lower derivatives and higher powers
all have scaling degree below three after their respective operations,
so cannot add point terms. As a sign control, flat `Q=□+m²` gives
`u_j=(−m²)^j/(2j)!`, hence the exact multiplier `cos(m√Γ)` by
convergent summation. It changes sign at larger times for `m>0`.

After j=6 the future error has power `11/2`; two spatial derivatives
leave at worst `7/2`, with bounded smooth factors, also vanishing at
the vertex. On fixed nested patches its cutoff has uniformly bounded
spatial H² norm for all inner poles. Extend the smooth solution a
short time backwards by local hyperbolicity for patches crossing
release. Solve for the correction with zero past data and this error
as source. Ordinary commuted wave energy on the fixed slab controls
`H²` of the correction by the time integral of the source H² norm
(include the undifferentiated field in the energy). Sobolev embedding
in two space dimensions gives a pole-independent bound C. Causal
uniqueness removes cutoff dependence on inner diamonds. Subtracting
this correction costs at most `2πC√Γ` in the leading numerator;
all higher transport terms cost `O(Γ)`. Since `u₀→1`, the resulting
kernel is positive inside sufficiently short cones and zero outside,
with a locally integrable cone singularity.

### Localization, fronts and limits

The normalized momentum Hessian has extreme eigenvalues `M−12aY`
and A; the spatial block is `M I`. The scalar φ equation has no
principal derivatives (use the independent gradient variable).
The conjugated off-diagonal coupling has norm at most `√(AM)`
because unit-normal curl and scalar gradient act on separate blocks.
This gives smooth symmetric hyperbolic evolution and a finite speed
bound on a short regular slab **before** bounding q. The cold solution
therefore persists beyond the expanded compact support, including
around the axis for sufficiently short time. On a larger compact
annulus all drifts are smooth. A finite normal cover with a positive
Lebesgue number and bounded coordinate speed places each short
backward diamond inside one patch; `0≤Γ≤τ²` there by proper time.
This makes the kernel estimate uniform over that datum. Zero Cauchy
data and the nonnegative forcing now give `W≥0`, including at nodes.

Only now conclude `|speed|≤√(AM)≤M−2aY≤q=M−2aD≤1`.
This bounds support in the supplied bath with joint transport of the
slice and bath. Slip is collinear with rotation (either sign), not
arbitrary transverse slip. The argument supplies neither a common
time over unbounded jets nor a 3D kernel sign. Under the
[admission criteria](../../.tasks/task-shatter-relativity.md) and
[source distinctions](RELATIVITY.md), this checks an invented control:
no carrier for the excess, dynamical bath recoil, physical clock law
or formation from cold rest is established.
