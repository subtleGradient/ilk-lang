# What a causal replacement for the MEET material law must satisfy

**Diagnostic constraints, no physical promotion.** [MEET-CAUSAL](MEET-CAUSAL.md) rejected the historical law because its rest longitudinal speed is √(1 + 4α/3) c. This note asks which source values for pressure, compression modulus, shear, inertia and prestress can coexist with real, positive characteristics no faster than c. It covers only the mechanical finite-strain tangent; transverse field currents and the [channel closure](AMT-CHANNELS.md) are out of scope. Nothing was tuned, no speed cap is added, and nothing was simulated. Claims are tagged:
- **R:** rest state;
- **L:** a neighborhood of a state;
- **G:** every reachable state, in the lab frame.

**Result.**
- **Newtonian inertia ρ_τ.** Exactly one source combination is admissible at rest, and it is exactly luminal. That forces unsourced third-order constraints locally, and it fails globally as soon as matter moves.
- **Pressure-inclusive (relativistic) inertia, with reference energy density ρ_τc².** All the source moduli and loads are kept, and the rest state is strictly subluminal. The cost is that the source wave-speed identities no longer hold. This is the smallest source-grounded candidate found, **PROPOSED SC-1**. The calculations below use **SC-1a**: the [thermodynamic audit](SC1-ENERGY.md) distinguishes reference energy from dilute rest mass. Unit dilute mass instead gives SC-1b.

Instrument: [shatter/causal_material.py](shatter/causal_material.py), with controls in [shatter/causal_material_check.py](shatter/causal_material_check.py). Receipt: [shatter/causal_material.json](shatter/causal_material.json), from tosh (x86_64, NumPy 2.5.5, one BLAS thread), with both scripts run under `python -O`.

## Sources pinned

The upstream commit is `02617fb`, the same pin as [AMT-CHANNELS](AMT-CHANNELS.md). The instrument verifies the blob ids of the preprint (PP), Cavitation Mechanics (CM) and Nuclear Geometry (NG), plus 13 quoted lines. Units: c = ρ_τ = 1, P_c = ½.

| Quantity | Source value | Where |
|---|---|---|
| Inertia | ρ_τ ("baseline mass density"), Newtonian convective form | [CM 142](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L142), [CM 1030](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1030) |
| | ρ_dyn = P_dyn/c² = ½ρ_τ v²/c², "the mass equivalent of pressure" | [PP 435](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L435) |
| Rest pressure | P_c = ½ρ_τc², baseline "static tension −P_c" | [CM 154](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L154), [NG 1585](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L1585) |
| Compression | K = 2P_c, with c = √(K/ρ_τ) claimed as the longitudinal speed | [CM 152–154](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L152) |
| | c² = (K + 4μ/3)/ρ_τ | [NG 403](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L403) |
| Shear | μ = ρ_τv_s² = 2αP_c, v_s = √α c | [CM 155](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L155) |
| | μ = αP_c (P_c = μ_s/α) | [NG 632](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L632) |
| Wave operator | ρ_τü = (K + μ/3)∇∇·u + μ∇²u | [CM 149](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L149) |
| Loaded moduli | K_local = 2P_static, μ_local = 2αP_static, c_local = α_s c with ρ_τ held fixed | [CM 1145–1151](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1145) |
| Memory | Maxwell: σ + t_r σ̇ = 2μ t_r ε̇ | [CM 828](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L828) |
| Higher order | C₁ in 2C₁(I₂ − 4)Û, with no value given | [PP 244](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L244) |

**The sources disagree with each other in two places:**
- **Longitudinal speed:** CM 154 writes c = √(K/ρ_τ), but CM's own wave operator (CM 149) gives ρc_L² = K + 4μ/3. This omission is the historical 4α/3. CM's Poisson ratio (CM 164) encodes K = ρ_τc², while NG's (NG 403, 632) encodes K = ρ_τc² − 4μ/3.
- **Shear modulus:** NG 632 has μ = αP_c, half of CM's value. That gives v_s = √(α/2) c, contradicting the √α c in NG 403 and CM 155. [CAVITY-LEDGER D11](CAVITY-LEDGER.md) already records this factor of 2.

## Newtonian inertia ρ_τ

Every law below is an isotropic stored energy W(F) per reference volume. Its first Piola stress is written out and matches complex-step derivatives of W to ≤10⁻¹³. Its tangent is the complex step of that stress, so initial stress is included. Speeds are c² = eig Q(N)/|F⁻ᵀN|², as in MEET-CAUSAL.

**R1 — rest spectrum, and when prestress cancels.**
- **Volume-work prestress cancels.** If the prestress comes from volume work, −P_c(J − 1), the rest spectrum is exactly (μ, μ, K + 4μ/3). P_c and its sign (the "tension −P_c" of NG 1585) never reach the rest tangent. This is the reading where Hooke's law describes Cauchy-stress increments.
- **Strain-energy prestress does not cancel.** A family with the same rest stress −P_c I is W_p = −P_c[(1 − β)(J − 1) + β(tr C − 3)/2]. Every speed squared then shifts by −βP_c.
- **Consequence.** At β = 1 (Hooke's law read on second Piola increments) the transverse c² is α − ½ < 0, so the state is not hyperbolic. **Necessary condition: β < μ/P_c = 2α (≈ 1.5 %).** At β = 2α the shear speed is exactly zero. Since prestress outweighs shear by 1/(2α) ≈ 68.5, the prestress must enter as pressure–volume work almost exactly.

| Combination at rest | c_T² | c_L² | Admissible | v_s = √α c |
|---|---:|---:|:-:|:-:|
| CM K, CM μ (= MEET) | α | 1 + 4α/3 | no | yes |
| NG relation (K = 1 − 4μ/3), CM μ | α | **1** | yes, luminal | yes |
| NG relation, NG 632 μ | α/2 | 1 | yes, luminal | **no** |
| CM K, NG 632 μ | α/2 | 1 + 2α/3 | no | no |
| NG relation, CM μ, β = 1 | α − ½ | ½ | no (elliptic) | no |

**R2 — inertia equal to PP's ρ_dyn.** The inertia vanishes at rest, so any positive stiffness gives an infinite characteristic. No rest claim can be made.

**L1 — a luminal rest forces conditions on unsourced constants.** With c_L(rest) = c exactly, staying causal in any neighborhood requires every first-order change of c_L² to vanish, along every strain direction and for every memory state. The sources give no third-order constants (C₁ has no value), so these conditions cannot be source-grounded. They would have to be added. Measured at strain 10⁻⁴:

| Law at the NG rest point | Volumetric | Uniaxial isochoric | Pure shear | Simple shear |
|---|---:|---:|---:|---:|
| log volume + MEET-form shear μ‖dev E‖² | 1.003 (expansion side) | 0.054 | 0.054 | 0.027 |
| log volume + neo-Hookean shear | 0.990 | 0.0049 | 0.0049 | 0.0024 |

Each entry is the first-order slope of max c² − 1. Each deviatoric case is superluminal for **both** signs of the strain. The volumetric case is c² ≈ J for constant tangent bulk modulus, so causality there needs d[J(K_c + 4μ_c/3)]/dJ = 0 at J = 1.

**L2 — memory must not move the relaxed tangent.** Compare a Maxwell state fully relaxed at pure shear 10⁻³:
- **Additive memory** (MEET's ‖dev E − m‖²): the relaxed state has c_L² − 1 = 3.9×10⁻⁵, about 5α per unit strain. Holding memory m at F = I shifts c_L² by exactly 2μ max(−N·mN) for either sign of m. Long-time flow therefore accumulates superluminal tangents.
- **Natural-state memory** (W evaluated at F_e = F F_m⁻¹, with F_m isochoric): the relaxed state keeps the rest spectrum to 1.1×10⁻¹⁵.

**Necessary condition: a relaxed state must carry the rest characteristics.** That excludes additive memory whenever the rest is luminal.

**L3 — directional stability up to the CM shear capacity.** The test set was 400 isochoric elastic states with deviatoric Cauchy stress up to Π_shear = αP_c (strain up to 0.43). Natural-state laws keep every speed squared positive: min c² = 0.34α for the MEET form and 0.57α for neo-Hookean. They also exceed c by up to 1.9×10⁻² (MEET form) and 2.0×10⁻³ (neo-Hookean) in c². So directional stability holds over this set, but causality fails over it (L1). The additive form lost ellipticity late in the historical replay (MEET-CAUSAL, t = .070).

**L4 — moduli tied to static pressure (CM 1145) are superluminal on compression.** On pure dilation, K_c = 2p integrates to p = P_c J⁻².
- **Current density:** c_L² goes from 1.26 at J = 0.8 to 0.81 at J = 1.25. It is still above 1 at J = 0.99 (1.020).
- **CM's fixed-ρ_τ reading:** c_L² = α_s²(1 + 4α/3), which reaches 1.58 at J = 0.8.
- **NG ratio:** with K = 2p(1 − 4α/3), the same holds (1.24 at J = 0.8).

**Also:** p ∝ J⁻² never reaches zero at finite J, so under this scaling **no dilation cavitates**. In the sources, cavitation comes from velocity loads.

**L5 — finite expansion to cavitation.** If c_L² ≤ 1, the pressure can fall by at most ρ_τc²(1 − 1/J). Reaching p = 0 from P_c therefore needs **J ≥ 2**, strictly more with shear. MEET's law cavitates at J = e^{1/2} = 1.649. The NG-rest log law cavitates at 1.657 and is superluminal over that whole range (c² from 1.08 to 1.66).

**G1 — Galilean no-go.** In a Newtonian law, a front moves at v·n ± c_rel in the lab. An unstrained parcel translating at v ≠ 0 has c_rel = c_L(rest). So if c_L(rest) = c, the lab speed is c + |v| > c in every moving state. For example, the kicked MEET state has F = I and |v| up to 0.987c, which gives 1.987c even under the NG relation. Being causal for parcels moving at u would need c_L ≤ c − u, which drops the source identity "c is the P-wave speed".

Velocity loads fail the same way. CM 1151's c_local = α_s c under a pure Mach load, α_s = √(1 − v²/c²), carried by the flow, peaks at **√2 c** at v = c/√2 under Galilean composition.

**Newtonian verdict.** The best possible is a rest-only (R) claim, using the NG relation with CM μ and volume-work prestress. Local (L) claims need constants the sources do not give. Global (G) claims are impossible.

## Changing inertia: pressure counts as inertia

This section uses the standard relativistic forms for isotropic states, which are ours and were not derived from a tangent here:
- **Wave speeds:** c_L² = (K + 4μ/3)/w and c_T² = μ/w, with w = e + p and K = n dp/dn.
- **Energy:** de/dn = w/n.
- **Lab frame:** speeds compose relativistically, so the lab speed is ≤ c exactly when c_rel ≤ c. This alone removes G1, including the √2 c drift case (the relativistic maximum is 1).

Grounding: PP 435 treats dynamic pressure as mass; applying this to the static P_c is **ours**. Anisotropic states need the full relativistic elastic tangent, which is not computed here.

**Enthalpy reading, w₀ = ρ_τc² (so e₀ = P_c).**
- **R:** the NG relation and CM μ give c_L = c and c_T = √α c verbatim.
- **G (fluid only):** CM 1145's K = 2p becomes the stiff fluid p = e ∝ n², which is luminal in every volumetric state. This was checked against an RK4 integration of de/dn to 10⁻¹⁰.
- **G (with shear):** adding CM's μ = 2αp gives c_L² = 1 + 4α/3 in **every** state.
- **L (NG ratio):** tying the moduli to p with the NG ratio is luminal at rest and superluminal on expansion (1.0098 at n/n₀ = 0.5).
- **No-go:** along any causal barotropic expansion from e₀ = p₀ = P_c, dp/de ≤ 1 gives p ≥ e. Reaching p = 0 therefore forces w ≤ 0, so **no positive-inertia state cavitates by dilation**. In 200 random causal paths, none reached p = 0 with positive inertia.

**Reference-energy reading, e₀ = ρ_τc² (so w₀ = 3P_c).** This is **PROPOSED SC-1a**. It keeps P_c, K = 2P_c, μ = 2αP_c, volume-work prestress and CM 1145's K = 2p, μ = 2αp all verbatim. For p = P_c s² (s = n/n₀) and e = s(1 + P_c(s − 1)) (checked by RK4):

c_L² = (1 + 4α/3)·2s/(1 + 2s),  c_T² = 2αs/(1 + 2s).

- **R:** c_L = 0.8205c and c_T = 0.0697c, strictly causal and strictly hyperbolic.
- **L (isotropic):** the 18 % longitudinal margin needs no extra constants near rest.
- **G (isotropic states only):** causal for n/n₀ < 3/(8α) = 51.39, i.e. J > 0.0195. Beyond that compression it is superluminal: 1.0092 at n/n₀ = 1000.
- **Expansion:** p → 0 only as n → 0, with positive inertia throughout. In 200 random causal paths from this rest state, all reached p = 0 with inertia ≥ 0.21.

**Costs:**
- **The source wave-speed identities fail.** c = √(K/ρ_τ) (CM 154), v_s = √α c (CM 155) and c² = (K + 4μ/3)/ρ_τ (NG 403) are all false. Here "c" is the light cone, not the P-wave speed, and v_s/c = √(2α/3).
- **v_s cannot be restored for free.** Restoring v_s = √α c would need μ = 3αP_c, which neither source gives.
- **Cavitation needs a separate rule.** Cavitation still requires velocity loads, and that is a channel question.

**Not established for SC-1:** anisotropic finite strain, frozen memory, and the moving-face traces, all under relativistic anisotropic inertia. Memory must still be natural-state type (L2), and the prestress must still satisfy β < 2α (R1); both conditions are independent of the inertia. SC-1 is a design target for a frozen test, not a law to integrate.

## Necessary constraints, collected

1. Inertia must be positive at rest, so PP's ρ_dyn alone is excluded (R2).
2. Prestress enters as pressure–volume work, with strain-energy share β < 2α (R1).
3. With Newtonian inertia, the rest point satisfies K + 4μ/3 ≤ ρ_τc². Equality (NG) then forces the L1 first-order conditions on unsourced constants, and global lab causality fails anyway (G1).
4. Maxwell memory must be natural-state: relaxed states keep the rest tangent (L2).
5. Moduli strictly proportional to P_static (CM 1145) are superluminal on compression unless the inertia includes pressure and the rest is strictly subluminal (L4, SC-1). They also make dilational cavitation impossible.
6. A causal Newtonian law cavitating by dilation needs J ≥ 2 (L5). The enthalpy reading with pressure inertia cannot cavitate by dilation at all.
7. If matter can move, only pressure-inclusive (relativistic) inertia keeps lab causality (G1). Under the source normalizations, that means SC-1's speeds, not the source wave-speed identities.

## Controls and replay

[The controls](shatter/causal_material_check.py) check:
- the Hooke spectrum (μ, μ, K + 4μ/3) for arbitrary K, μ, β and both shear forms;
- that the CM 154 omission is exactly 4α/3;
- that a fluid (μ = 0) gives c² = KJ in every current direction over 24 random anisotropic states (J from 0.41 to 3.24);
- that a dropped μ′(J) stress term fails the energy check (2.2×10⁻⁴);
- that the β = 1 reading gives transverse c² = −0.493;
- the source pins.

```sh
tools/ilk-remote --lane amt-material --no-merge --fetch proto/amtflow/shatter/causal_material.json tosh -- \
  nice -n 15 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  bash -c 'cd proto/amtflow/shatter && ilk-python -O causal_material_check.py && ilk-python -O causal_material.py'
```

The whole run takes under 2 s.
