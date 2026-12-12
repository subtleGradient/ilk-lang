# SC-1 relativistic tangent: causal and hyperbolic within source capacity

**Result (diagnostic, no physical promotion).** I derived the relativistic acoustic tangent of the labelled finite-strain extension of PROPOSED SC-1 from the material field equations, and separately from the linearized ∂_μT^μ_ν, with prestress and frozen natural-state memory included. Within the [preregistered](SC1-TANGENT-PREREG.md) source-capacity set, the primary extension has **no hyperbolicity or causality failure** for either labelled variant. The first obstruction lies **outside** capacity, under compression beyond the CM pressure ceiling, and it is a causality failure, not a loss of hyperbolicity. Everything is sampled evidence for one labelled extension, under hypothesis H-M. It does **not** show uniqueness, thermodynamic admissibility (another agent's lane), velocity-load or field channels, moving faces or global existence.

- Instrument: [shatter/sc1_tangent.py](shatter/sc1_tangent.py), with planted-error controls in [shatter/sc1_tangent_check.py](shatter/sc1_tangent_check.py).
- Receipt: [shatter/sc1_tangent.json](shatter/sc1_tangent.json). Preregistration commit `9fa2fba`, made before any tangent was computed.
- Run: tosh, x86_64, NumPy 2.5.5, one BLAS thread, `python -O`, 5.5 min.

## Rest energy versus rest mass

The [CAUSAL-MATERIAL](CAUSAL-MATERIAL.md) phrase "rest-mass reading, e₀ = ρ_τc²" names total energy, not rest mass. In SC-1 as stated, e(s) = s(½ + ½s) has e₀ = 1, but the dilute limit is **e/s → ½** (measured 0.5000000005 at s = 10⁻⁹). So the conserved rest-mass density at n₀ is ½ρ_τ, and the other ½ is internal energy. Both readings were carried, labelled, from the preregistration onward:

| | e_vol(s) | e₀ | Conserved rest mass | w₀ | Rest c_L | Rest c_T | Isotropic luminal compression |
|---|---|---:|---:|---:|---:|---:|---:|
| **SC-1a** | s(½ + ½s) | 1 | ½ | 3/2 | 0.820459 | 0.069749 | s = 3/(8α) = 51.39 |
| **SC-1b** | s(1 + ½s) | 3/2 | 1 | 2 | 0.710538 | 0.060404 | s = 3/(4α) = 102.8 |

Both have p = P_c s², K = 2p (CM 1145) and μ = 2αp.

## Derivation

L = −e(h; γ), with h^{AB} = η^{μν}∂_μψ^A∂_νψ^B and frozen γ (det 1). The material equations are ∂_μ(∂L/∂ψ^A_μ) = 0. The stress-energy tensor is T_μν = 2 e_AB ψ^A_μψ^B_ν − e η_μν.

**Rest frame.** M^{00}_AC = ∂²L/∂ψ^A_0∂ψ^C_0 = 2 ∂e/∂h^{AC}. Pushed forward to spatial indices, that is ψ^T M⁰⁰ ψ = **e δ_ij + T_ij**: the inertia is the full rest-frame enthalpy matrix, anisotropic under shear stress. Then ω² = eig[(M⁰⁰)⁻¹ Q(k)], with Q = −M^{ij}k_ik_j.

**Isotropic states.** The fluid part reduces exactly to (w − s e′)|k|² δ + s² e″ kk. Since w = s e′ (p = s e′ − e), the transverse fluid stiffness, and with it the prestress, cancels identically. What remains is c_L² = (K + 4μ/3)/w and c_T² = μ/w.

**Memory (H-M).** If the Maxwell rate u·∂γ = f(h, γ) is algebraic, the first-order principal symbol in (∂ψ, γ) is block-triangular. It gives the frozen-γ elastic characteristics plus u·ξ = 0. If the relaxation depends on gradients, this does not apply.

## Controls (all passed, run first)

| # | Check | Worst |
|---|---|---:|
| 1 | Isotropic speeds vs (K + 4μ/3)/w, μ/w, at s from 0.05 to 8, both variants. The formula CAUSAL-MATERIAL assumed is now derived | 6.0×10⁻¹² |
| 1 | Preregistered values: 1a c_L = 0.820459, c_T = 0.069749; 1b c_L² = (1 + 4α/3)/2, c_T² = α/2 | exact to 10⁻¹² |
| 2 | Stiff fluid p = e: luminal and no transverse stiffness, including at an anisotropic background | 7.3×10⁻¹² |
| 3 | Pushed-forward inertia equals e δ + T at a sheared state with memory | 2.2×10⁻¹⁶ |
| 4 | R-T symbol = −ψ̄ᵀ (R-EL symbol), 16 random covectors (Noether) | 1.1×10⁻¹¹ relative |
| 5 | Boosts at β = 0.3, 0.6, 0.9, 0.99 along x and (1, 2, 2)/3: lab roots real; mapped to rest-frame characteristics; lab max ≤ 1 exactly when rest max ≤ 1; velocity composition along the boost | map 2.1×10⁻⁹; composition 8.7×10⁻⁹ |
| 6 | Frozen natural-state memory: same elastic state, same ω² direction by direction (q = 0.3, 1) | 1.0×10⁻¹¹ |
| 7 | Planted errors caught: inertia e instead of e + T (rest c_L² = 1.0097, against 0.6732 true; 0.177 at a sheared state); μ doubled (6.5×10⁻³) | caught |

The boost rows include a superluminal state, 1a at s = 64 (rest c_L² = 1.0019). Its lab maximum is 1.209, so causality agrees between frames in both directions.

## Capacity scan

S_cap covers:
- s ∈ {0.05, …, 1}, since p ≤ P_c means no compression above the reference state;
- 48 Lode angles;
- eight strains per ray, up to the CM shear capacity αP_c on the largest principal deviatoric stress, or up to |log X̂| = 2.

That is 3,072 states per law, with 1,203 directions each and pattern-search refinement at every ray's end and at the worst state. The strain cap binds on 198–213 of 384 rays: at small s the shear modulus αs² is too small to reach αP_c.

| Law | Failures in S_cap (S_loc) | Max ω² | Min ω² |
|---|---:|---:|---:|
| 1a Φ_N **primary** | 0 (0) | 0.6781 | 1.30×10⁻⁴ |
| 1a Φ_I | 0 (0) | 0.6813 | 1.30×10⁻⁴ |
| 1a Φ_M | 0 (0) | 0.6798 | 1.61×10⁻⁴ |
| 1b Φ_N **primary** | 0 (0) | 0.5090 | 6.79×10⁻⁵ |
| 1b Φ_I | 0 (0) | 0.5115 | 6.79×10⁻⁵ |
| 1b Φ_M | 0 (0) | 0.5103 | 8.45×10⁻⁵ |

Both primaries **pass the preregistered gate**. The two alternatives agree; they are sensitivity checks, not a uniqueness result. In the outer set at s ≤ 1, out to |log X̂| = 3, no law failed either criterion.

## First obstruction (preregistered order)

| Law | First | Where | Criterion | ω² |
|---|---|---|:-:|---:|
| 1a Φ_N | isotropic grid | s = 64 (between 32 and 64; analytic 3/(8α) = 51.39) | C | 1.0019 |
| 1a, shear | outer | s = 8, \|log X̂\| = 3 (Φ_N); 1.75 (Φ_I); 2.25 (Φ_M) | C | 1.0036 |
| 1b Φ_N | outer | s = 64, θ = 0, \|log X̂\| = 0.75 | C | 1.00023 |
| 1b Φ_I | outer | s = 8, θ = 0, \|log X̂\| = 2.75 | C | 1.021 |
| 1b Φ_M | outer | s = 64, θ = 0, \|log X̂\| = 0.5 | C | 1.00079 |

- Every obstruction needs compression above the P_c ceiling (s ≥ 8 here), with or without large shear.
- No H failure was found anywhere scanned; transverse speeds stayed positive. Outer rays stop at their first failure, so H beyond a C failure was not probed.
- A single failing direction is a rigorous counterexample. The passes are sampled.

## Deviations and caveats

- **Refinement.** The preregistration said "local refinement of the worst direction" without saying per state. I refined at each ray's end and at the overall worst state, not at every scanned state.
- **A bug fixed before the reported run.** In the first run, the refined worst-state evaluation passed its arguments in the wrong order, so it reported a meaningless `max_omega2` of 1.54 for 1b. The failure counts did not use that call. I fixed it and reran everything. Only the second receipt is committed.
- **Sampled passes.** Positivity and ω² ≤ 1 are sampled (1,203 directions per state, 48 Lode angles, 8 strain levels, 8 densities). They are not a proof over the continuous set.
- **Hypotheses.** Results depend on H-M, on the labelled family E, and on CM 1145's coupling μ = 2αp. Other energies, gradient-dependent relaxation, thermal variables and loads are untested.
- **Not done:** no time integration, no tuning, no speed cap.

## Replay

```sh
tools/ilk-remote --lane amt-sc1-tangent --no-merge --fetch proto/amtflow/shatter/sc1_tangent.json tosh -- \
  nice -n 15 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  bash -c 'cd proto/amtflow/shatter && ilk-python -O sc1_tangent_check.py && ilk-python -O sc1_tangent.py'
```
