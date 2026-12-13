# Can PP's observables be readings of one material state?

2026-12-12 · Route toward the [intact-law gate](../../.tasks/task-shatter-law.md) ·
[Checks](shatter/law_common_check.py) · **OURS**

## Freeze

*Frozen before any check below was written or run.*

**Question.** Is there a closed intact law in which PP's observables
(the loads, q, V, Ω, U) are computed from **one** material state, with no
independent plane field λ and no independent channel jets? The material
state is SC-1 with PROPOSED R1: `(Ψ, γ, χ)` with u derived from Ψ, as in
[SC1-RELAX](SC1-RELAX.md). The reading must be compatible with the
sources:

* PP 151–155: the load ledger;
* PP 153 and 1418–1437: `q = P_static/P_c`, with Bernoulli
  `P_static = P_c − P_dyn` along a convective flow;
* PP 1854–1869 and [AC-W2](AMT-WAVE-CURRENT.md): a transverse A-sector
  wave at c;
* [CM 142–167](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L142):
  the material shear speed is `√α c` with inertia ρ, while the photon is
  an isochoric shear oscillation at c with inertia αρ, sharing the same
  modulus.

If no such reading exists, the alternative result is a scoped
obstruction. This lane does not test gradient or derivative energy
couplings; another lane owns those.

**Readings under test.**

| ID | Frame for the velocity loads | Loads |
|---|---|---|
| CM-0 | material u (comoving) | local algebraic functions of `(s, B, γ, χ)` |
| CM-ω | material u | as CM-0, plus A from the material's own vorticity or memory commutator |
| BG | a fixed background frame b (PP 10.2's "baseline metric") | Helmholtz/Clebsch split of the material 3-velocity relative to b |

**Criteria.** Every one must hold for a pass.

1. **Covariance.** The same physical state gives the same U in every
   passive frame. A uniformly moving rest medium is either physically
   equivalent to rest, or the preferred frame is declared as a cost with
   a prediction.
2. **Load liftability.** The loads exist for generic 3D material motion.
   That means `Ω = dR` is closed, `R∧dR = 0`, and the V/R split is fixed
   by the state.
3. **Transport from rest.** Starting from the uniform rest state, both
   compression and rarefaction stay in `0 < q ≤ 1`. The signed
   first-order response of the reading agrees with the material response
   that it claims to measure (PP 153: `q = P_static/P_c`).
4. **Source modes.** The reading reproduces PP's and AC-W2's transverse
   wave at c and CM's two transverse speeds, `√α c` and `c`, from the
   same state.
5. **Costs.** Count every new field, frame and constant.

**Planned exact checks.** Use `c = ρ_τ = n₀ = 1`, `P_c = ½`,
`α = 1/137`, and both masses `m = ½, 1`. No fitted values.

* **K1, mode count at rest.** The SC-1/R1 rest acoustic tensor is
  isotropic, so it has one transverse speed per frequency. Compute
  `c_T²` and `c_L²` and compare them with c, `√α c` and the ratio 137
  that CM requires. Bound R1's transverse phase speed by `c_T`.
* **K2, comoving covariance.** Show that a parity-covariant local
  algebraic vector reading vanishes. Show that the hemitropic commutator
  two-form `[B, γ]` is not closed for an explicit smooth field, so it
  cannot be Ω.
* **K3, Bernoulli.** For steady SC-1 flow from rest,
  `(m+s)γ_v = m+1` along a streamline. Compare `p/P_c` with PP 10.2's
  `1 − v²`: the coefficient at order v², and the speed at which s
  reaches 0. For a linear acoustic wave, compare the signs of `δp` and
  `δq`.
* **K4, BG frame.** A uniformly boosted rest medium has `q = 1 − v²`.
  Give the size of that drift at Earth's speed relative to the CMB
  (`v ≈ 1.23·10⁻³ c`), both as an L load and as a V load.
* **K5, liftability under BG.** Give an explicit divergence-free
  polynomial flow with `v·curl v ≠ 0`, so a single Clebsch pair cannot
  carry its solenoidal part.

**Verdict rule.** A reading passes only if K1–K5 leave it with all five
criteria. Otherwise record which criterion fails, the smallest repair,
and its costs and signed predictions. If any K result contradicts this
plan, report it as found, without retuning.

## Results · 2026-12-12

**Scoped obstruction. No reading passes, and no law is admitted.** On
the frozen checks, no reading of PP's observables as functions of one
SC-1/R1 material state meets all five criteria. The decisive failure is
K1, and it does not depend on the frame. An isotropic material with one
velocity field has **one** transverse speed. For SC-1/R1 that speed is
below `√α c` at every density. The sources need two transverse speeds,
`√α c` and `c`, from the same modulus (CM 142–167), and a transverse wave
at c (PP 1854). That takes a second transverse kinematic variable. A
reading cannot supply one.

`tools/ilk-remote --lane amt-common --no-merge tosh -- nice -n 15 bash -c 'cd proto/amtflow/shatter && ilk-python -B law_common_check.py'`:
**6/6 OK**, exact, on the first complete run. One earlier attempt failed
at rsync, before anything ran, because another lane's file vanished
mid-sync. A scratch mutation run caught all 4 mutations:

* non-relativistic inertia `w = s`;
* PP's Bernoulli substituted for SC-1's;
* enthalpy without pressure;
* `α = 1`.

### K1 · One transverse speed, and it is never c (decisive)

At rest, `c_T² = α/(m+1)`: `2α/3` for m = ½ and `α/2` for m = 1. Both
are below CM's `α`. The longitudinal speed is below c as well
(`0.8205c`, `0.7105c`). Generally `c_T² = αs/(m+s) < 1` at every
density. R1's transverse phase speed is at most `c_T`, because
`k c_T/ω = a − ib` with `a² ≥ 1`. The isotropic acoustic tensor
`c_L² nn + c_T²(I − nn)` gives both transverse polarizations the same
speed, while CM needs a speed-squared ratio of 137.

**Consequence.** The photon channel cannot be a reading of the
material's own shear, whatever the frame and whatever A is derived from.
Two cheaper fixes also fail:

* **Changing SC-1's inertia to ρ = s** gives CM's `√α c` for shear, but
  still no transverse mode at c.
* **Longitudinal modes** are not transverse, and are not at c either.

### K2 · The comoving readings carry no velocity loads

Inversion `−I` fixes every symmetric tensor. So a parity-covariant local
algebraic polar vector is zero, and `V = L = 0`.

The only local two-form is hemitropic: the memory commutator
`[B, γ]`. On the smooth family `B₁₂ = z`, `γ = diag(1, 2, 3)` it has
`div b = 1`. It is therefore not closed, so it is neither `dR` nor
Faraday-compatible. Every joint invariant is even in z, so no prefactor
`f(invariants)` can close it except `f ≡ 0`.

A comoving vorticity reading has `R = 0` pointwise in each comoving frame,
so `dR = 0 ≠ ω`.

**Result.** Covariant local readings leave PP's velocity channels empty.
Only scalar loads remain, `q = f(s, Φ, χ)`, which is the
[cold E4 common state](SC1-E4.md) already tested by
[SC1-RESPONSE](SC1-RESPONSE.md).

### K3 · Bernoulli and signs from rest

**Steady flow.** In the fluid limit (τ → 0, with Q → 0), steady SC-1 flow
from rest keeps `(m+s)γ_v = m+1`, because `dh = dp/n` with `h = m+s`.
Along a streamline, `p/P_c = s²` falls at rate `−(m+1)` per `v²`. PP 10.2
gives `−1`.

* **The pressure drop is larger.** SC-1's is `3/2` or `2` times PP's,
  because relativistic inertia includes pressure (`w = e + p`). PP's
  `P_dyn = ½ρ_τ v²` omits it.
* **SC-1 cavitates first.** It reaches `s = 0` at `v² = 8/9` (0.943c) or
  `3/4` (0.866c). PP reaches `P_static = 0` only at `v = c`.

**A linear acoustic wave.** `δp = s δs` changes sign with phase. The
background-frame reading `δq = −c_L² δs²` is second order and never
positive. In the compression half, the reading's `P_static = P_c q` falls
while the material's pressure rises.

PP 153 identifies `q = P_static/P_c`. If `P_static` means the material's
pressure, that identification fails at **first order**. Otherwise it
measures something other than the material's pressure, and that quantity
must be specified.

### K4 · The background frame costs an absolute-motion signal

A passive boost keeps `U₀₀ = −1`. PP 10.2's `−(1 − v²)` is therefore an
active load relative to a physical frame.

* **With a fixed frame b,** a uniformly moving rest medium has `q < 1`.
  At Earth's speed relative to the CMB (v ≈ 1.23·10⁻³ c), the deficit
  is `1.51·10⁻⁶` as an L load or `2.07·10⁻⁴` as a V load.
* **Without one,** the medium frame is the material itself, and v_rel
  becomes a pattern velocity relative to the material. That is not a
  local function of the state.

**Cost.** Either one global frame, with the prediction above, or a
nonlocal pattern velocity.

### K5 · The split is extra data (found, unlike the frozen plan)

The frozen pointwise version is not an obstruction. For
`v = (y, z, x)`, `v·curl v = −(x+y+z)`, but the gauge
`R = v + ∇φ` with `φ = −(x+y+z)²/6` has `R∧dR = 0`, with
`L = −∇φ` curl-free. The obstruction is global helicity, as in
[AMT-TOPOLOGY](AMT-TOPOLOGY.md#two-global-constraints-the-tensor-does-not-have).

What the check does establish is that the same material velocity admits
two readings, `(0, v, 0)` and `(L, 0, R)`. They give different load
deficits, hence different q, and one has `Ω = 0` while the other has
`Ω ≠ 0`. The background-frame reading needs a split rule, as found at
fixed U in [AMT-STATE](AMT-STATE.md).

### Criteria by reading

| Criterion | Comoving (CM-0, CM-ω) | Background frame (BG) |
|---|---|---|
| Covariance | pass | **fail**: preferred frame (K4) |
| Load liftability | **fail**: velocity loads vanish; commutator not closed (K2) | **fail**: split undetermined (K5) |
| Transport from rest | as cold E4: already excluded or restricted | **fail** at first order (K3) |
| Source modes | **fail** (K1) | **fail** (K1) |
| Costs | — | one frame plus a split rule, and still K1 |

## Smallest repair and its costs

The minimal change consistent with CM is **one constrained transverse
micro-variable** of the same material. Its inertia is CM's `αρ`, and it
shares the material's modulus `μ(s) = αs²`, so the modulus adds no new
constant. The costs:

* three components with their own initial data, so their jets are again
  independent;
* an inertia law `I(s)`;
* a modulus–gradient coupling. That is the gradient-coupling lane's
  territory, and it is **not tested here**.

There is one signed fork at the handoff. With `I = αs`, the speed is
`√s c`, which is superluminal under compression. Only `I ≥ αs²`
keeps the speed at most c everywhere. Equality removes any density
dependence, and with it CM's retardation `c_local = α_s c`. With
relativistic inertia `I = αs(m+s)`, light at rest travels at
`√(2/3)c` or `√(1/2)c`, not c.

## Next discriminator

**Does a gravitating concentration compress or rarefy the medium?**

* Shared-modulus light moves at speed² = `μ/I`. With CM's rest
  normalization that is `s`, so light slows in rarefaction and speeds up
  in compression.
* Observed light slows near masses (Shapiro delay).
* So the micro-field route survives only if gravitating matter rarefies
  the medium around it (`s < 1`, consistent with PP's `α_g < 1`), or if
  `I(s)` rises at least as fast as `s²`.

This is a sign test on a static solution, not a campaign. Hand it to the
gradient-coupling lane together with the cone and static-minimum tests of
SC1-RESPONSE, applied to `μ(s)|∇ξ|²`.

**Gate unchanged.** `task-shatter-law` remains pending.

**Draft for Binyamin (unsent).** If the photon is an isochoric shear of
the same continuum, carrying inertia αρ at the bulk shear modulus, what
part of the medium moves with it? A single velocity field gives one
transverse speed. Is there a second, internal transverse displacement,
and how does its inertia depend on local compression?
