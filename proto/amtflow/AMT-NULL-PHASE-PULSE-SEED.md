# Does a compact mechanical seed amplify inside a returning sound pulse?

## Freeze AT201

Use [AT200](AMT-NULL-PHASE-PULSE.md) with initial
skew exactly zero. Test a compact scalar rate seed,
an adjoint projection, and an observable magnetic
lower bound within the traveling pulse, not merely in
the whole causal ball. Require finite transverse
preparation with global smooth exterior through any
chosen finite detector window and a nonlinear error
bound. Distinguish fixed gain from saturation and
prepared gradients from cold launch. Analytic only.

## Result · arbitrarily large finite magnetic gain on the pulse itself

For a fixed [returning pulse](AMT-NULL-PHASE-PULSE.md)
there is a compact σ rate bump, with no initial field
or oscillatory carrier, giving arbitrarily large peak
magnetic gain **where the coupling varies**. The taper
radius and allowed seed size depend on the requested
gain. Only the initial data are prepared; there is no
subsequent drive.

### 1. The adjoint detects a rate perturbation

Use bath time t, `s=x−ct` and transverse Fourier
transform at `(0,k)` for one fixed sufficiently small
positive k in AT200. Initially work on the planar
χ background. With the polarization and phase of
[AT199](AMT-NULL-PHASE-FRONT.md#2-both-inverses-in-the-front-frame)
the linear sample `u=(A,U)` satisfies

    M u_tt + B u_t + K u=0,        M=diag(1,3),
    B=−2c M ∂s,
    K=diag(−D ∂s²+k²,k²) − √2 k m [[0,1],[1,0]].

K is symmetric and B skew. The equation is exact
at this sample because the background has no transverse
variation. The first variation is compactly supported
at every finite time. The free common perturbation
does not enter. In particular no projection in physical
space drives the field.

At the positive λ from AT200 there is a real decaying
left mode h with `(λ² M−λ B+K)h=0`. To see this on
the full line take the diagonal P,Q of AT199 with
domains H²,H¹ into L² respectively. Each is invertible
by its Fourier multiplier at this fixed λ,k; compactly
supported multiplication by m is compact from either
domain to L² by local compact embedding. The coupled
operator is therefore Fredholm of index zero. Its
nonzero right kernel gives a nonzero adjoint kernel;
the inverse adjoint diagonal equations give the stated
regularity, then smoothness and exponential tails.
In particular `h_U` is not identically zero on
`{m≠0}`: otherwise `P* h_A=0`, then `Q* h_U=0`.

Define the scalar functional using the real h against
the complex Fourier sample:

    L(t)=∫ hᵀ [M u_t+(λ M+B)u] ds.

The equation and adjoint identity give `L′=λ L`.
Take all initial perturbations zero except a σ rate
`δ F(s) G(y,z)` with smooth nonnegative compact bumps.
The linear sample starts at zero with
`U_t=i F Ĝ(0,k)/√2`, `A_t=0`. Choose F supported
where `m≠0` and `h_U` has strict constant sign, and
G supported where `cos(kz)>1/2`. Thus `L(0)≠0`.
This condition persists on an open set of compact
rate changes. Exact nonlinear Gauss holds on the
initial slice since the aligned spatial gradients and
the field vanish.

### 2. A lower bound inside the pump

Let `b₁` denote the linear magnetic variation and
`H(T)=sup |(b₁)_x|` over all transverse coordinates,
`0≤t≤T`, **only at s with `m(s)≠0`**. Since
`i k A` is its transverse Fourier sample, the unit
causal bound on the transverse support gives

    ‖m A(t)‖₂ ≤ C(1+T)² H(T)

in longitudinal L² for every t through T. For each
scalar component V of u use the free energy norm

    N_j(V)²=‖(∂t−c∂s)V‖₂²
                 + c_j² (‖∂s V‖₂²+k²‖V‖₂²),

with speeds `c_A=1, c_U=c`. This is the laboratory
wave norm in moving coordinates, not the degenerate
moving stiffness. Differentiating and integrating
by parts bounds its growth by the L² norm of the
forcing divided by that row's mass. Apply this first
to U forced by m A, then to A forced by m U:

    N_U(t)≤C[1+T(1+T)² H(T)],
    N_A(t)≤C T [1+T(1+T)² H(T)].

For fixed k these norms control all terms of L by
Cauchy–Schwarz. Thus, enlarging C independently of T,

    H(T) ≥ |L(0)| exp(λT)/[C(1+T)⁴] − (1+T)⁻³.

No assumption of mode dominance or of positivity
of the signed pulse kernel enters. The estimate
forces a local signal somewhere in the moving layer,
not just in an expanding exterior shell.

### 3. The transverse cutoff can live long enough

For each chosen finite T use a smooth transverse
cutoff `ζ((y,z)/R)` equal to one on the unit disk
and zero outside radius two, with values in `[0,1]`.
For the unseeded experiment prescribe χ and its rate
from the approximate profile

    χ_app=t+ζ X(x−ct).

This is not imposed during evolution. While the
aligned clocks remain equal, the exact unseeded law
is the single exceptional scalar equation. On every
transverse line at frozen ζ the planar terms solve
it exactly. The two transverse gradients contribute
only `O(R⁻²)` to the proper-rate square; the transverse
current divergence is also `O(R⁻²)`. These bounds
persist through any fixed number of spatial derivatives
by the chain rule on the strict regular chart. Thus the
scalar divergence residual has H^m norm `≤C_m/R`:
its longitudinal width is fixed and its transverse area
is `O(R²)`. Gradient compatibility is exact.

In first-order rate and gradient variables the residual
is multiplied only by smooth bounded chart factors.
For integer `m≥4` the symmetrized H^m difference energy
square root Y obeys `Y′≤C_m Y+C_m/R` while the difference
is small. Here the constants are independent of R:
all derivatives through `m+1` of the approximate state
are uniformly bounded pointwise. In the difference
equation keep the exact principal coefficient on the
error; split it into the smooth approximate coefficient
and its difference. The former uses bounded derivatives
in the commutators, the latter costs `O(Y)` in H^m
by composition and multiplication on the small ball.
No large H^m norm of the approximate background itself
is required. With zero initial error this gives
`Y≤C_T/R` through T for R sufficiently large by
continuation. The exact compact transverse preparation
is therefore smooth throughout the window.

Let the transverse seed radius be S. Take additionally
`R>S+2T+1`. The unseeded solution agrees with the
planar pulse inside transverse radius `R−t`; the
seeded planar solution agrees with the same pulse
outside `S+t`. These regions overlap. For the latter
solution, smooth dependence on δ through two derivatives
on the fixed interval gives

    sup |b_actual−δ b₁| ≤ C_T′ δ².

Indeed one may estimate compact differences about the
smooth planar solution as above, now including the
phase equation, and allow two further Sobolev derivatives
for parameter differentiation. Gluing on the overlap
retains the entire signal region of the linear seed
and gives a smooth solution on all space with compact
initial perturbations. The unseeded taper produces
no skew. The full preparation has finite relative work
of order R² for fixed nonzero pulse and small seed.

Given any desired gain relative to the initial peak
rate perturbation, take T to exceed twice that gain
times `‖F G‖∞` in the lower bound of §2, then choose
R and finally |δ| small enough to retain half the
linear peak. The cone and all detector coordinates
refer to the jointly transformed bath. This does not
give a seed-independent output, a nonzero invariant
load, or spontaneous production of the initial χ
gradient. Analytic deduction after `c9c7395`.
