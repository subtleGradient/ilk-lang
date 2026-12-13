# When does biharmonic curvature actually attenuate strain?

**Stopped by the source reset.** Unfinished comparison, not a
reading of Binyamin's dissipation law. No admission or follow-on.

## Freeze AT298

Test Binyamin's curvature-dependent loss statement against
the static preprint operator and the strain-volume account.
Distinguish spatial bending, irreversible work and measured
propagation. Compare a literal fourth-order damping law
with a finite-speed passive internal response. Require
an all-direction cone, an explicit loss destination,
quantitative long-wave attenuation error, and a separate
test of a mode saturating the cold light cone. No fitted
lengths, particle inputs or physical campaign. Analytic only.

## Result · fourth-power loss is possible with causal fronts, but not on a saturated branch in this class

The source operator supplies a scale dependence, not by
itself a loss rate. A passive comparison below gives a
long-wave amplitude decay rate proportional to the fourth
power of spatial frequency while conserving work including
the receiver. It requires internal state and a gap between
long-wave speed and the signal ceiling. This is **OURS**,
not a claim about which microscopic process Binyamin means.

### 1. Three distinct fourth powers

The [preprint](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L799)
and [Lean variation](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2083)
use the static operator `Δ−r_c² Δ²`. Its symbol is
`−k²(1+r_c² k²)` for spatial angular wavenumber k. The
relative correction is `r_c² k²`. The [condensed wall pressure](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2909)
scales as `R⁻⁴` by differentiating a specified confined
energy with respect to volume. Neither formula fixes a
time scale for irreversible attenuation.

For a real smooth scalar displacement f with decaying
or periodic data, `∫ f_t Δ²f = (1/2)∂t∫|Δf|²`:
positive bending stiffness on the left of a wave equation
stores recoverable work. Instead `∫ f_t Δ²f_t=∫|Δf_t|²`.
Thus a positive coefficient on the latter operator on the
left transfers energy out of the coherent wave. Boundary
fluxes must be included on open domains. Even infinite
time spent at a fixed bend need not consume any work.

Literal `f_tt−v²Δf+νΔ²f_t=0` with `ν>0` has roots
`λ²+νk⁴λ+v²k²=0`, so the underdamped amplitude decays
at `ν k⁴/2`. But its retarded propagator has no finite
front. At complex `k=R exp(iπ/4)` one root grows as
`νR⁴+O(R⁻²)` and the other is `O(R⁻²)`. The Fourier
multiplier taking initial velocity to displacement is
`(exp(λ₁t)−exp(λ₂t))/(λ₁−λ₂)`. At positive t this
violates the exponential-type bound for a spatially compact
distribution (Paley–Wiener), already on one axis. Reject
this as an exact relativistic evolution. A direct diffusion
term on strain has the same problem.

### 2. Construct a finite-speed control

Take a constant future unit bath axis. In its inertial
rest frame let w be a scalar wave rate, u a compatible
spatial vector, A,B two internal spatial vectors and
d a scalar receiver amplitude. Use rates Ω,γ positive
and speeds v,g,h positive. Energy-normalize all slots.

    w_t = v div u + g div A,       u_t = v grad w,
    A_t = g grad w + Ω B,          B_t = −Ω A + h grad d,
    d_t = h div B − γ d,           H_t = γ d².

H records transferred energy in a comoving reservoir,
not a prescribed disappearance of strain. This is a
linear passive test plus its quadratic energy account;
the damping and receiver are proposed physical costs,
not a numerical regularization or a measured coefficient.
For `e=(w²+|u|²+|A|²+|B|²+d²)/2` the exact identity is

    ∂t(e+H) = div(v w u + g w A + h d B).

The skew exchange Ω does no work. Initially zero H
is recoverable by integration along the bath history.
With a constant [energy per displaced volume](AMT-STRAIN-VOLUME.md)
the same identity holds divided by that density. A full
medium would have to provide the reservoir's own momentum,
entropy and pressure response; this is not an AMT stress
completion.

The derivative blocks are symmetric, with nonzero speeds
`±√(v²+g²), ±h` in every direction. All transverse
internal slots have zero principal speed. The energy
flux magnitude is at most `max(√(v²+g²),h)e` by
Cauchy–Schwarz. Impose `max(√(v²+g²),h)≤c_*≤c`
where `c_*` is the allowed rest cone speed on the fixed
background. This gives causal support by the exterior
energy estimate. Equivalently use the bath proper-time
derivative and projected rest gradient/divergence on
orthogonal vectors; transform the bath with the data.
This is a constant-state signal test, not a variable
metric or a bound for nonlinear loaded backgrounds.

### 3. Exact attenuation and a controlled long-wave test

Take a longitudinal mode `exp(λt+i k x)` with w nonzero.
Put `P=(λ+γ)(Ω²+λ²)+λ h² k²`. Direct elimination gives

    u/w = i k v/λ,     A/w = i k g [λ(λ+γ)+h²k²]/P,
    B/w = −i k g Ω(λ+γ)/P,        d/w = ghΩ k²/P,
    (λ²+v²k²)P + g²k² λ [λ(λ+γ)+h²k²] = 0.

Substitute `λ=k y` and divide the polynomial by k².
At zero the two roots `y=±iv` are simple since
`P(0,0)=γΩ²`. Thus analytic sound branches exist near
zero. Averaging the energy identity, or taking the real
part of the Hermitian product, yields the exact **amplitude**
decay rate, with `N=1+|u/w|²+|A/w|²+|B/w|²+|d/w|²`:

    β=−Re λ=γ |d/w|²/N,
    β₀=g² h² k⁴/(2γ Ω²),
    β/β₀=1/( |P/(γΩ²)|² · N/2 ).

This supplies an observable error bound using the actual
mode, with no unknown Taylor constant. For any `0<ε<1`
check `||P/(γΩ²)|−1|≤ε` and `|N/2−1|≤ε` from the
displayed root and ratios. Then

    (1+ε)⁻³ ≤ β/β₀ ≤ (1−ε)⁻³.

Both deviations vanish as `O(k²)` since `λ=±iv k+O(k³)`
and the linear term in P is imaginary. Energy decays at
twice β. For doubling wavelength within this test the
amplitude rate ratio lies between `1/16` times
`[(1−ε)/(1+ε)]³` and its reciprocal factor times `1/16`.
This compares Fourier modes at fixed background, not a
universal relation between a packet's amplitude and its
curvature, or a prediction of a megaparsec length.

### 4. Why the speed gap matters

In any finite constant-coefficient first-order passive
system in energy coordinates `U_t+A(n)∂_n U=S U`,
let A be Hermitian with `−c_* I≤A≤c_* I` and
`S+S†≤0`. A gapless mode tending to speed `c_*`
has a normalized limiting polarization r along a
subsequence, `Sr=0`, `λ/k→−i c_*`. Then `S†r=0`
by semidefiniteness. Left multiply the mode equation by
`r†`, divide by k and take the limit: `r†A r=c_*`.
Equality forces `A r=c_* r`. Thus r itself is an exact
undamped wave. In fact taking the same inner product at
finite k gives `(λ+i k c_*) r†U(k)=0`; the overlap
tends to one along the subsequence. A sequence of strictly
attenuating roots with this limiting speed is impossible.
The negative endpoint follows by reversing n.

So the comparison can model a sublight channel, but
does not explain loss of a wave whose low-frequency
speed already saturates its allowed front speed. Check
the physical channel, nonlinear background, possible
memory spectrum and frequency regime before assigning
the loss to light. This conclusion is scoped to the
finite passive symbol above. Analytic after `f8c1e92`.
