# Independent audit of the single-bump flux argument

## Freeze · AT204

Review [AT204](AMT-NULL-PHASE-FLUX.md) (draft blob
`c7b9757d3b9c667934975ca8d491a3a06e48ec08`). Analytic comparison
only, under [relativistic admission](../../.tasks/task-shatter-relativity.md).
Reject the inference if any of these checks fails:

1. Reconstruct the polarization, signed disk identities and Fourier
   normalization, including both radial endpoints.
2. Bound the actual adjoint pairing from above by the running flux
   maximum. Check time powers, frame derivatives and both pulses.
3. Force a simultaneous spatial critical point and large time derivative
   even with ties, switches, or a terminal running maximum.
4. Check causal localization, nonlinear error, invariant sign and
   numerical constant. Identify what stays fixed as gain grows and
   what the event cannot establish.

## Verdict · pass for finite-window gain in the changed comparison

One fixed radial transverse seed suffices. The event is selected from
the linear solution, and need not be tracked as the amplitude changes.
The proof gives no guarantee that the event lies on either sound pulse.

### Disk and sample

Use `e_θ=x̂×e_r`. Proper rotations and uniqueness make the clock
variation axisymmetric. Rotation alone would allow all three vector
components. What removes two is the [linear electric wave source](AMT-NULL-PHASE-LOAD.md#1-remove-the-electric-ambiguity-at-one-event):
it is purely azimuthal, the initial wave data vanish, and the vector
Laplacian acts on this component by the scalar radial/axial Laplacian
minus `1/r²`. Regularity here is Cartesian smoothness at the axis.

As an independent reconstruction let `W=∫₀ᵗ E_θ dτ`. Zero initial
magnetism and positive-curl induction give

    b = curl(W e_θ) = x̂ ∂r(rW)/r − e_r ∂x W.

Thus `Ψ=rW` exactly, including the zero integration constant since
`W=O(r)` at the axis. This gives all three signs and proves zero
total disk flux directly: W vanishes beyond `S+t` and outside the
longitudinal causal interval. Only the variation needs compact support.
With unnormalized transverse transform, integration by parts yields

    b̂_x = 2π k ∫ J₁(kr) Ψ dr.

Both endpoints vanish; `|J₁|≤1` follows by differentiating the angular
average for J₀. Dividing by fixed `k>0` gives
`sup_x |A|≤2π(S+T)P(T)`. A large point value of b alone would not
justify reversing this bound.

### Mode norm

Use the [AT202 projection estimate](AMT-NULL-PHASE-RELEASE.md#3-pay-for-the-second-pulse-over-the-entire-future)
at its one fixed k. Radial nonnegative G with positive integral retains
the nonzero small-k overlap by continuity. For `s=x−ct` write
`D=∂t|s−c∂s`. The [AT201 pairing](AMT-NULL-PHASE-PULSE-SEED.md#1-the-adjoint-detects-a-rate-perturbation)
has integrand `hᵀ M(Du−c∂s u+λu)`. Each row is controlled by

    N_j² = ‖Du_j‖₂² + c_j²(‖∂s u_j‖₂² + k²‖u_j‖₂²).

Indeed h is square integrable and the displacement costs `1/(c_j k)`.
No uniformity as k tends to zero is needed. Both `‖m‖₂` and `‖m‖∞`
are bounded through the fixed overlap interval and thereafter by
translation of the two separated profiles. The lab energy inequality
with row masses divided out gives, taking suprema through T,

    sup N_U ≤ N_U(0) + (√2 k/3) T sup ‖m‖₂ sup |A|,
    sup N_A ≤ √2 k T sup ‖m‖∞ sup N_U/(c k).

Consequently `|L(T)|≤C[(1+T)+(1+T)³ P(T)]`. The exponential lower
bound absorbs the additive term for large T. This checks the cubic
loss without assuming the field resembles a pure growing mode.

### Switching and readout

On a common compact cylinder p is Lipschitz with constant at most
`sup |Ψ_t|`. Up to a time attaining P its derivative integrates to P,
so a positive-measure set has derivative above `P/(2T)`. Choose an
interior differentiability time there; a zero of p would have zero
derivative. For every maximizing point z, the differentiable function
`p(τ)−sign(Ψ(t,z)) Ψ(τ,z)` has a minimum zero at t. Thus all active
signed slopes equal p′, even at a tie. Neither radial endpoint can win.
Spatial stationarity kills both magnetic components, and
`|E_θ|=p′/r≥B_T`. The extra loss is at most quadratic in `1+T`.
Since E is nonzero, the event is in the seed's causal future; a bound
on the radius alone would not prove that. A longitudinal restriction
could lose `Ψ_x=0` at its boundary.

Use the [compact overlap construction](AMT-NULL-PHASE-RELEASE.md#4-from-the-projection-to-a-finite-compact-experiment)
with `R>S+2T+1`. The unseeded skew vanishes. At fixed T the same
smooth field estimate applies to E and b. For `C_T|δ|≤B_T/4` their
exact magnitudes are respectively at least `3B_T|δ|/4` and at most
`B_T|δ|/4`. Hence `I=(|E|²−|b|²)/2≥B_T²δ²/4`. On the regular branch
`1−q=(I²+J²)/(1+q)≥B_T⁴δ⁴/32`. More precisely, with linear electric
value E₁, `J=O_T(|δ|³)` and the quartic coefficient is `|E₁|⁴/8`.
The electric designation uses the preparation bath; the invariant
sign and load survive joint transformation at the matched event.

The quantifiers are gain first, then T, then sufficiently large R,
then all sufficiently small nonzero amplitudes. The normalized seed
and longitudinal profiles stay fixed, not the full preparation:
χ work grows as R² at fixed launch strength. There is no uniform
lower bound on absolute output as δ shrinks, no trapping test and
no admission of the [extra-clock law](AMT-NULL-PHASE.md) as source physics.
