# Does exceptional pressure force a finer transverse localization scale?

## Freeze AT248

Use [AT247](AMT-NULL-TWO-BAND.md) in an entire infinite
spatial cylinder on the two weak actions. Transform
each clock equation separately to its flat graph
coordinates. Test whether the remaining forcing is
cubic in divergence form with exact reciprocal
exchange. Require a bound in physical bath frequency
tails, no small total norm, no shared time-coordinate
assumption and control of initial and final surfaces.
Analytic only.

## Result · an inverse-amplitude cost in an infinite cylinder

The separate graph coordinates remove the quadratic
acoustic interaction, but dividing the transformed
equation by its multiplier does **not** leave the
external reaction as a bare divergence. Keeping the
product-rule term gives a bound in a physical
frequency **moment**, not an unweighted tail alone.

Use the [AT247](AMT-NULL-TWO-BAND.md) notation and
let `P_R` denote the limsup time-average fraction of
work anywhere in `|x_T|≤R`, with unlimited axial
extent. Define

    Ω²=limsup (T𝓔)⁻¹ ∫₀ᵀ ‖∇_x V‖₂² dt,
    V=(a_i,g_i,D,b).

For either action on the weak chart,

    P_R ≤ C [R d² Ω + R² d² Ω²].

Thus nonvanishing residence at fixed R as `d→0`
requires `R Ω` at least of order `1/d`, including
at sound and light speeds. The estimate is trivial
for infinite Ω. By Plancherel the defining integral
is the physical second frequency moment; equivalently
at each finite T integrate the averaged spectral tail
above K against `2K dK` **before** taking limsup.
It does not force a fixed fraction above a particular
frequency; a small tail at much higher frequencies
can pay this cost.

### 1. Transform a single pressure current exactly

Use one clock `φ=t+ψ`, `a=ψ_t`, `g=∇ψ`,
`b₀=1−2a`, `m=(1−4a−2a²+2|g|²)^(−1/2)`.
Here b₀ is a scalar, not a magnetic entry. Set

    τ=c(t−2ψ),    y=x,    U=√2 ψ,    c=1/√3,
    A=U_τ=√2 a/(c b₀),    B=∇_y U=√2 g/b₀,
    H=√(1−A²+|B|²)=1/(m b₀).

This change is monotone on every time fiber in the
weak chart, with uniformly bounded Jacobian and inverse
derivatives. For any conserved current `(π,j)` the
transformed density and flux are

    π′=π−2 g·j/b₀,     j′=j/(c b₀),

by changing variables in the weak divergence law.
For the pure pressure `π=m(1+a)−1`, `j=−m g`,
direct substitution gives, with `k=1/(√2 c)`,

    π′=k A/H + (1+|B|²)/H−1,
    j′=−k B/H−A B/H.

Indeed the second pair of terms is the graph energy
current. Its divergence is A times
`L=∂τ(A/H)−div_y(B/H)` by compatibility `B_τ=∇A`.
Thus the pure pressure divergence becomes `(k+A)L`.
The factor is `k/b₀`, not one.

In the G action the remaining exact clock current
is cubic in the original state V (including the
optional subtraction). Write its transformed pair
as C. The equation is exactly

    L=−div_(τ,y) C/(k+A).

Putting the reciprocal inside the divergence would
also require the derivative of that reciprocal times
C. We keep the entire right side. By bounded smooth
chart derivatives, `|∂C|≤C₁ d² |∂_(t,x)V|`.
The same bound holds for derivatives of the pure
graph corrections `(1/H−1)(A,B)`. Consequently

    |A_τ−div_y B| ≤ C₂ d² |∇_x V|,    B_τ=∇_y A,

where the [regular time inverse](AMT-NULL-TWO-CONE.md#2-regular-first-order-variables)
gives `|∂t V|≤C₃ |∇_x V|` in the original chart.
This is a pointwise forcing estimate, not omission
of the second clock or of the gauge reaction. Repeat
for the other clock using **its own** τ. For `(D,b)`
use physical time: the departure from free Maxwell
is also bounded by `C₄ d² |∇_x V|` since the gauge
flux corrections are cubic.

### 2. Time windows and physical polarizations

Multiply each transformed block by the [AT247 time cutoff](AMT-NULL-TWO-BAND.md#1-exact-forced-free-system)
in **original t** pulled back to that block. Extend
by zero outside the transformed slab. This avoids
any bound on the size of the clock potential or a
common horizontal graph-time slice. Endpoint
derivatives cost at most `C √𝓔` in spacetime L²
by the uniformly bounded inverse Jacobian, the
unit-width bath windows and work conservation.
For sound, the spatial derivative of the cutoff at
fixed τ is parallel to B because `∇_y t=2g/b₀`.
Thus the cutoff B remains curl-free. The physical
Maxwell cutoff preserves both divergences.

Write W for any such block, in its own coordinates.
Normalize spacetime norms by `√(T𝓔)` and let Ω_T
denote the finite-time RMS in the definition above.
We have

    ‖W‖≤C,     ‖∇_y W‖≤C(Ω_T+T^(−1/2)),
    ‖free residual‖≤C(d² Ω_T+T^(−1/2)).

The estimates compare spacetime integrals by change
of variables; no ratio of energies on inequivalent
slices is assumed. The free physical symbols now all
have eigenvalues `±|k_sp|` in their separate charts.

### 3. Integrate the entire spatial frequency range

For each signed free projection write its Fourier
amplitude as F, `r=|k_sp|`, and
`G₀=(ω∓r)F`. The preceding three bounds control
`‖F‖,‖r F‖,‖G₀‖` respectively. Split into:

* `r≤1/R`. The transverse disk argument of
  [AT247 §2](AMT-NULL-TWO-BAND.md#2-a-concentration-inequality-without-a-fitted-bandwidth)
  bounds the squared cylinder norm by `C R ‖F‖ ‖G₀‖`.
* `r>1/R`, `|ω∓r|≥r/2`. The full squared norm here
  is at most `4R² ‖G₀‖²`.
* The remaining region has `r/2<|ω|<3r/2`.
  Partition r into dyadic shells `[K,2K)` above
  `1/R`. Their temporal frequency supports overlap
  at most a fixed number of times. The cylinder
  includes **all times** for the extended block,
  so temporal Plancherel bounds its squared norm by
  a constant times the sum of shell bounds
  `C R² K ‖F_K‖ ‖G₀,K‖`. Cauchy–Schwarz gives
  `C R² ‖r F‖ ‖G₀‖` with no logarithmic loss.

These arguments require neither an infrared cutoff
nor compact longitudinal support. Sum the finitely
many signed projections and change variables back.
The transverse disk is unchanged, and e is bounded
by a constant times the sum of the block squares.
The two omitted endpoint strips cost `2/T` in work
fraction. Taking limsup at fixed R and `d≤1`
proves the claimed estimate. The graph change is a
proof coordinate, not a change in physical light
speed or a time dilation prescription. The detector
and spatial frequency moment refer to the same
jointly transformed bath experiment. Analytic
deduction after `5ebc0a6`.
