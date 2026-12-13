# Which cone is causal if approaching c strains the tensor?

2026-12-12 · **Source audit plus our countertests** · Checks: `shatter/ast_cones_check.py`

## Freeze

*Frozen before any check below was written or run.*

**Tom's question.** If approaching c necessarily increases strain in the
asymmetric tensor, are our causality tests measuring the right local
cone? So far every test (MEET, SC1-TANGENT, SC1-CONE, G1, LAW-SOURCE-*)
has bounded characteristics by the background cone η.

### Source ledger (pinned blobs, checked by hash)

| What | Where | Says |
|---|---|---|
| Stress baseline | [PP 230–232](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L230) | `T = P_c(U − η)`; the deviation is measured from **η** |
| Covariant split | [PP 162–165](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L162) | `S = −q uu + h/q`, with `q = α_s²` and **isotropic** h/q |
| Active kinematic strain | [PP 1425–1437](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1425), [L6 3879](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L3879) | `U′₀₀ = −(1 − v_rel²/c²)` for a boundary moving through the **baseline**. "Temporal dilation, invariant c and Lorentz contraction emerge" |
| Light cone | [PP 2151](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2151) | null cone of S: `v_c = c√(−S₀₀/S_ii) = c q`, refractive index `n = 1/q` |
| Rods | [PP 2136](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2136) | `λ₀² = S_ii dx²` |
| Optical metric | [PP 967–975](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L967), [L6 2290–2303](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2290) | `U^opt = U + (1 − q²)uu`, i.e. Gordon with `n = 1/q`, applied to **U**, not η |
| Michelson–Morley | [PP 2240](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2240), [L6 5714–5728](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L5714) | PP: `L_∥ = L₀α_s`. Lean: `L_arm = L₀α_s`, `v_light = cα_s` (parallel), `t_⊥ = L₀/c` |
| A-sector waves | [PP 1854–1874](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1854) | wave equation with η-raising; phase velocity **c** |
| Measured coupling | [PP 2295](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2295) | raising with S⁻¹ for "physical measurement" |

### Candidate cones

Speeds are in η-units, measured in the rest frame of u.

* **η:** speed 1.
* **S** (the source's light cone): speed q.
* **S⁻¹ used as a metric:** speed 1/q.
* **G = S − AS⁻¹A:** the inverse of `sym(U⁻¹)`. This is the only route by which skew data enter a quadratic cone.
* **Gordon applied to U:** speed² `= q(q² + q − 1)`.
* **Gordon applied to η:** speed q.

### Countertests (claims)

* **X1.** `U_μν X^μX^ν = S_μν X^μX^ν`, so skew data are invisible to U's own cone. `sym((S+A)⁻¹) = (S − AS⁻¹A)⁻¹`. G's speeds:
  * pure e: q along e, `q√(1−e²)` across e;
  * pure b: q along b, `q/√(1+q²b²)` across b.
* **X2.** At unloaded rest (`q=1`, `A=0`) every candidate equals η. Failures at rest, including MEET, cannot be rescued by reassigning the cone.
* **X3.** If q is a comoving scalar, S transforms as a tensor under η-boosts. PP 10.2's `q = 1 − v_rel²` relative to the baseline is **not** covariant: a uniformly moving medium at rest-equivalent state gets `S ≠ η`.
* **X4, clocks.** η-covariant kinematics together with S-clocks and `q = 1 − v²` give `dτ/dt = √q/γ = 1/γ²`. Ion clocks at `v = 0.338c` confirm `1/γ` to `2.3·10⁻⁹` (Botermann et al. 2014), against a predicted 5.8% deviation. **Excluded.** An absolute-frame reading without η-covariance gives `√q = 1/γ`, which is consistent.
* **X5, Michelson–Morley.** With background light speed c and arm factors `(f_∥, f_⊥)`, the result is null iff `f_∥ = f_⊥/γ`.
  * Isotropic S rods (PP 2136 applied to every axis): `t_∥/t_⊥ = γ`, an anisotropy `≈ v²/2`. Earth's orbit gives `5·10⁻⁹` against bounds around `10⁻¹⁷`. **Excluded.**
  * PP 2240's longitudinal-only contraction: null, but this needs an **anisotropic** strain that the covariant isotropic S does not have.
  * The Lean theorem assumes the light speed `cα_s` (`= c√q`) in one arm, while PP 2151 gives `cq` isotropically. That is inconsistent with the source's own cone.
* **X6, Gordon.** The printed `U^opt` double counts refraction. Its speed² is `q(q²+q−1)`, not q², and its cone fails to exist (u becomes non-timelike) for `q ≤ (√5−1)/2`. Gordon on η reproduces PP 2151.
* **X7, stricter tests.** If S is causal, characteristics must satisfy `c ≤ q` in the u frame. SC-1's rest `c_L ≈ 0.8205` then violates the S cone whenever `q < c_L`. Under PP 10.2 that means `v > √(1−c_L) ≈ 0.424c`. For an η-covariant material that is an absolute-motion-dependent violation. For comoving readings, any intact domain must add `c_char(state) ≤ q(state)` (U2 dependent).
* **X8, bimetric order.** All cones with speed ≤ 1 nest inside η, so η's time is a global time function. A wider cone (S⁻¹, speed 1/q) in differently moving regions allows causal loops whenever `q < v`. At `q→0` it becomes instantaneous, and the antitelephone loop returns `vL` early. Superluminal η-results cannot be relabelled causal by adopting S⁻¹.
* **X9, `q → 0`.** For S: speed `q → 0` and proper rate `√q → 0` (frozen, horizon-like). For S⁻¹: a hyperplane. For G with e: `q√(1−e²)`.

**Expected answer.** The sources put light, rods and clocks on S, not η.
* **At rest** nothing changes.
* **Under load** an S-causal law is **stricter** than our η tests, so earlier "causal" domains need `c ≤ q` rechecked once q is fixed.
* **The velocity-strain reading** (Tom's question, PP 10.2) is consistent with experiment only in an absolute frame **and** with anisotropic, longitudinal-only strain. The covariant isotropic S and η-covariant laws both fail X4/X5.
* **No reading** turns an acausal evolution into a causal one by changing coordinates.

## Results · 2026-12-12

**Answer to Tom.** The sources do say that approaching c strains the
tensor (PP 10.2), and they put light, rods and clocks on S, not on η.
Our η-cone tests are therefore not the source's causal cone under load.
The correction runs in only one direction, though: every
source-consistent cone with speed ≤ 1 is **narrower** than η. An
S-causal law must pass **stricter** tests. No candidate cone rescues an
η-acausal result. At unloaded rest every candidate equals η, so the
earlier at-rest failures stand. The velocity-strain mechanism itself
matches experiment only as an absolute-frame, longitudinal-only strain.
The covariant isotropic S of PP 162 does not provide that.

All nine countertests held as frozen. One threshold (X8) is corrected below.

| # | Exact result |
|---|---|
| X1 | `U(X,X) = S(X,X)`: skew data are invisible to U's own cone. `sym((S+A)⁻¹)⁻¹ = S − AS⁻¹A` (checked with generic e, b). Speeds² of G: pure e gives `q²` along e and `q²(1−e²)` across; pure b gives `q²` along b and `q²/(1+q²b²)` across. Skew data only **slow** propagation. |
| X2 | At `q=1, A=0`: `S = S⁻¹ = G = U^opt = η`. Unloaded-rest results do not depend on the cone choice. |
| X3 | With q a comoving scalar, the boosted S equals `S(Λu, q)` exactly. PP 10.2's `q = 1 − v²` gives `S ≠ η` for a uniformly moving rest-equivalent medium: an absolute-motion-dependent cone. |
| X4 | η-covariant kinematics with S-clocks gives `dτ/dt = 1/γ²` (`16/25` against `4/5` at `v=3/5`). At `v=0.338c` that is a 5.9% deviation; observation agrees with `1/γ` to `2.3·10⁻⁹`. **Excluded.** The absolute-frame reading (`√q = 1/γ`) is consistent. |
| X5 | Isotropic S rods: `t_∥/t_⊥ = γ`, an anisotropy above `4.9·10⁻⁹` at Earth's orbital speed against bounds near `10⁻¹⁷`. **Excluded.** Longitudinal-only contraction gives a null result but requires an anisotropic S. The Lean MM theorem uses a light speed `c√q` in one arm, contradicting PP 2151's isotropic `cq`. |
| X6 | The printed `U^opt = U + (1−q²)uu` gives speed² `q(q+q²−1)`, not `q²`. u stops being timelike for `q ≤ 0.618`. Gordon applied to η reproduces PP 2151. **Source defect: double-counted refraction.** |
| X7 | If S is causal, SC-1's rest `c_L² ≈ 0.673` exceeds `q²` once `q < c_L`. Under PP 10.2 that happens for `v > ≈0.424c` (sampled: no violation at `v=2/5`, violation at `1/2` and `9/10`). |
| X8 | A wider S⁻¹ cone in two regions with relative speed v gives a two-leg causal loop iff `v > 2q/(1+q²)`. That is always possible for `q<1`. At `q→0` the loop returns `vL` early. *Correction to the freeze:* "loops whenever `q < v`" was too generous; for example `q=½, v=3/5` does not loop in this construction. The conclusion, that S⁻¹ cannot be the causal order, stands. |
| X9 | As `q→0`: the S speed `q→0` and proper rate `√q→0` (frozen); the S⁻¹ speed `1/q→∞`. |

### Source and proposal, kept apart

* **Source (PP/Lean):** S as the light, rod and clock metric; velocity strain `q = 1 − v_rel²`; Gordon on U; longitudinal MM contraction.
  * The isotropic covariant S and the longitudinal MM claim are mutually inconsistent (X5).
  * The Gordon formula double counts refraction (X6).
  * The Lean MM theorem is a one-way identity with a light speed inconsistent with PP 2151.
* **Ours:** the cone candidates, the countertests, and the reading that a consistent velocity strain needs an absolute frame plus anisotropic (`∥ v_rel`) strain. That reading is a proposal, with the predicted costs of LAW-COMMON K4: an absolute-motion signal unless every rod, clock and field shares S.

### Consequences for the continuum work

1. Earlier "causal" verdicts were η-causal. Under an S-causal reading with known `q(state)`, an intact domain must also satisfy `c_char ≤ q·c` in the material frame. SC1-CONE and G1 domains need this recheck once U2 fixes q.
2. Acausal results at rest (MEET) stay acausal: all cones agree there.
3. Tom's mechanism is quantitatively right **only** as Lorentz–Poincaré-style active strain in an absolute frame. If our laws stay η-covariant, adding velocity strain double counts dilation (X4).

### Receipt

```sh
tools/ilk-remote --lane amt-cones --no-merge cake -- nice -n 10 env \
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/ast_cones_check.py
```

2026-12-12, cake (Apple M4), one BLAS thread: **10/10 OK, first run**,
including source pin hashes. The experimental bounds in X4 and X5 are
cited figures (Botermann et al., PRL 113, 120405 (2014); modern
Michelson–Morley-type cavity bounds around `10⁻¹⁷`). They are not
recomputed here.

## Corrected scope · 2026-12-12 (supersedes the Results answer, and rows X3–X8, where they differ)

The freeze and first results are preserved above. The first edition
called isotropy and velocity strain "excluded" without saying which
convention each discrepancy needs. **Isotropy alone implies nothing.**
In a homogeneous region where rods, clocks and waves all use the same S,
every local round trip agrees by construction. Each discrepancy below
needs an explicit *mixture* of conventions. Each exclusion applies only
to that mixture.

**Units.** Speeds are quoted in η-units (background coordinate length
per coordinate time) in the stated frame. A speed measured with
S-rods and S-clocks is always 1 on S's null cone, since S is Lorentzian.

### X3 · Boost or drift

PP 10.2's `q = 1 − v_rel²` relative to the baseline is `q = 1/(u·b)²`
for a baseline 4-velocity b. This is invariant under a **joint** boost
of u and b, which is passive (checked exactly). It changes only if the
drift of u relative to b changes, which is an active, different physical
state. So the reading is not non-covariant. It introduces a **preferred
physical frame b**, a background field and a cost. Whether b can be
detected depends on the conventions below. The first edition's "S ≠ η
for a uniformly moving medium" described an active drift change, not a
boost.

### X4 · Ives–Stilwell, with the quantity actually measured

[Botermann et al., PRL 113, 120405 (2014)](https://arxiv.org/abs/1409.7951)
stored Li⁺ ions at `β = 0.338`, drove them with lasers parallel and
antiparallel to the beam, and verified the special-relativity relation
between γ and β to **2.3 ppb**. Their observable is the
velocity-independent combination `ν_aν_p/ν₀²`, so the conclusion does
not rely on an independent determination of β. With the lab at rest in
the baseline:

| Convention | `ν_aν_p/ν₀²` |
|---|---|
| (a) relativistic Doppler, clocks on η proper time | 1 |
| (b) absolute frame: light at c in the baseline, classical receiver Doppler `ν(1∓v)`, ion counts with an S-clock slowed by `√q = 1/γ` | 1 |
| (c) relativistic Doppler **plus** an extra S-clock factor `√q_ion` | `q = 1 − β² ≈ 0.886` |

**Only (c) is excluded** (11.4% against 2.3 ppb). The first edition's
"5.9% from 1/γ²" named the wrong quantity, and is replaced by this
table. Velocity strain as the *sole* source of dilation (b) is not
excluded by this experiment.

### X5 · Michelson–Morley, with the mixture stated

Light round trips between the arms of an apparatus drifting at v
relative to b, with arm factors `(f_∥, f_⊥)`:

| Convention | `t_∥/t_⊥` |
|---|---|
| (i) homogeneous all-S region (rods, light and clocks share the apparatus S) | 1 by construction |
| (ii) light at c in an unstrained baseline vacuum, longitudinal-only contraction `1/γ` (PP 2240) | 1 |
| (iii) light at c in an unstrained vacuum, arms isotropically contracted by `√q = 1/γ` (PP 2136 applied to the matter) | γ |

[Herrmann et al., PRD 80, 105011 (2009)](https://arxiv.org/abs/1002.1284)
rotated two orthogonal **vacuum** cavities in one fused-silica block.
Over a year they bounded the anisotropy `Δc/c ≈ 10⁻¹⁷`, which is the
orientation dependence of the resonance frequency, i.e. of the
round-trip time relative to the spacer length. Under (iii) the predicted
orientation-dependent fraction is `γ − 1 ≈ v²/2`. Whatever the fixed
frame b, Earth's orbital velocity (29.8 km/s, `v ≈ 9.94·10⁻⁵`)
guarantees `|v| ≥ 9.9·10⁻⁵` at some season, so the signal is at least
`≈ 4.9·10⁻⁹`. **Only (iii) is excluded.** This assumes light in the
evacuated cavity does not share the spacer's strain. Reading (i) or (ii)
is not tested by this experiment. The Lean MM theorem uses `c√q` in one
arm, against PP 2151's `cq` everywhere. That is an internal
inconsistency, not an experimental exclusion.

### X6 · Gordon

The algebra stands. The statement is relative to PP 2151's own speed `cq`:
`U + (1−q²)uu` gives `q(q+q²−1)`, and Gordon applied to η gives `q²`.
This is a source inconsistency, not a physical exclusion.

### X7 · A threshold that depends on the mechanical state

"Violation for `v > 0.424c`" assumes all of the following:
* the material law stays η-covariant;
* its characteristic speeds are held **unchanged** in the material frame, measured in η-units (`c_L ≈ 0.8205`);
* the drift relative to b changes q;
* causality is judged by S.

If the characteristic speeds are measured in S-units (every material process sharing S), there is no violation by construction. The rule "domains must add `c_char ≤ q`" applies only to the mixed reading: an η-covariant material, judged by an S cone.

### X8 · Assumptions of the antitelephone

The loop needs four things:
1. Two regions with different material velocities u, both supporting signals on their S⁻¹ cones (speed `1/q` in each u frame).
2. Delay-free relay between the regions at a common point.
3. The S⁻¹ cones are actual characteristic cones of some field.
4. The return is compared on one region's clock. Any clock monotone along that region's worldlines will do.

With equal q, this specific two-leg construction loops iff `v > 2q/(1+q²)`. Other constructions were not explored. The conclusion is conditional: **if** some field propagated on S⁻¹ cones in differently moving regions, causal order would fail. That is not a statement about S or η cones.

### Corrected answer to Tom

* The sources put light, rods and clocks on S.
* **In a homogeneous region with every process on S, measured c is invariant and no local round trip detects strain.** Tom's mechanism is internally consistent there.
* The S-cone is narrower than η in η-units, so an η-covariant material judged by S faces stricter tests. A material whose own speeds scale with S does not.
* Detectable discrepancies come only from mixtures:
  * an extra S-clock factor on top of η-kinematics, (c) in X4: **excluded**;
  * strained rods with unstrained light, (iii) in X5: **excluded**;
  * any field on a wider S⁻¹ cone: causal loops under the X8 assumptions.
* At unloaded rest all candidate cones coincide, so at-rest acausal results stand.
* **Open:** which convention the continuum law implies for its own rods, clocks and waves. That is part of U1/U2. Until it is fixed, earlier "η-causal" verdicts remain η-causal, nothing more.

**Receipt.** cake, lane `amt-cones`, nice 10, one BLAS thread: **13/13 OK**.
New tests cover the joint-boost invariance of `q = 1/(u·b)²`, the three
Ives–Stilwell conventions (including `ν_aν_p/ν₀² = q` for (c)), the
Michelson–Morley conventions (including the all-S null), and the
orbital-speed bound. The X4 and X5 tests from the first edition are
relabelled as conventions (c) and (iii). Citations were checked against
the arXiv abstracts (1409.7951, 1002.1284). Experimental numbers are
quoted, not reanalysed.
