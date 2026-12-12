# The historical MEET law is not causal at c = 1

**Verdict: rejected.** The material law integrated by [MEET](MEET-RESULTS.md) at `1aab784` has superluminal characteristics. At the rest state F = I, m = 0, where every MEET history begins, the longitudinal speed is √(1 + 4α/3) c = 1.0048531 c in every direction. In the selected replay it reaches 1.583 c relative to the material, and 2.22 c in the lab frame. The node-speed gate in `meet.py` checks parcels, not signals, so it could not catch this. The historical runs, receipts and solver are unchanged. They remain mechanical diagnostics of a non-causal law, not evidence about a causal medium. Nothing was tuned.

Instrument: [shatter/meet_causal.py](shatter/meet_causal.py), with controls in [shatter/meet_causal_check.py](shatter/meet_causal_check.py). Receipt: [shatter/meet_causal.json](shatter/meet_causal.json), produced on tosh (x86_64, NumPy 2.5.5, one BLAS thread). Both scripts ran under `python -O`. Every check raises explicitly, so disabling assertions cannot skip one.

**Revised 2026-12-12** ([STRICT-GATES §4](STRICT-GATES.md#4-the-current-3d-runner-reaches-no-regularized-fallback)):
- **No more clipping.** The scan no longer clips a negative fastest c² to 0. A negative fastest c² or a nonfinite value now stops it as `Unresolved`, with time, element, direction and the signed value.
- **Negative slowest c² is recorded as instability.** One frame of the replay has it: t = 0.07, minimum −2.71e-5.
- **Exact zero references.** The replay comparison treats a zero reference exactly, with no 1e-300 offset.
- **Unchanged result.** The verdict and every previously recorded number are identical. The earlier receipt is kept as [shatter/meet_causal-52d4c06.json](shatter/meet_causal-52d4c06.json).

## Law and units

The law is `material_sample.response` as `meet.py` drives it. The instrument checks that the sources are the `1aab784` blobs `material_sample.py` 75ea80d, `meet.py` 17c337e and `material_faces.py` eb790bb. The units are ρ₀ = 1 (mass = volume, checked) and c = 1 (the `speed>=1` gate and "0.98678c" in MEET-RESULTS). Per unit reference volume, with E = (FᵀF − I)/2 and a Maxwell memory m that is frozen on the wave time scale:

W = −½(J − 1) + J ln J − J + 1 + α|dev E − m|²,  p = ½ − ln J,
P = −pJF⁻ᵀ + 2αF G,  G = dev E − m.

The memory follows a pointwise relaxation ODE (`relax`). That ODE is lower order, so the principal part, and hence the characteristics, is the tangent at fixed m. `response()` has no velocity-dependent stress. The solver is Newtonian, so a front with current normal n travels at v·n ± c in the lab frame.

## Characteristics

The full first Piola tangent A_iJkL = ∂P_iJ/∂F_kL carries the initial stress:

A = J(1 − p) F⁻¹_Ji F⁻¹_Lk + pJ F⁻¹_Jk F⁻¹_Li + 2α δ_ik G_LJ + α F_iL F_kJ + α b_ik δ_JL − (2α/3) F_iJ F_kL,  b = FFᵀ.

**Reference.** For a unit reference normal N, the acoustic tensor is Q_ik = A_iJkL N_J N_L, so ρ₀U² = eig Q:

Q = J (F⁻ᵀN)(F⁻ᵀN)ᵀ + α[2(N·GN) I + b + ⅓(FN)(FN)ᵀ].

**Current.** The normal is n = F⁻ᵀN/|F⁻ᵀN| and the speed relative to the material is c = U/|F⁻ᵀN|. Equivalently ρc² = eig of (1/J) F_jJ F_lL A_iJkL n_j n_l, with ρ = 1/J. The instrument evaluates both routes.

The pressure terms combine to J(F⁻ᵀN)(F⁻ᵀN)ᵀ, so the initial pressure is not dropped; it cancels. On its own, the volumetric part is a barotropic fluid with c² = dp/dρ = J in every current direction and no transverse stiffness. At F = I, m = 0 the spectrum of c² is (α, α, 1 + 4α/3).

**Pressure alone bounds nothing in anisotropic states.** The deviatoric and frozen-memory terms depend on direction:
- **Compressed control:** F = diag(1.5, 1/1.5, 0.99) has J = 0.99 and √J = 0.995, but its fast speed is 1.0277 c.
- **Random states:** over 64 random deformations with memory (J from 0.34 to 4.44), fast c² − J ranged from +0.0042 to +0.112, and 49 states were superluminal. The middle mode reached 11.4α.
- **Hyperbolicity:** the slowest eigenvalue fell below zero (−0.0058) in some random states, i.e. hyperbolicity was lost there.

## Verification against the actual response

The tangent was computed three ways: complex step (h = 10⁻³⁰) and central differences (h = 10⁻⁶) of the unmodified `response()`, and the closed form. The differences move the real tetrahedron vertices by hEX, so F changes by hE through `reference_gradient`, `deformation` and a volume ratio J, exactly as in `meet.evaluate`. Worst relative disagreement with the complex-step tangent:

| States | Closed form | Central differences | Major symmetry | c² reference vs spatial |
|---|---:|---:|---:|---:|
| rest, 203 directions | 2.2×10⁻¹⁶ | 1.0×10⁻¹¹ | 0 | 6.7×10⁻¹⁶ |
| 64 random anisotropic with memory | 6.1×10⁻¹⁶ | 4.4×10⁻¹⁰ | 1.3×10⁻¹⁵ | 7.1×10⁻¹⁵ |
| 72 stored history elements (extremes of c, J, G, m, slowest mode) | 1.1×10⁻¹⁵ | 2.2×10⁻⁹ | 2.4×10⁻¹⁵ | 5.8×10⁻¹⁵ |

The rest margin is c² − 1 = 9.73×10⁻³. That is at least six orders of magnitude above any discrepancy in the table.

The [controls](shatter/meet_causal_check.py) run the same `response()` with α temporarily replaced:
- **Fluid (α = 0):** 32 random states with p from −0.44 to 1.39 give c² = J in every direction and no transverse stiffness, while their reference U² differs by up to a factor of 6.9 between directions.
- **Hooke (α = 0.3 at rest):** the spectrum is (0.3, 0.3, 1.4).
- **Planted errors:** the check caught each one. Dropping the frozen-memory term gives a relative error of 4.2×10⁻³, dropping the initial-pressure term 0.72, and treating memory as zero 4.9×10⁻³. Using reference speed as current speed is off by up to 2.2 in c².

## The selected historical replay

`meet.run(12102, .2, .00025, follow=True)` ran unchanged in a scratch directory. It matched its [stored receipt](shatter/receipts/meet-follow.jsonl) to a relative difference of 1.7×10⁻⁹ (that receipt was made on another host): it stopped `separated` at trigger .06225 with center 774. All 17 stored frames were scanned with 1,203 reference normals per element. A sampled direction gives a real characteristic, so the maxima are lower bounds on the true supremum.

| t | Elements with c > 1 (of 4,224) | Max c rel. to material | J there | √J | Max lab signal | Min c² (slowest) |
|---:|---:|---:|---:|---:|---:|---:|
| −.00025 (rest) | 4,224 | 1.00485 | 1.000 | 1.000 | 1.00485 | 7.3×10⁻³ |
| 0 (kicked) | 4,224 | 1.00485 | 1.000 | 1.000 | 1.992 | 7.3×10⁻³ |
| .03 | 2,849 | 1.292 | 1.631 | 1.277 | 2.116 | 1.3×10⁻³ |
| .06225 (release) | 2,675 | 1.543 | 2.325 | 1.525 | 2.220 | 1.1×10⁻⁴ |
| .070 | 2,658 | 1.583 | 2.446 | 1.564 | 2.213 | −2.7×10⁻⁵ |

The fastest element always exceeds the fluid estimate √J. In the stored memory, the largest asymmetry was 0 and the largest trace 3.3×10⁻¹⁷.

There is a secondary finding at t = .070. The slowest sampled mode has c² < 0: the frozen-memory acoustic tensor is no longer positive definite in some element, so strong ellipticity is lost and the continuum problem there is ill-posed. This is reported, not used for the verdict.

## Scope

- **All 39 receipt runs are affected.** That is 12 screen, 6 follow and 21 work runs, and each starts at exactly F = I, m = 0 (checked on `cube(4)`). Each therefore has superluminal characteristics in every element at t = 0. Openings, trigger times and gaps in [MEET-RESULTS](MEET-RESULTS.md) stay diagnostic and must not be cited as causal evidence.
- **Removing α would not fix it.** The fluid part alone is exactly luminal at rest and superluminal whenever J > 1, and this replay reached J = 2.45. A causal replacement law must carry a characteristic bound over the full anisotropic tangent, including memory. A pressure-only bound is not enough.
- **Scope is the continuum law.** Discrete mesh wave speeds were not measured. Other users of `response()`, such as `meet_mesh.py`, inherit the law but were not examined here.

## Replay

From the repository root:

```sh
tools/ilk-remote --lane amt-causal --no-merge --fetch proto/amtflow/shatter/meet_causal.json tosh -- \
  nice -n 15 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  bash -c 'cd proto/amtflow/shatter && ilk-python -O meet_causal_check.py && ilk-python -O meet_causal.py'
```

The controls take under a second. The full verdict, including the replay and the scan, took 2 min of one core on tosh.
