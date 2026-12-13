# At what strength does a periodic tilt actually become unstable?

## Freeze AT194

In [AT193](AMT-NULL-PHASE.md) allow arbitrary sine amplitude
a at fixed nonzero slope and tilt. Resolve the full Bloch
stability boundary, including oblique wavevectors, Gauss,
long waves and the endpoint. Require a variational converse
from loss of positivity to actual exponential growth and
a comparison with the energy cost of general phase profiles.
Analytic only.

## Result · the sine amplifier requires a strictly larger coupling than one

On a uniform nonzero tilt the periodic comparison has
an exponentially growing real-quasimomentum mode **iff
`a>1`** in [AT193's normalization](AMT-NULL-PHASE.md).
At one there is no such mode but the relative stiffness
has no uniform positive margin. The result covers the
entire linear spectrum on that background, not nonlinear
stability. The conservative `a≤1/4` ground-state range
was not intended as a sharp instability threshold.

### 1. Reduce the physical modes, keeping Gauss

Keep `X=g x`, `Y=0`, `μ=κg≠0`. The coupling in
[AT193 §4](AMT-NULL-PHASE.md#4-what-fails-on-uniform-tilt)
is `μ cos(μ x/a)`. The phase origin is immaterial by
translation. Write `p₀=|μ|/a`. Rotate the transverse
Fourier vector about x to `k ẑ`, with `k≥0`. The
longitudinal Bloch parameter in x is arbitrary. For
`k>0` the coupled divergence-free magnetic components
can be written `b_x=i k A`, `b_z=−∂x A`; induction
then gives `E_y=−A_t`. The other gauge polarization
is free. So are the common clock and tilted χ mode.
The transverse potential A here is just a parametrization
of the physical Fourier components.

For the difference perturbation y set `Z=y/√2`.
Kinetic energy in `(A,Z)` has positive mass matrix
`diag(1,3)` after factoring out 1/2. Using
`ξ=p₀ x`, `l=k/p₀`, the spatial stiffness in units
of `p₀²` has equal diagonal operators
`−∂ξ²+l²` and conjugate off-diagonal multipliers
`±i√2 a l cos ξ` up to the sign of μ. This follows
by inserting `b_x` in the interaction `μ cos(μ x/a) y b_x`
with Hermitian products. There are no gyroscopic time
terms: the two evolution equations equivalently follow
from this potential and the stated kinetic matrix.
Constant unitary diagonalization of the **stiffness**
gives the two scalar tests

    ∫ (|u′|²+l²|u|² ± √2 a l cos ξ |u|²) dξ.

It need not diagonalize the mass. Negative stiffness
still gives negative squared frequency by the positive
mass Rayleigh quotient on a period cell. The corresponding
self-adjoint elliptic problem has compact resolvent;
conversely nonnegative stiffness precludes exponential
growth. For k zero the coupled transverse source in
Ampère vanishes, and `∂x b_x=0`. A possible constant
magnetic flux is time independent and at most forces
the scalar additively. It does not produce a growing
eigenvalue.

### 2. Sharp inequality on every Bloch cell

Write `u=Σ c_j exp(i(j+θ)ξ)` on one `2π` cell,
`−1/2≤θ≤1/2`. Replacing each coefficient by its
modulus preserves both squared norms and bounds the
absolute cosine integral from above by the new cosine
integral, by the nearest-neighbor Fourier formula.
For the resulting function v the `cos(2ξ)` integral
against `|v|²` is nonnegative as well, by the same
formula with separation two. Consequently

    |∫ cos ξ |u|²| ≤ ∫ cos ξ |v|²
       = −2 Re ∫ sin ξ v̄ v′
       ≤ √2 ‖v‖₂ ‖v′‖₂ = √2 ‖u‖₂ ‖u′‖₂.

The product is periodic despite the Bloch phase. Thus
the scalar stiffness is at least

    (1−a)(‖u′‖₂²+l²‖u‖₂²)+a(‖u′‖₂−l‖u‖₂)².

At `a=1,l>0` equality for a nonzero function would
require `v′=−d sin ξ v` with positive constant d and
zero second cosine integral. The first condition gives
`v=const exp(d cos ξ)` and θ zero. Its second cosine
integral is strictly positive, for example by expanding
`exp(2d cos ξ)` in powers of `exp(±iξ)` with positive
coefficients. Hence every fixed positive l has strictly
positive lowest stiffness at one.

For the converse take θ zero, the minus sign and
`u=1+√2 a l cos ξ`. The mean stiffness is exactly

    (1−a²)l² + a² l⁴.

It is negative for every `0<l²<1−a⁻²` if `a>1`.
This gives an actual exponentially growing mode, not
just indefinite conserved work. At one it is `l⁴`
while the mean uncoupled stiffness is `2l²+l⁴`.
The ratio tends to zero. Strict negative trials persist
on an open set of transverse and Bloch frequencies by
continuity; there is no reliance on a single isolated
plane frequency. Principal signal speeds remain those
of AT181. The sign test is in the aligned clock chart,
with all clocks and the detector transformed together.

### 3. Uniform tilt is a restricted energy test

For arbitrary phase profiles the local quadratic
interaction has the form `−f b·∇Y`. At fixed `∇Y`
the least rest quadratic gradient cost from φ and σ
is `|∇Y|²/4`, attained by opposite half gradients.
Adding `|b|²/2` gives a pointwise positive margin
for `|f|<1/√2`, with loss above that value. A spatially
constant f contributes only a divergence, however,
and b must be solenoidal. Thus this lower algebraic
threshold does **not** itself establish a negative
integrated direction. The exact sine result illustrates
the distinction. A test of the ground state requires
admissible spatial phase profiles, finite work and
charge accounting independently of the Bloch problem.
Analytic deduction after `21abf48`.
