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
