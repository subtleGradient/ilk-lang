# SC-1's domain at rest: no two-sided neighbourhood under the pressure ceiling

**Result (diagnostic, no physical promotion).** The [SC1-TANGENT](SC1-TANGENT.md) capacity set S_cap puts the rest state exactly on its boundary, s = 1. Starting from rest, no nontrivial disturbance stays in S_cap:
- **Compressive content** leaves at **first order**. This is rigorous in linear theory.
- **Plane shear** leaves at **second order**. This is rigorous at second order, for every labelled SC-1 law.
- **Generic 3D shear packets and collisions** leave at second order. This rests on a scoped radiation argument plus a computed nonzero coupling.

The pinned sources do not cap density. They cap the **kinematic ledger** α_s ≤ 1, which holds automatically because loads are squares. S_cap's s ≤ 1 comes from **our** identification P_static ≡ p(s). Together with the source's positive rest bulk modulus and causality, that identification excludes any two-sided rest neighbourhood. Each way out costs a source element or our identification. None is chosen here.

- Instrument: [shatter/sc1_domain.py](shatter/sc1_domain.py), with controls in [shatter/sc1_domain_check.py](shatter/sc1_domain_check.py).
- Receipt: [shatter/sc1_domain.json](shatter/sc1_domain.json).
- Run: tosh, `python -O`, one thread, under a second.
- Method: closed forms, Taylor coefficients of the SC-1 Lagrangian, and one algebraic jump condition. No time integration.
- Units: c = ρ_τ = n₀ = 1, P_c = ½. SC-1a has e₀ = 1 and conserved rest mass ½; SC-1b has rest mass 1 ([SC1-TANGENT](SC1-TANGENT.md)).

## 1. What the source caps, and what we capped

| | Source (pinned `02617fb`) | S_cap in SC1-TANGENT |
|---|---|---|
| Quantity capped | α_s ∈ (0, 1], the "admissible elastic domain" ([PP 2307](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2307)) | proper density s ≤ 1 |
| Definition | P_static = P_c − P_dyn − P_shear/α, i.e. α_s² = 1 − (v₀² + \|dh\|²)/c² − (v_⊥² + …)/(αc²) ([PP 131](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L131), [PP 155](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L155), [CM 193](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L193)) | **OURS:** P_static ≡ p(s) = P_c s², so α_s² = s² |
| How compression enters | as a kinematic load \|dh\|², "compression and translation" ([PP 107](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L107)). It *lowers* α_s, at second order | raises p at first order |
| Elastic compression | Hooke's σ = K tr ε + 2μ ε′ allows either sign ([CM 144](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L144)), with K = 2P_c ([CM 152](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L152)) and K_local = 2P_static ([CM 1145](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1145)) | SC-1: K = 2p |
| Shear | Π_shear = αP_c normalizes a **velocity** load ½ρv_⊥² | **OURS:** a cap of αP_c on the principal deviatoric stress |
| Rest | α_s = 1, the baseline under static tension −P_c ([NG 1585](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L1585)) | s = 1, p = P_c, on the boundary |

**The source cap restricts no motion at all.** Every velocity field satisfies α_s ≤ 1, with equality only at rest. Inside the source's own ledger, the rest state is a maximum of α_s, not a boundary of the set of reachable states.

The two quantities also disagree under steady flow. A steady barotropic SC-1 flow fed from a rest reservoir conserves (w/n)γ. Its depletion is 1 − p/P_c = (w₀/ρ_τ)v² + O(v⁴), which is **1.5×** the source ledger's v² for SC-1a and **2×** for SC-1b (1.49999981 and 1.99999950 at v = 10⁻³).

## 2. What a rest-start disturbance reaches

### 2.1 Pressure, conserved density, proper volume

- **Pressure.** p = P_c s² and dp/ds = 2P_c s = 1 at rest, so any δs > 0 puts p above P_c.
- **Densities.** The conserved current n^μ = n u^μ gives lab density sγ, while the proper density is s = n/n₀.
- **Fixed-volume constraint.** In a fixed volume (rigid or periodic) holding the rest state's particles, **∫(sγ − 1) dV = 0 exactly**. So ∫(1 − s) = ∫ s(γ − 1): proper rarefaction must be paid for by the Lorentz factor, which is O(v²).
- **Kicks.** A velocity kick that keeps lab density fixed starts at s = 1/γ, which leaves slack ½v².
- **Plane symmetry.** sγ = 1 − U_x exactly, where the body label is X = x − U.

### 2.2 Compressive content leaves at first order (rigorous, linear)

At rest the SC-1 linearization decouples. The proper density obeys δs_t = −∇·v and δs_tt = c_L² Δδs (c_L² = 0.6732 for 1a, 0.5049 for 1b, both checked against the tangent). In each simple wave, δs = ±(v·k̂)/c_L.

- **(a) Fixed volume.** ∫δs⁽¹⁾ dV is conserved and starts at 0, because the constraint holds at first order. So s ≤ 1 at first order forces δs⁽¹⁾ ≡ 0 for all t: the initial δs vanishes and ∇·v⁽¹⁾ ≡ 0. If only ∇·v₀ ≠ 0, then δs ≈ −t ∇·v₀ has zero mean and turns positive immediately.
- **(b) Whole space, compact data (f, g).** The far field is r δs → k(r̂, r − c_L t), where k is a τ-derivative of the Radon transforms of f and of r̂·v₀. Each is compactly supported, so ∫k dτ = 0. Unless k ≡ 0, the far field takes both signs. k ≡ 0 forces zero data (the radiation field is unitary). **Net rarefaction does not escape this.**
- **Exact example.** δs₀ = −e^{−r²}, δs_t = 0:
  - at the centre, δs(0, t) = −(1 − 2c_L²t²) e^{−c_L²t²}, which reaches **+0.446** of the initial depth at c_L t = √1.5;
  - the far field r δs → −½τe^{−τ²}, between ±0.214, with zero τ-integral.

So every small potential (irrotational) disturbance, rarefaction pulse, velocity kick with ∇·v ≠ 0, or longitudinal collision leaves S_cap at first order in its amplitude.

### 2.3 Plane shear leaves at second order (rigorous to second order, all six laws)

Shear has δs⁽¹⁾ = 0, so the question is decided at second order. Take V(x − c_T t) with V′ small.
- **Bound displacement.** The steady-profile flux balance gives a bound longitudinal response U′ = B_U V′².
- **Bound density.** It follows that δs = βV′², with β = −B_U − ½c_T². The ½c_T² term is time dilation: s = √(1 − v²) at fixed lab density.
- **Two routes.** I computed B_U from the cubic Taylor coefficients of L(U_t, U_x, V_t, V_x), and separately from the exact flux jump at finite amplitude (Richardson in ε). They agree to ≤ 7.5×10⁻¹⁰.

| Law | B_U / c_T² | β / c_T² |
|---|---:|---:|
| 1a Φ_N | +0.743 | −1.243 |
| 1a Φ_I | +1.242 | −1.742 |
| 1a Φ_M | +0.993 | −1.493 |
| 1b Φ_N | +1.159 | −1.659 |
| 1b Φ_I | +1.824 | −2.324 |
| 1b Φ_M | +1.492 | −1.992 |

**Rest start.** Release (V₀ = g, V_t = 0) or kick (V₀ = 0, V_t = −v₀), with U = 0, works as follows:
- **Conservation.** Since sγ − 1 = −U_x and U = 0 outside the light cone, ∫(sγ − 1) dx = 0 for all t.
- **Late times.** The shear pulses move at ±c_T and carry ∫(sγ − 1) = −B_U ∫V′²; the free longitudinal pulses move at ±c_L.
- **Consequence.** The free pulses must carry net δs = **+B_U Σ∫V′² > 0**. So s > 1 somewhere at second order, for every profile and both kinds of start.

Inside the shear pulses themselves the medium rarefies (β < 0). The compression is pushed out into longitudinal precursors.

**The same holds for prepared shear states in a fixed box.** Over the shear pulses, the proper deficit exceeds the kinetic slack by B_U∫V′² > 0. The rest of the box then has to carry ∫(1 − s) ≈ −B_U∫V′² < 0.

### 2.4 Generic 3D shear packets and collisions (scoped argument)

- **Collision source.** At second order, the longitudinal field is driven by ∂_μ J^μ, with J quadratic in the shear fields.
- **Separation.** For compact packets, c_T < c_L separates the free radiation at the c_L shell from the bound fields riding at c_T.
- **Zero integral.** The radiation field of a divergence-form source is a τ-derivative of a decaying function, so its τ-integral is zero. Unless it vanishes, it takes both signs.
- **The radiation does not vanish here.**
  - **Collisions:** the longitudinal projection of the cross flux, K_μ Ĵ^μ_A, is nonzero for all 200 random non-collinear transverse pairs in each variant. Normalized: min 6.7×10⁻⁴, median 0.27, max 1.41.
  - **Single packets:** the rest-start mismatch includes B_U ≠ 0.
- **Scope.** This argument assumes smooth compact packets, a valid second-order expansion and linear radiation theory. It does not exclude special non-radiating initial data.

### 2.5 Shear stress and velocity reach

- **Isochoric strain** keeps s = 1 exactly, so it sits on the boundary and is allowed. The deviatoric cap αP_c is ours.
- **Velocity loads.** Read on the source's ledger, a plane shear wave with velocity c_T γ_s reaches q = 0 at γ_s = √α/c_T. That is **1.22** for SC-1a and **1.41** for SC-1b, so the ledger limits shear velocity, not density.

## 3. Is there a two-sided rest neighbourhood?

**Obstruction (scoped, rigorous at linear order).** The following five statements are inconsistent:

| | Statement | Grounding |
|---|---|---|
| S1 | α_s ≤ 1 on the admissible domain, with α_s = 1 at rest | PP 2307, PP 131 |
| S2 | α_s² = p/P_c, with p the mechanical pressure | **ours** (SC-1) |
| S3 | rest bulk modulus K = 2P_c > 0 | CM 152, CM 1145, NG 403 |
| S4 | finite causal c_L at the rest state, under compression too | SC1-TANGENT |
| S5 | rest-start disturbances may carry compressive content | generic data |

**Proof.** S2 and S3 give dα_s²/ds = 2 ≠ 0 at rest. S4 and S5, through §2.2, give states with s > 1 and hence α_s > 1, contradicting S1. ∎

Restricting to transverse-only disturbances (dropping S5) is not enough either: §2.3 shows a rest start leaves at second order.

**What is needed at the first exit, and what each choice costs:**

| Exit | Law or domain at s > 1 | Cost |
|---|---|---|
| **E1** drop S1 for mechanics | Keep SC-1. P_c is the rest pressure, not a ceiling. The domain becomes SC1-TANGENT's causal set (isotropic to s = 51.39 for 1a, 102.8 for 1b). | α_s becomes a separate channel quantity, not p/P_c. PP 2307 can no longer be read as p ≤ P_c. Steady-flow depletion is 1.5× or 2× the ledger's. |
| **E4** drop S2 | Use an energy-type ledger α_s² = 1 − (disturbance energy)/P_c: stationary at rest, and ≤ 1 automatically, as PP 131's form implies. | SC-1's volume law came from K = 2P_static with P_static ≡ p, so it must be re-derived (K = 2P_c at first order gives p = P_c(1 + 2 ln s)). The frame for kinetic loads, and so covariance, is undecided. |
| drop S3 | K = 0 at rest, so p is stationary | contradicts CM 152 and NG 403. K < 0 on one side keeps hyperbolicity only within ~μ/P_c. |
| drop S4 | hard ceiling: incompressible above n₀ | infinite c_L, i.e. acausal. CM 266's incompressible lock is placed at cavitation, not at rest. |

The sources give **no two-sided neighbourhood of rest for SC-1 as posed**. Going on requires a decision between E1 and E4, which is outside the sources. Both are open; this note recommends neither.

**Proposed test (not run).** Before any new campaign, preregister a candidate map α_s(state) and require all of:
1. α_s ≤ 1 identically, with equality only at rest;
2. moduli derived from it under CM 1145 pass the SC1-TANGENT causality and hyperbolicity gate on a two-sided neighbourhood;
3. the steady-flow depletion coefficient equals the source's 1 (§1), or the mismatch is declared;
4. a rest start, by §2.2 and §2.3, stays in the stated domain.

## Controls and replay

- **Taylor machinery:** recovers a known cubic to 1.8×10⁻¹⁵.
- **Reflection parity** of the plane Lagrangian holds exactly.
- **Consistency with the tangent:** plane c_T² and c_L² match the SC-1 tangent to 10⁻⁸.
- **Density expansion:** s_b = −1 and σ = −½c_T² hold to 10⁻⁷.
- **Exact example:** the focusing centre matches its closed form.
- **Bernoulli limits** are 1.5 and 2.
- **Source pins:** three source blobs and 10 quoted lines are checked.

```sh
tools/ilk-remote --lane amt-sc1-domain --no-merge --fetch proto/amtflow/shatter/sc1_domain.json tosh -- \
  nice -n 15 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  bash -c 'cd proto/amtflow/shatter && ilk-python -O sc1_domain_check.py && ilk-python -O sc1_domain.py'
```
