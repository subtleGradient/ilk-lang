# Independent check of simultaneous release

## Analytic freeze · AT202

Review [AT202](AMT-NULL-PHASE-RELEASE.md), working blob
`a0629241075a97782f601af2eaea579f2adc6b94` above `b2858d9`.
Use the [extra-clock comparison](AMT-NULL-PHASE.md) in the exterior
bath, carrying the initial slice, detector and bath together under boosts.
This is a mathematical check under [relativistic admission](../../.tasks/task-shatter-relativity.md),
not a physical run or source-law qualification.

* Check that the release gives the required compact phase primitives and
  that the sampled equations remain valid during overlap.
* Reconstruct the left mode, including its normalization, side of support
  and singular coefficient. Test cancellation against the actual released
  rate after transport to separation.
* Keep both causal cones. Require an absolute future error smaller than
  the projection at fixed pump amplitude as transverse frequency tends
  to zero. A fixed-time estimate alone fails this test.
* Trace the projection to a local magnetic measurement, then check taper,
  constraints, order of limits and nonlinear remainder. Identify the
  denominator of gain and which pulse, if any, the estimate selects.

## Verdict · passes for finite gain relative to the σ seed

For any requested finite gain there are simultaneous compact rate data
with that gain in the peak bath magnetic component on the **union** of
the two departing coupling layers. The projection uses the right mode;
the measurement need not be on the right. Neither the output amplitude
nor the fraction of preparation work converted has a positive lower
bound independent of the seed in this argument.

### Release and overlap

By the [exceptional speed formula](AMT-NULL-EXCEPTIONAL.md#1-derive-the-acoustic-law-from-both-characteristics),
each invariant moves at its rest speed where the other vanishes.
On a fixed interval long enough to separate the initial support at
outward speeds ≥ c/2, small smooth data stay near rest. The gap then
widens and its phase offset is constant in space and time. The derivative
of this offset at rest in the J direction is `∫J/(2c)=1/(2c)`, and
in the H direction it is zero. The implicit adjustment therefore costs
`O(e²)` and makes both primitives compact. In particular

    F_R(s) = κ e ∫_s^∞ H(v) dv/(2c) + O(e²).

The support of F can be chosen inside a fixed strict-sign interval of
the integral before shrinking e. With σ and φ aligned and the field
zero, variations of the coupling slope multiply zero background sources.
The surviving gauge variation contains `dt∧dχ∧d(σ−φ)` to first order;
the reciprocal clock sources have opposite signs and also contain dt.
Thus only `m=∂x f(χ−t)` enters, even before separation. The optical
axis is φ, at rest. With [AT199's phase](AMT-NULL-PHASE-FRONT.md#2-both-inverses-in-the-front-frame)
the row masses are 1 and 3 and both unscaled sources have coefficient
`√2 k m`. This is reciprocal exchange under the [AT193 balances](AMT-NULL-PHASE.md#1-periodic-action-and-exact-balances);
with e zero there is no linear magnetic drive.

### Left mode and transported rate

Fix e first. At the positive [AT200 root](AMT-NULL-PHASE-PULSE.md),
`r=λ/k^(3/2)=r₀+O(√k)`. The free diagonals are invertible for fixed
positive k, λ; the localized couplings are relatively compact. Index
zero gives a left kernel. Direct elimination in the adjoint uses
`G(−s)` and `J(−s)` from AT199. In particular, writing
`q=(k²+3λ²)/(6cλ)`,

    √k h_U(s) = √2/(6cr) ∫_{−∞}^s exp[−q(s−u)] m_R(u) h_A(u) du.

In the resulting map from h_A to h_A on the profile interval the
prefactor is `O(k^(−1/2))`, but changing the output point changes
the magnetic exponential by `O(k)` uniformly. Subtracting the value
at any one point thus gives operator norm `O(√k)`. A zero value there
would force the whole mode to vanish. Normalize to one; the same bound
then gives `h_A=1+O(√k)`. Since `q=O(√k)`, integration and the transport
equation give `√k h_U=√2 F_R/(6cr₀)+O(√k)` in local C¹. It vanishes
identically to the left. These are not uniform whole-line norm limits.

For the [AT201 functional](AMT-NULL-PHASE-PULSE-SEED.md#1-the-adjoint-detects-a-rate-perturbation),
the U contribution is `3∫h_U[(∂t−2c∂s)U+λU]` in moving coordinates.
At fixed t₀ the sample and its derivatives differ from their k-zero
values by `O(k)` on a common compact support. At zero the upper endpoint
of the free sound integral contributes `V(s+2ct)` to ∂t and the same
term to `2c∂s`; subtraction leaves **V(s)**. The A row is bounded there.
Consequently

    √k L(t₀) = i Ĝ(0,0)/(2cr₀) ∫ F_R F + O(√k).

The sign choice prevents cancellation. This singularity concerns the
normalized detector, not a divergent magnetic field at separation.

### The second pulse remains causally connected

The adjoint magnetic tail on the left has spatial exponent
`(√(λ²+Dk²)+cλ)/D` (the positive spatial root of P*).
Separation by `2cτ`, `τ=t−t₀`, gives at least the claimed decay
`C exp(−dkτ)`, `d=c/√D`. The h_U tail on this side is exactly zero,
so differentiating L leaves only `√2 k ∫h_A m_L U` beyond λL.

For speed b the retarded velocity kernel is the unit-speed massive
kernel at time bt divided by b. Its Bessel factor has modulus ≤1.
Thus the two lab convolutions bound the sum of sup norms by the free
seed bound times `exp(γkt)`, where

    μ = sup_t ‖m(t)‖₁ = O(|e|),
    γ = √2 (1/2 + 1/(6c)) μ.

This includes overlap and all repeated exchanges. Choose `γ<d/2`.
For every upper time the absolute integrated error in the rescaled
projection is at most

    C ‖m_L‖₁ exp(γkt₀) k / [λ+(d−γ)k] = O(1).

Its ratio to the initial projection is `O(√k)` at fixed e. Choosing
k once to put this below one half works for all later linear times.
The argument uses neither acoustic isolation nor a small-k expansion
over an increasing time interval.

### Observable and nonlinear quantifiers

At this fixed k, let H_T be the linear peak of `|b_x|` on the union
where m is nonzero after separation through T. Transverse support area
is `O((1+T)²)` by the unit cone, so `ikA` as a Fourier sample gives
`‖m A‖₂ ≤ C_k (1+T)² H_T`. The lab energy norms of U and then A
are bounded respectively by `C_k[1+(1+T)³ H_T]` and
`C_k[(1+T)+(1+T)⁴ H_T]`, retaining both initial norms at t₀.
They control L since k is fixed and h is square integrable. Hence the
exponential beats the fourth power, but both layers enter this estimate.

Choose T so the linear peak exceeds `2 gain ‖FG‖∞`. On the taper,
freeze the multiplier p in `p(eH+b(e)J)`; replacing the second term
by `b(pe)J` would change the data. The resulting middle offset is
allowed. At fixed T the transverse divergence and the change of the
longitudinal current from transverse gradients are `O_T(R⁻²)` pointwise
through any fixed spatial derivative order. The support volume is
`O_T(R²)`, giving the `O_T(R⁻¹)` Sobolev residual required by the
[AT201 continuation estimate](AMT-NULL-PHASE-PULSE-SEED.md#3-the-transverse-cutoff-can-live-long-enough).
Take R large enough for that estimate and `R>S+2T` for seed radius S.
The exact taper and seeded planar solutions then share an unperturbed
annulus. There is no additive taper error to divide by δ in the detector.

Zero spatial gradients and zero field satisfy initial Gauss. On the
strict near-rest chart, smooth compact perturbations admit two parameter
derivatives on this fixed window with spare spatial regularity. The
magnetic remainder `≤C_T δ²` leaves at least half the linear peak times
`|δ|` for sufficiently small nonzero δ. The denominator is
`|δ| ‖FG‖∞`, not the χ preparation, whose relative work scales as
`e²R²`. Neither continuation at fixed δ for unlimited time nor trapping
follows. The linear infinite-time estimate and the nonlinear finite-time
construction have different quantifiers.
