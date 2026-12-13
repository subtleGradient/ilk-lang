# SC-1 + R1 · a finite-duration test

**A resolved packet has a finite total time budget if it keeps a measured
amount of rotation, expansion or shear rate and has bounded rate variation
and endpoint terms.** It may move, oscillate, stop and restart. No lower
bound on its elastic strain, no recurrence and no permanent identity are
needed. The important qualification is *resolved*: energy and a relaxation
time alone supply neither the strength nor the variation bound.

This is a conditional estimate for **our smooth, intact, unforced R1**
in flat full space. It is not a measured lifetime. The initial energy and
heat budget are those of [SC1-LIMIT §§1–2](SC1-LIMIT.md). Use `c=1`,
signature `−+++`, `s>0`, `μ=αs²`, proper relaxation time `τ>0`,
`u=(Γ,q)`, `U=(1,0)`, `z=u−U`, `D=u·∂`. Assume a classical solution on
the time slab `I=[a,b]` and sufficient derivatives for the tests below.
No global future smoothness is assumed.

## 1. Finite test in one place

In an orthonormal instantaneous rest frame write the spatial velocity
gradient as `L=θI₃/3+Σ+Ω` (trace, symmetric trace-free rate, rotation).
All tensor norms are Frobenius unless marked `op`. Set

    k = 2θ²/3 + |Ω|² + |Σ|² ≥ |L|²,        X = ∫_{I×ℝ³} k dt dx.

Let `E₀=∫R(0)` be finite initial relative energy, `H=sχΓ` lab heat.
Choose any justified upper bound `D_max` on the heat produced in the slab:

    D_I = ∫_{I×ℝ³} Q = ∫H(b) − ∫H(a) ≤ E₀ − ∫H(a) ≤ E₀.

For the following explicit version take `μ≥μ_*>0` and upper bounds
`S_*≥sup|Σ|`, `Θ_*≥sup|θ|`. Let `ν` be a certified variation bound
`‖𝒟Σ‖₂ ≤ ν ‖Σ‖₂` in spacetime, in the corotating frame of §2. Let `P_*`
bound the **signed** endpoint change `P` of §2 from above. It may be
replaced by a larger nonnegative bound. Define

    λ = ν + Θ_* + 2S_* + 1/τ,
    A = P_* + 4 S_* D_max/μ_*,       B₀ = λ √(2τ D_max/μ_*).

Then, for `P_*≥0`,

    X ≤ A + B₀ √X,          X ≤ X_max = [(B₀ + √(B₀²+4A))/2]².      (F)

**How to falsify a claimed duration.** Supply an independently justified
lower envelope `ℓ(t)` for `∫_{packet(t)} k dx` on the reported active
times. A necessary condition is `∫active ℓ(t) dt ≤ X_max`. If `ℓ≥ℓ₀>0`,
the sum of those times is at most `X_max/ℓ₀`. If a spacetime set has
`k≥k₀>0` its four-volume is at most `X_max/k₀`. For instance a rotation
rate norm at least `ω₀` throughout volume at least `V₀` gives
`ℓ₀=ω₀²V₀`. The norm uses the antisymmetric gradient, not the curl
magnitude. No values for these envelopes are chosen here. Count overlapping
regions once, or use weights summing to at most one. Use **one enclosing
slab**, not a new full energy budget for every appearance.

If the constants are uniform over increasing slabs, (F) bounds cumulative
occupancy independently of the observation horizon. A bound evaluated
only on a measured slab tests that slab; it is not a forecast. In particular,
one cannot extrapolate a retrospectively fitted `ν`. If the inputs are
intervals, compare lower occupancy with the most permissive certified upper
budget. Overlap is inconclusive, not a survival test.

## 2. Derivation: make the material pay for shear rate

Write `B` for the positive determinant-one elastic tensor in the rest frame,
`d=dev B`, `c=tr B/3−1≥0`. The [heat law](SC1-RELAX.md) says
`Q=μ |d|²/(2τ)`. This alone does not bound the shear **rate** `Σ`.
Use a Fermi–Walker transported spatial triad along a material worldline,
write a dot for its proper-time component derivative and set
`𝒟Z=Ż−ΩZ+ZΩ`. This commutator is required for a rotating packet. It
cancels in a contracted product derivative. The spatial part of
[intrinsic transport (1)](SC1-LIMIT.md#3-translate-to-late-times-without-compactifying-the-memory)
is exactly

    𝒟B = ΣB + BΣ − dB/τ.

Acceleration terms have zero spatial block in this triad. Contract with
`Σ` and differentiate `G=d:Σ=B:Σ`. Because `div(uG)=DG+θG`,

    2(1+c)|Σ|² = div(uG) + d:W,
    W = dev[−𝒟Σ − θΣ − 2Σ² + (BΣ+ΣB)/(2τ)].

The trace subtraction uses the instantaneous rest metric. The
[kinematic divergence](SC1-RECURRENCE.md#3-a-second-divergence-excludes-both-expansion-and-rotation)
supplies the other two channels. With `A_u^μ_ν=∂νu^μ`,

    F = θz − A_u z,        div F = 2θ²/3 + |Ω|² − |Σ|²,
    J = F + uG,            k + 2c|Σ|² = div J + d:W.              (1)

`F` here is kinematic, not energy flux. The lab time component is

    J⁰ = (Γ−1) div_x q − q·∇Γ + Γ d:Σ.

In particular the first two terms need only spatial derivatives. Integrate
over the slab with finite displayed integrals and vanishing spatial flux
(e.g. `J_spatial` in spacetime L¹, using spatial cutoffs). Define
`P=∫J⁰(b)−∫J⁰(a)`. Weighted Cauchy–Schwarz gives the direct diagnostic

    [ X + ∫2c|Σ|² − P ]² ≤ D_I ∫ (2τ/μ)|W|².                   (2)

This is often sharper than (F) and does not require a uniform lower density
if the weighted norm is finite. It has no division by a measured shear or
heat increment. The endpoint term can have either sign: even `d=0` at
an instant does not force `k=0`. On a moving spatial window one must add
the outward side flux of `J_spatial−v_boundary J⁰` and account for heat
flux; alternatively use §3.

To get (F) without a bound on `B`, split `B=I₃+(B−I₃)` in `W`. Since
the eigenvalues straddle one, `|B−I₃|≤2|d|`. The nonlinear remainder
in `d:W` is at most `2|d|² |Σ|/τ`; its integral costs
`4 S_* D_I/μ_*`. The other terms have L² norm at most `λ√X`.
Apply `‖d‖₂²≤2τD_I/μ_*`, drop the nonnegative trace remainder, and
solve the resulting quadratic. If `Σ` vanishes, its derivative vanishes
on the slab interior; do not estimate `ν` by `0/0`.

**Endpoint control from energy and measured slice norms.** Let
`s≥s_*>0`, `μ_*=αs_*²`, `M²=2E₀/[(1/2−2α)s_*²]`,
`N=3E₀/(2μ_*)`. The relative energy bound gives `‖z‖₂≤M` and
`∫Γ²Φ≤N` on each slice, with `Φ=(tr B−3)/2`. Since
`|d|≤2Φ+2√(2Φ)`, a bound for `|∫J⁰|` on either slice is

    M (‖div_x q‖₂ + ‖∇Γ‖₂) + 2 S_* N + 2√(2N) ‖Σ‖₂.

Sum the two bounds or use the actual signed difference. Finite energy
alone does not bound these derivative norms.

## 3. Local windows and unknown endpoints

For any real smooth spacetime cutoff `φ` compactly supported in the
observed slab, put `Xφ=∫φ² k`. Use (1) and integrate by parts, first
on `uG` and then using `F^μ=2θz^μ−∂ν(z^μ z^ν)`. Exactly,

    Xφ + ∫2φ² c|Σ|² =
      ∫ φ d:(φW−2(Dφ)Σ) − 4∫ φθ (z·∂φ) − ∫ zz:∂²(φ²).

All derivatives include time; moving windows incur their actual transport
cost. The middle term costs at most `∫φ² θ²/3 + 12∫(z·∂φ)²`.
Consequently, with `D_supp=∫_{supp φ} Q`,

    Xφ/2 ≤ √[D_supp ∫(2τ/μ)|φW−2(Dφ)Σ|²] + Cφ,
    Cφ = ∫ [12(z·∂φ)² + |zz:∂²(φ²)|].                         (3)

For a cap unweighted by distortion, use `|φ|≤1` and measure
`‖φ𝒟Σ+2(Dφ)Σ‖₂ ≤ νφ ‖φΣ‖₂`. The same split as in §2 gives

    Xφ/2 ≤ Cφ + 4 S_* D_supp/μ_*
            + (νφ+Θ_*+2S_*+1/τ) √(2τD_supp/μ_*) √Xφ.

Use the actual norm in (3) if the taper makes this variation bound
ineffective. A plateau counts the full interior occupancy. On full space
a time-only taper follows by spatial exhaustion under the finite norms
above; `Cφ≤M²∫[12|φ′|²+|(φ²)″|]dt`. Fixed smooth ramps at the two ends
cost a fixed amount independent of plateau duration. For finite spatial
windows persistent boundary terms may instead grow with duration.
Disjoint spacetime supports share `∑D_supp≤E₀−∫H(a)`; sum (3) by
Cauchy–Schwarz, not by resetting the reservoir.

## 4. When only velocity or pressure is resolved

The natural measured quantity is the rest-frame rate, not a raw lab
velocity. Here are two additional sufficient conversions. They have
extra conditions; without them a weak velocity or density reading need
not imply a lower bound on `k`.

**Velocity.** Let `a_u=Du`, `C_q=I₃+qqᵀ/(Γ+1)` and `Γ≤Γ_*`.
The lab spatial gradient is
`∇q=C_q L C_q−(a_u)_spatial qᵀ` in the rotation-free boost basis.
Its mixed spacetime L² norm is at most
`Γ_*²√X+‖|(a_u)_spatial| |q|‖₂=:Y`. With full-space Sobolev constant
`C_S` for `‖q‖₆≤C_S‖∇q‖₂` (apply the scalar inequality to `|q|`),

    ∫_I ‖q(t)‖₆² dt ≤ C_S² Y².

Thus a region of volume `V(t)` with `|q|≥q_min(t)` costs at least
`∫active q_min² V^(1/3) dt` on the left. For a duration-independent cap
one needs an acceleration budget too: for example, if the measured
product norm is at most `ρ‖∇q‖₂`, `0≤ρ<1`, use
`Y≤Γ_*²√X/(1−ρ)`. A nearly uniform boost inside a small observed window
does not by itself supply the gradients or justify this conversion.

**Pressure contrast.** For a smooth compact spatial vector test `ψ(t,x)`
vanishing at slab ends define `p=s²/2`, `w=(m+χ)s+2(p+μΦ)`. A spatially
uniform offset integrates out of `Lψ=∫(p−1/2) div_x ψ`. The lab blocks
are `T^{i0}=wΓq−μC_q d q` and
`T^{ij}=(p+μΦ)I₃+wqqᵀ−μC_q d C_q`. Test momentum conservation against
`ψ`, using `Φ≤3|d|/2`. Then

    |Lψ| ≤ C_S Y ‖fψ‖_{L²_t L^{6/5}_x} + √D_I ‖gψ‖₂,
    fψ = Γ(w+μ|d|)|∂tψ| + w|q| |∇ψ|,
    gψ = √(2τμ) [ (3/2)|div_x ψ| + Γ²|∇ψ| ].

The first term is spatial Hölder followed by time Cauchy–Schwarz; the
second pairs with `√Q`. If a detector supplies a contrast with known sign
against a test and a lower bound on `|Lψ|`, it can use this inequality
without differentiating pressure. For disjoint time packets with both
test norms bounded by `f_*` and `g_*`, respectively, the sum of squared
contrasts is at most `2C_S² f_*² Y²+2g_*²D_I` using the slab norms.
Phase-sensitive tests can follow sign reversals; their time derivatives
are charged. Unbounded heat inertia, a vanishing contrast or norms growing
with the observation interval can remove any useful duration bound.

## 5. What the bound does and does not time

* **Rotation.** In a locally rigid rotating core `Σ=θ=0`, `k=|Ω|²`.
  Its cost in (1) can come from the kinematic divergence. Isolating the
  core and discarding its lateral flux would falsely exclude rotation.
  On full space, sustained core rotation must be matched by endpoint
  change or shear elsewhere. The estimate includes that exterior.
* **Oscillation.** The linear rest relation `ḋ+d/τ=2Σ` gives
  `⟨|d|²⟩=4⟨|Σ|²⟩/(ω²+τ⁻²)` in harmonic steady response.
  Thus `⟨Q⟩=2μτ⟨|Σ|²⟩/(1+ω²τ²)`. This is a local constitutive
  control, not a freely propagating lump. A fixed rate norm can cost
  arbitrarily little heat at high frequency. The derivative in (2)
  is essential. Rigid co-rotation of the axes is not a physical frequency.
* **Long wavelengths and dilution.** The [linear transverse mode](SC1-RELAX.md#4-linear-stress-modes-and-characteristics)
  has `−λ_slow∼c_T²τ |k_wave|²` near zero. No uniform fractional
  relaxation time exists for that linear spectrum, even at fixed quadratic
  energy: spectral packets supported at successively smaller nonzero
  wavenumbers can be normalized to the same energy while their rate
  envelope shrinks. Independently, the cost coefficient `μ=αs²` loses
  coercivity in dilution. The `1/τ` and `τ` factors also preclude a
  uniform estimate over arbitrary relaxation clocks.
* **Heat and scope.** A static heat spot can keep an energy-only detector
  busy forever with `k=Q=0`. There is no universal duration for that
  observable. These examples do not establish arbitrarily long nonlinear
  survival at fixed positive mechanical envelopes. The estimates fail to
  give a uniform cap if the necessary rate, endpoint, regularity, flux
  or contrast controls fail. They do not prove that any candidate forms.
  All diagnostics are read-time contractions; sparse snapshots alone
  cannot bound derivatives between them.

## Exact controls

Freeze `7d399c0`, [checker](shatter/sc1_duration_check.py) `f611e4c`,
[receipt](shatter/sc1_duration.jsonl), tosh 2026-12-12, exit 0.
240 rational local jets, three harmonic responses and three slow roots.
The checker recovers the distortion-rate derivative from the full stress
jet, tests the spin commutator and signed endpoint algebra, differentiates
the improved cutoff current and checks the boosted momentum blocks. No
simulation, lifetime measurement or empirical threshold.

```sh
tools/ilk-remote --lane amt-recurrence --no-merge tosh -- nice -n 15 env \
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/sc1_duration_check.py
```

**Draft for Binyamin, unsent.** In our intact relaxation model a resolved
rotating packet spends a finite budget if its rate variation and boundary
terms stay bounded. Very rapid shear reversals weaken the bound. What
physical observable would constrain that variation in the intended medium?

## Preregistration · 2026-12-12

Analytic diagnostic for the smooth intact [R1 law](SC1-RELAX.md), extending
[SC1-LIMIT](SC1-LIMIT.md) on a finite time slab. Before executable checks:

* Combine the velocity divergence with the corotating distortion transport
  tested against shear rate. Seek a local identity for the squared full
  spatial velocity gradient in the instantaneous rest frame, with an
  observable endpoint/flux current and terms paid for by heat production.
  No lower bound on elastic strain or assumed detector thresholds.
* Derive a spacetime occupancy cap from the available relative energy,
  relaxation time and measured envelopes. Include signed time boundaries,
  a smooth cutoff alternative, disjoint windows, rotation and oscillation.
  Specify what extra conditions convert velocity or pressure observations
  to the tested norm. Expose degeneracies, not a universal lifetime.
* Require exact rational checks against full boosted R1 jets, including
  independent spin, expansion, material acceleration and shear derivative.
  Check the sign of the commutator, trace remainder, endpoint current,
  cutoff integration by parts and squared budget inequalities. Include
  rigid rotation, high-frequency response and spreading/long-wave controls.
  Preserve failed checks. Algebraic or linear controls only; no campaign.
