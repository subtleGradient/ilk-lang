# Can one fixed compact rate bump force amplified invariant load?

## Freeze AT204

Use [AT202](AMT-NULL-PHASE-RELEASE.md) with one fixed
axisymmetric bump. Test the time growth of the maximum
absolute axial flux against the adjoint Fourier lower
bound. Include the axis, transverse infinity, possible
switches of maximizer, and whether the high-load event
must be inside the sound pulse. Require an actual metric
response with nonlinear remainder. Analytic only.

## Result · one fixed seed suffices, at an electric rather than magnetic event

The second bump of [AT203](AMT-NULL-PHASE-LOAD.md)
is unnecessary if the detector is allowed to search
the causal ball. For a fixed smooth nonnegative radial
transverse bump the growing Fourier sample forces
growth of the maximum magnetic flux. At an instant
when this maximum increases rapidly the magnetic
field itself is **zero** at a maximizing circle, while
the electric field is large. This gives a non-null
linear signal and an amplified quartic metric coefficient.

### 1. Flux controls the Fourier sample

Choose G radial in [AT202](AMT-NULL-PHASE-RELEASE.md),
with the same nonzero integral condition, and normalize
the peak initial σ rate variation to one. Keep this
profile and both longitudinal launches fixed. Use
laboratory cylindrical coordinates x,r,θ with x along
the χ waves. First work with the planar history and
the first variation. Proper axial rotations preserve
the solution. The electric source `m x̂×∇δ(σ−φ)` is
azimuthal. The electric wave equation in [AT203 §1](AMT-NULL-PHASE-LOAD.md#1-remove-the-electric-ambiguity-at-one-event)
therefore gives only azimuthal E: the vector Laplacian
preserves this axisymmetric subspace, equivalently use
the rotationally invariant scalar wave convolution on
each Cartesian component. Induction gives only axial
and radial b. In this section E,b denote these linear
variations.

Define the axial disk flux divided by `2π` by

    Ψ(t,x,r)=∫₀ʳ ρ b_x(t,x,ρ) dρ.

The exact linear identities are

    Ψ_r=r b_x,      Ψ_x=−r b_r,      Ψ_t=r E_θ.

They follow from solenoidality and `b_t=curl E`,
with no integration constant by smoothness at the
axis. Outside transverse radius `S+t` the flux is
zero: it is independent of x there by the second
identity and vanishes outside longitudinal support.
It is also zero at the axis. This uses compactness
of the **perturbation**; the ideal background is planar.

Put `P(T)=max_{0≤t≤T,x,r}|Ψ|`. At the fixed nonzero
transverse Fourier sample of AT202, angular integration
and integration by parts give

    |b̂_x(t,x;k)| = |2π ∫₀^∞ J₀(kr) Ψ_r dr|
                  ≤ 2π k (S+T) P(T).

The endpoint terms vanish and `|J₀′|≤1` by the angular
integral. Thus the sampled potential A, equal in
magnitude to `|b̂_x|/k`, is controlled without an
inverse derivative estimate on the physical solution.

### 2. An exponentially increasing lower bound on flux

Apply the [AT201 two energy estimates](AMT-NULL-PHASE-PULSE-SEED.md#2-a-lower-bound-inside-the-pump)
with the two actual pulses of AT202. The longitudinal
L² norm of m stays bounded throughout. For `t≤T`,
`‖m A‖₂≤C(1+T) P(T)`. First integrate the U energy
and then the A energy from release. At fixed k this
gives

    N_U(T)≤C[1+T(1+T)P(T)],
    N_A(T)≤C T[1+T(1+T)P(T)].

The right-mode functional is bounded by a constant
times their sum. The [counterpulse estimate](AMT-NULL-PHASE-RELEASE.md#3-pay-for-the-second-pulse-over-the-entire-future)
therefore implies, for all sufficiently large T,

    P(T) ≥ C₀ exp(λT)/(1+T)³

for a fixed positive C₀. This step needs the projection
itself, not merely a pointwise lower bound on b.

### 3. A non-null event even when maximizers switch

The function `p(t)=max_{x,r}|Ψ(t,x,r)|` is Lipschitz
on `[0,T]` by the bounded time derivative and common
compact support. It starts at zero. Integrating up to
a time attaining P(T) gives a differentiability time
with `p′(t)≥P(T)/(2T)>0` and `p(t)>0`. At any
maximizer there, holding its coordinates fixed and
taking both one-sided difference quotients shows
`p′=sign(Ψ) Ψ_t`. No continuous choice of maximizing
circle is needed. Since the maximum is nonzero it
is interior in r and finite in x. Both spatial
derivatives vanish. Hence at that event

    b=0,      |E|≥P(T)/[2T(S+T)] =: B_T.

In particular `B_T` tends to infinity. The maximum
is global in x, so this proof does **not** place the
electric event within the support of m. Restricting
the longitudinal search would introduce boundary
maxima where the radial magnetic component need not
vanish. The paired control remains useful for that
stronger location requirement.

### 4. Return to a physical readout in the comparison

For each fixed T enlarge the χ taper as in AT202,
retaining the entire seed domain. The launch uses
only initially simultaneous rates. Write δ for the
σ rate amplitude. At the selected event the exact
solution satisfies `|b_actual|≤C_T δ²` and
`|E_actual|≥B_T |δ|−C_T δ²` by the smooth fixed-time
error bound. Taking `C_T |δ|≤B_T/4` inside the common
existence interval gives

    1−q ≥ B_T⁴ δ⁴/32.

The leading electric invariant is positive in contrast
to the negative magnetic I of AT203. The metric uses
both invariants in the same jointly transformed bath.
There is no detector-dependent shaping of the seed.
The preparation radius still grows, and no bound
here prevents the admissible δ from shrinking much
faster than the reciprocal gain. This is not a fixed
load at vanishing seed, a species or a persistence
result. Analytic deduction after `259bfed`.
