# What must a broad near-gap core look like?

## Freeze AT255

In [AT250](AMT-NULL-TWO-LOCK.md) test smooth isolated
weak periodic families near the relative gap in three
dimensions. Use a controlled slow-space expansion
with quiet exterior and no imposed shape. Resolve
the mean from compatibility, the gap detuning sign,
leading profile equation, work scaling and constrained
size variation. Bound the coefficient errors and
distinguish necessary asymptotics from existence,
radiative solvability and dynamical stability. Analytic
only.

## Result · a focusing profile with a negative size variation

If a periodic weak core has the regular broad scaling
below, its leading envelope must satisfy a focusing
cubic elliptic equation. The frequency must lie
**below** the gap and the work grows inversely with
the amplitude parameter in three dimensions. The
profile is a saddle under a norm-preserving change
of size. This is a necessary test of a putative
family, not a construction of an exact breather.

### 1. The controlled class

Use the [locked action](AMT-NULL-TWO-LOCK.md) in
mass units, G variables, dimensionless relative
value z, and slow positions `X=εx`. On the bath
take periodic perturbations with phase `θ=ωt`,
`ω=1−λ ε²+O(ε³)`. In the canonical chart write

    π_χ=1+b+j,      π_φ=1+b−j.

Assume b,j,z, both spatial clock gradients and D
and magnetic G have expansions through degree three
starting at order ε with remainders bounded by
`C ε⁴` in `C³_θ H⁶_X` over a period. Require
nonzero first relative coefficient, smooth gradients
of potentials, and the same exterior as rest. These
assumptions exclude unresolved short scales at the
orders used, not necessarily smaller radiation.
No radial ansatz, common oscillation phase or fixed
local charge is required. All order estimates below
may be taken in `C⁰_θ H³_X` after the indicated
derivatives: products are controlled by Sobolev
algebra bounds and Taylor remainders by the chart
derivatives through the required orders. In particular
division by ε³ in matching the resonant row leaves
an error bounded by `C′ ε`, with C′ depending on
these uniform norms and the detuning remainder.

### 2. The common mean must adjust

At first order the spatial clock gradients and
Maxwell entries are time independent since spatial
derivatives supply another ε. The relative gradient
is `ε∇_X z` so both leading gradients coincide.
Average the next Maxwell rows: the leading fields
are curl-free as well as divergence-free, hence
zero in L². The averaged sum of clock current
divergences likewise makes the common first gradient
divergence-free, since the leading spatial current
is minus that gradient. Its curl vanishes, so it
too is zero. These steps use the sum, not separate
conservation of the two charges.

The mean temporal rate deviation of each clock
vanishes at each X: periodicity of its spatial
gradient gives zero spatial derivative of the
mean rate and the exterior removes the constant.
The common momentum b is time independent through
order two, since its rate is a divergence of an
`O(ε²)` current. Thus the first coefficient of b
vanishes by the mean-rate identity. At lowest
relative order

    j=ε J+O(ε²),       J=u(X) cos θ+v(X) sin θ,
    z=−(2/3) ε J_θ+O(ε²).

This follows directly from `j_t=−3z/2` and
`z_t=2j/3` at that order. Now F is `O(ε²)` since
G and the wedge both are. All overlap efforts are
`O(ε⁶)` or smaller. Pure-pressure gradient corrections
to the inverse rates start at `O(ε⁴)`. With
`a=(u,v)`, expansion of the common inverse rate by
[AT251 §1](AMT-NULL-TWO-SIDEBAND.md#1-two-different-mean-conditions)
therefore yields

    0=b/3−⟨j²⟩/3+O(ε³),
    b=ε² |a|²/2+O(ε³).

The average here is over θ. A *pointwise* constraint
b zero would have removed the mechanism being tested.

### 3. Project the two resonant harmonics

The exact scalar momentum equations and compatibility
now give, through the necessary orders,

    j_t=−3z/2+ε² Δ_X z/2+O(ε⁴),
    z_t=2j/3−4bj/3+14j³/27+O(ε⁴).

Indeed the spatial difference of the pressure
currents is minus the relative gradient plus an
`O(ε³)` product of rate and gradient deviations,
and z_t is the difference of the two H′ inverse
rates. Differentiation gives

    j_tt+j=2 b j−7 j³/9+ε² Δ_X j/3+O(ε⁴).

On the first harmonic the left side is exactly
`(1−ω²)` times that projection of j. The cubic
projection of J is `3|a|² J/4`. It follows that
the two-component real envelope solves

    −Δ_X a/3 + 2λ a − (5/12)|a|² a = 0.

The sign follows from `1−7/12=5/12`. Freezing
the diagonal charge instead would give the wrong
sign. The scale parameter m entered before the
rescaling, not through a fitted envelope radius.

### 4. Integral tests and size direction

Write `K=∫|∇a|²/3`, `M=∫|a|²`, `Q=(5/12)∫|a|⁴`
on slow space. Pairing the equation with a and
with `X·∇a` gives respectively

    K+2λ M=Q,        K/2+3λ M=3Q/4.

For the latter use a radial cutoff tending to one;
the derivatives of the cutoff times X are bounded
on annuli whose three integrable densities have
vanishing tails. Thus `K=6λ M`, `Q=8λ M` and
λ must be positive for a nonzero L² profile.
At fixed M the elliptic functional without its
multiplier is `K/2−Q/4`. On `a_s=s^(3/2)a(sX)`
it becomes `s² K/2−s³ Q/4`. Its first derivative
at one vanishes and its second is `−K<0`. Other
fixed-norm variations can increase the functional,
for instance by sufficiently high frequency compact
perturbations tangent to the norm sphere, for which
the positive gradient second variation dominates
the bounded potential and norm multiplier. This
identifies a negative direction in the envelope
problem only. M is not asserted to be an exactly
conserved number of quanta of the full theory.

The actual relative work at leading order is
`j²/3+3z²/4=ε² |a|²/3+O_L¹(X)(ε³)`, using
the quadratic Hamiltonian and the two harmonics.
The measured whole-space integral is therefore

    𝓔= M/(3ε)+O(1)

in mass units, uniformly over phase. The error
follows from L² coefficient and L∞ Taylor bounds.
Physical volume adds `m⁻³` at fixed work-density
units. In particular small amplitude does not
mean small total work. This is compatible with
the cost of collective phase preparation.

The estimate does not settle outgoing sound at
twice the fundamental, higher massive harmonics,
nonlinear stability, capture from flat rates or
tails below every algebraic order. The slow scaling
and energy refer to the bath carried with the state
under boosts. No PP admission follows. Analytic
deduction after `64b9579`.
