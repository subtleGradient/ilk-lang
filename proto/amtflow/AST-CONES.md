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
