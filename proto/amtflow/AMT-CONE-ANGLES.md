# Must the angular energy profile converge on the relative light shell?

## Freeze AT141

Assume [AT140](AMT-CONE-SHELL.md). Test a spacetime
one-homogeneous angular multiplier supported in a bounded
range of radius/time. Use the [AT139](AMT-CONE-INTERIOR.md)
nonnegative Hessian contraction to control deviations of
symmetric transport from radial null motion. Keep the two
mixed slots distinct, require convergence at all weak traces
and check uniqueness of any limiting measure. Analytic only.

## Result · a unique angular measure, not just a radial shell

Under the [AT140 hypotheses](AMT-CONE-SHELL.md) there is
a finite positive measure ν on the unit sphere, of mass
`E₀`, such that for every bounded continuous function f
on three-space,

    lim_{t→∞} ∫ f((x−O)/t) dρ_t(x) = ∫ f(ω) dν(ω).

Convergence holds at all weak trace times. No angular
symmetry or separately integrable skew flux is required.
This describes the late distribution of energy in velocity
coordinates, not its radial pulse shape or a particle count.

### 1. The full spacetime angular error is integrable

Use `s=t+b`, `y=(x−O)/s`, `l=s√(1+|y|²)` and
`n=(1,y)/√(1+|y|²)` from [AT139](AMT-CONE-INTERIOR.md).
Write `P=I₄−n⊗n` in Euclidean component notation and
`D=tr(P S)`. The symmetric deviation current S is a
positive semidefinite matrix in this contraction: at rest
its raised components are `diag(e,p,p,p)`, and changing
inertial frame acts by congruence. This fact does not impose
a dominant energy condition on J.

The [AT139 cutoff proof](AMT-CONE-INTERIOR.md#2-remove-the-outer-boundary-using-the-launch-pressure-budget)
actually gives `∫ D/l dx dt<∞`: retain the whole positive
interior contraction before replacing it by its lower bound.
On `|y|≤K` this controls `∫ D dx dt/s`. In particular

    |m−ρ y|² ≤ ρ (1+K²) D.

Indeed the rows of `U=[−y,I₃]` annihilate n. Apply
matrix Cauchy–Schwarz to `U S e₀` and use
`tr(U S Uᵀ)≤‖U‖² D`. Here e₀ is the coordinate time
unit column. This controls the mixed symmetric transport
in a squared, not necessarily absolutely integrable, sense.

### 2. The momentum pairing has a limit

Take smooth compactly supported f with support inside
`|y|≤K`. Let `Φ=s f(y)` and define

    M(t)=∫ J⁰ν ∂νΦ dx,         A(t)=∫ Φ dρ_t.

These tests have compact spatial support on every finite
time interval. Local conservation gives in distributions

    M′=∫ S:∂²Φ dx,      ∂²Φ=Uᵀ (∇² f) U/s.

The skew drops out of this derivative, not out of M.
Consequently `|M′|≤(1+K²)‖∇²f‖∞ ∫_{|y|≤K} D dx/s`
is integrable in time. The locally absolutely continuous
representative has a finite limit `M_∞`. This is why
one-homogeneous tests are useful: the Hessian annihilates
the radial spacetime direction, including its mixed terms
with the transverse plane. Its kernel can be larger.

### 3. Bounded energy selects the same limit

The energy equation gives
`A′=∫(ρ ∂tΦ+Jⁱ⁰ ∂iΦ) dx`. Its representative agrees
at every time with the weak traces by continuity of the
test and uniform mass bound. Adding M, rather than
identifying the two mixed slots, yields

    A′+M=2A/s+2B,     B=∫ (m−ρ y)·∇f(y) dx.

By §1 and the mass bound, `∫ |B|² dt/s<∞`.
Set `z=A/s`, `u=log(s/b)`. Then

    dz/du=z−M+2B.

The growing homogeneous solution is excluded by
`|z|≤E₀‖f‖∞`. Integrating toward the future gives

    z(u)=∫ᵤ^∞ exp(u−v) [M(v)−2B(v)] dv,
    |z(u)−M_∞| ≤ ∫ᵤ^∞ |dM/dv| dv
                     + √2 (∫ᵤ^∞ |B(v)|² dv)^(1/2).

Both tails tend to zero. This step does not infer that
an L² transport error has a convergent indefinite integral
or a pointwise zero limit. It proves convergence of the
energy observable itself.

### 4. Recover the measure

The limiting functional is positive on nonnegative tests
and bounded in the uniform norm by `E₀`. By density and
the representation of positive functionals it defines one
finite measure. By [relative-shell concentration](AMT-CONE-SHELL.md#3-combine-the-three-regions)
it vanishes off the unit sphere and a compact test equal
to one on a neighbourhood of the sphere has limit `E₀`.
Thus no mass is lost, and the functional extends to
bounded continuous f by a compact cutoff and the same
tail bound. Replacing `s` by t makes no difference by
uniform continuity on compact sets and tightness. This
also establishes independence of b and of any fixed
translation of the observation origin, without repeating
the launch assumption at the translated point.

The measure may be singular; convergence of individual
rays, the full skew tensor, or the material velocity is
not shown. This is an inertial-frame energy measure, not
a Lorentz scalar. Its relation between different launch
slices would require checking the transformed traces.
No real-world radiation or existence claim is made.
Analytic deduction after `ff9401a`.
