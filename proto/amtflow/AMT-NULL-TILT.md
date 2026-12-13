# Can a broad relative clock tilt amplify skew from a mechanical seed?

## Freeze AT188

In [AT181](AMT-NULL-PUMP.md) reverse-test a rank-two
background: one extra clock tilted uniformly, the
others aligned, two-form zero. Linearize the full
reciprocal system. Resolve constrained transverse
frequencies, energy sign, fastest scale, instability
versus ordinary forcing, and zero-skew mechanical access.
Seek compact compatible finite-detector data and a
controlled finite-time amplification estimate. Compare
the scale with [AT187](AMT-NULL-PUMP-CORE.md). Do not
count a prepared tilt as spontaneous discovery.

## Result · an open long-wave instability band with a preferred scale

In this comparison a small but broad relative tilt is
not just a source of transient radiation. It admits
exponential linear amplification from **zero initial
skew**. For transverse wave number k the unstable band
and fastest rate in the aligned clock bath are

    0<k<√2 |κ g|,      k_max=√(2√3−3) |κ g|,
    γ_max=√(2−√3) |κ g|,

where g is the signed tilt. Neither the length nor
the rate is universal: both depend on the preparation.
This is a reverse diagnostic, not a spontaneous particle.

### 1. Linearize a genuine background

Use [AT181](AMT-NULL-PUMP.md) with

    φ=σ=t,        χ=t+g x,       E=b=0,      0<|g|<1/4.

The clock gradients are constant, the three-form source
vanishes by repeated factors, `Y_χ=1−g²`, and q is one.
All domain and drift bounds hold. This is actual relative
motion, not a simultaneous change of observer. Put
`μ=κg`, `n=x̂`, and let y denote the variation of `σ−φ`.
The first variations of the gauge source are
`J⁰=0`, `J_sp=−g n×∇y`. In the scalar equations
`κ S_σ=−μ n·b`, `κ S_φ=+μ n·b`, `κ S_χ=0`.
In particular `F∧dt∧dx=−b_x d⁴x`. The constitutive
overlap terms do not enter at this order. Thus

    E_t=−curl b+μ n×∇y,       b_t=curl E,
    3 y_tt−Δy=−2μ n·b,        div E=div b=0.

The common variation of φ and σ and the tilted χ
perturbation are free acoustic modes in their respective
frames. The signs are reciprocal: after integration by
parts the coupled subsystem conserves

    ∫ [ (|E|²+|b|²)/2 + (3 y_t²+|∇y|²)/4 + μ y n·b ].

The derivative of the gauge energy is `−μ∫y n·b_t`
and that of the scalar part is `−μ∫y_t n·b`.
The kinetic terms are positive. The indefinite potential
is interaction work, not negative inertia or a changed
principal speed. This integral applies to periodic
perturbations or decaying ones, not to the total energy
of an infinite tilted background.

### 2. Constrained frequencies

For spatial wavevector p, `k=|p|>0`, let `s_θ` be
the length of n projected perpendicular to p. The
magnetic component along that projection couples to y;
the other magnetic polarization is free. Indeed

    b_tt=Δb+μ(n Δy−∇∂n y).

Write `b_parallel` for the coefficient in the **unit**
projected direction and take `X=b_parallel/k`,
`Z=√(3/2)y` in Fourier space. Their second-order
oscillator matrix is

    [ k²                    √(2/3) μ k s_θ ]
    [ √(2/3) μ k s_θ         k²/3           ].

The electric component is fixed by `b_t=curl E`
on the transverse plane, so there is no longitudinal
spurious root. The two squared frequencies are

    λ±=2k²/3 ± √(k⁴/9+2μ² k² s_θ²/3).

The determinant changes sign at `k²=2μ² s_θ²`.
The negative branch is most negative at `s_θ=1` for
fixed k. With `u=k²/μ²` there, maximize
`(√(u²+6u)−2u)/3`; the interior stationary point
has `u²+6u=3`, yielding the stated values. Parallel
propagation, κ zero or zero tilt gives no amplification.
At the nonzero band endpoint the zero-frequency mode
can grow linearly, not exponentially. At k zero the
projection argument is unnecessary: uniform initial
zero skew stays zero. The first-order principal speeds
remain those of AT181, with the tilted clock transformed
by velocity addition. The unstable rate is not a
superlight group or signal speed.

### 3. Mechanical access and finite detector control

Choose a transverse wave `cos(k z)` in the band and
vary the initial σ rate alone by `δ cos(k z)`. All
clock spatial gradients are initially unchanged and
the gauge data stay exactly zero. In particular the
nonlinear charge is zero on this slice. In the coupled
linear subsystem `X=Z=X_t=0`, `Z_t=√(3/2)` in unit
cosine amplitude. For `γ=√(−λ−)`, `ω=√λ+`, the
resulting first variation of the magnetic amplitude is

    b_parallel(t)= μ k²/(λ+−λ−)
                   [sin(ωt)/ω − sinh(γt)/γ].

This follows by spectral projection of the initial
velocity. The early cubic coefficient is `−μ k²/6`,
and the late growing coefficient is nonzero regardless
of the sign of μ. If the two aligned clocks are varied
identically instead, the rank-two zero-field solution
persists exactly while smooth.

For each chosen finite observation time T, replace
`g x` by `g x ζ(x_vec/L)` with a smooth radial cutoff
ζ equal to one on the unit ball, zero outside radius two.
Choose the tilt sufficiently small that every gradient
of this initial profile lies strictly in the regular
domain. At δ zero the φ and σ histories remain equal,
and χ evolves by its independent scalar equation.
Its compact-gradient solution is obtained by scaling
the unit-size clock as `L χ(t/L,x_vec/L)`, hence has
smooth lifetime at least `L T₀` for some fixed `T₀>0`.
Choose L to cover the detector's entire unit-speed past
and `L T₀>T`, reducing T₀ if needed for strict margins.
Cut off the σ rate perturbation outside the same past.
The initial Gauss and gradient constraints still hold.

For this fixed compact experiment, continuity and
differentiation of the symmetric hyperbolic solution
through two parameter derivatives give, at the origin,

    |n·b_actual(T,0)−δ b_parallel(T)| ≤ C(T,L,g,k,κ) δ²

for sufficiently small |δ|. Here the linear coefficient
is unchanged by the cutoff by the domain of dependence;
one can bound C by half the supremum of the second
parameter derivative on the common smooth interval,
using smooth data and two spare Sobolev derivatives.
Thus any prescribed finite gain relative to the rate
seed is attained by first taking T large enough and
then δ sufficiently small. This is not a uniform
nonlinear exponential trajectory to order-one amplitude.

On a radius-L uniform patch the [AT187 tilt norm](AMT-NULL-PUMP-CORE.md)
already costs at least `C_S (4π/3)^(1/3)|μ| L`.
Covering many fastest growth times by a finite detector
therefore leaves the small-tilt residence regime, even
as g tends to zero. No contradiction with fixed-radius
small-data scattering follows. The tilted state is
prepared and the clocks are additional independent
variables; neither their generation by a universal
continuum nor a nonlinear saturated object follows.
All rates, lengths and detectors refer to the same
jointly transformed launch bath. Analytic deduction
after `5d0e92f`.
