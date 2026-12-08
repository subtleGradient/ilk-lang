# clebsch: nuclei as steady vortex knots of the asymmetric-metric-tensor fluid

R&D, not for peer review. **UNRATIFIED** (lane/continuum, 2026-12-08).

The question: if Bair-Mosheh's asymmetric metric tensor Û describes a continuous medium, do stable knotted vortices of that medium behave like nucleons and nuclei? We assume no quantum mechanics: only the field, the paper's energy, and Newton's second law. A tight loop relaxes knots on the GPU, reads predictions off the steady states, scores them against measured nuclei, and ranks theory variants by gap and by complexity.

## Parts

| Part | What it is |
|---|---|
| [`../clebsch.ilk/spec.ilk`](../clebsch.ilk/spec.ilk) | The ILK contract. It defines five per-step kernels (cell energy and partials, force, energy sum, arrest, move) and the `relax` driver. Tiers are c99 (all cores, pthreads) and Vulkan. |
| [`ref/spec.py`](ref/spec.py) | The float64 executable spec: the energy, its exact lattice gradient, initial knots, the Hopf charge and the observables. Its docstring derives the energy from the paper. |
| [`clebsch_ctypes.py`](clebsch_ctypes.py) | Loads the libraries `ilk check` just verified and holds a batch of configurations. |
| [`loop.py`](loop.py) | Theory variants → one batched relax → predictions → gaps → a table ranked by loss and strokes. |
| `data/` | Reference data fetched 2026-12-08: AME2020 [`mass_1.mas20.txt`](https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt) (sha256 `e8599c6d…3307`) and the IAEA [charge-radius table](https://www-nds.iaea.org/radii/charge_radii.csv). |
| `runs/` | One JSON per loop run (rows, score, reality) and the relaxed fields (`*-fields.npz`), the key frames. |

## The physics, and what we changed

The paper (preprint §§1–4) builds Û = S + A:
- S = diag(−α_s², α_s⁻², α_s⁻², α_s⁻²) is the symmetric part.
- A_ij = −α t_p Ω_ij, with the Clebsch vorticity Ω = dλ∧dβ, is the antisymmetric part.

The Lagrangian is ¼P_c(Û:Û − 4). For a static field with no slip, no compression and no cosmic load, this is f(ε) + ½ΣA_ij². Here ε = 1 − α_s² is the shear load, and f(ε) = ¼[(1−ε)² + 3(1−ε)⁻² − 4] = ε + 5/2 ε² + … diverges at ε → 1 (cavitation).

Our changes, each counted as a stroke:
- **T1.** (λ, β) are coordinates on a sphere: n = (√(1−l²)cos β, √(1−l²)sin β, l). Then dλ∧dβ is exactly n·(dn×dn). The shear load uses |dn|² instead of |λ dβ|², which depends on the gauge and diverges logarithmically where β winds.
- **T2.** The static energy is +L. The paper fixes no sign for it.

In units where the quartic coefficient is 1, the energy density is

  e = f(ζ s)/ζ + Σ_{i<j}|D_i n × D_j n|² (+ γ e², the paper's hyperelastic C₁(I₂−4)² term),  s = Σ|D_i n|².

Its limits:
- At ζ → 0 it is the Faddeev–Skyrme model, whose solitons are knotted (Sutcliffe 2007).
- ζ, the load per unit gradient, is the theory's one free constant here. It is set by the unknown circulation scale of λ.

### Discretization note

On the lattice the quartic term is written |D_i n × D_j n|², not (n·(D_i n × D_j n))². The two agree in the continuum. On the lattice, however, the triple-product form vanishes when a link flips to the antipode, and knots unzip through such flips.

## Findings (2026-12-08)

1. **The paper's cavitation limit is what keeps knots alive on a lattice.**
   - At ζ = 0 a charge-1 knot unwinds to the vacuum at both h = 0.15 and h = 0.125. A hedgehog pair through the knot costs only about 4π/h.
   - At ζ = 0.02 and ζ = 0.05 the knot relaxes to a steady state and keeps its charge.

   With ζ > h²/4, an antipodal link has infinite energy (cavitation), so the Hopf charge cannot leak. In this medium, the knot's topological charge is protected by cavitation (`tools/zscan.py`).

   | ζ | E (Sutcliffe units) | r_rms | peak load |
   |---|---|---|---|
   | 0.02 | 1.448 | 1.50 | 0.42 |
   | 0.05 | 1.963 | 1.76 | 0.54 |

2. The loop's first table is below.

3. **The §4.1 energy T₀₀ does not hold a charge-1 knot in any run so far** (2026-12-08). T₀₀ = P_c(1 − α_s²) is selected by `prm[3]`, or `-t1`/`-t2` in a theory name:

   | form | density | status |
   |---|---|---|
   | `t1` | min(s, 1/ζ) | The paper's T₀₀ under T1. It has no vorticity term, so Derrick scaling leaves no static knot of finite size at γ = 0. |
   | `t2` | min(s, 1/ζ) + Σ\|D_i n × D_j n\|² | Ours (T3): T₀₀ plus the vorticity energy. |

   - T₀₀ contains no A_ij term. The vorticity enters it only through the load, which T1 writes as s. That is why both forms exist.
   - A cavitated cell costs a finite 1/ζ, so the cavitation protection of finding 1 is gone: on a lattice a knot can unwind through links that cost a finite amount.
   - At ζ = 0.04, γ = 0, every knot of both forms ends at Q ≈ 0 (A = 1–6, h = 0.203), and at A = 1 on h = 0.125 too. The Lagrangian control in the same batches keeps its charge.
   - No charge-1 knot survived at ζ = 0.005–0.1 or γ = 0–1 (not every combination was run). So E(1), b(A) and an E(A) exponent are undefined for T₀₀.
   - With γ > 0, some multi-charge initial fields (seed 1) keep part of their charge.
   - Many configurations end with dt = 0: the arrested flow jams at the kink of min. Their leftover energies are not converged minima.
   - Not tested: whether `t2` has a continuum knot that a much finer lattice would hold. The unwinding seen here goes through lattice-scale links.

   Runs (steady states only, `--no-score`): `runs/20261208-114827` (the main run), `-115344` (ζ and γ), `-115455` (h = 0.125), `-115957` (larger γ).

4. **No Û-invariant energy tried gives near-linear E(A)** (2026-12-08; the linear-E(A) test, preregistered in [the task](../../.tasks/task-continuum-linear-ea-test.md) at `3450cd0` before any run). Forms 3–5 were added to `cell` for it (`prm[3]`): `SS` = ¼(S:S − 4) alone, `AA` = ¼A:A alone, `det` = (−det Û − 1)/2 = ((1 − ζs)⁻² − 1)/(2ζ) + q.

   | energy | ζ = 0.04, γ = 0 | ζ = 0.04, γ = 0.1 | ζ = 0.16 |
   |---|---|---|---|
   | L | p = 0.747 | p = 0.757 | failed as run |
   | det | p = 0.748 | p = 0.751 | failed as run |
   | SS | p = 0.732 (A = 1–5) | p = 0.777 | failed as run |
   | AA | failed as run | failed as run | not run (AA does not read ζ) |
   | T₀₀ t1, t2 | failed as run | failed as run | failed as run |

   - Pass was p ≥ 0.98. Every exponent that could be measured is 0.73–0.78: the Vakulenko–Kapitanski-like Q^¾ of the Faddeev–Skyrme family, whatever the invariant.
   - **SS holds knots with no quartic term.** The cavitation wall alone stops the Derrick collapse that the quadratic term would otherwise drive. Its E(A) is still about A^¾.
   - **AA** (no gradient term) spreads and loses charge, as Derrick scaling says it should.
   - **ζ = 0.16 on h = 0.203:** the initial rule could not bring the peak load under 0.9 for A ≥ 3 before its widening cap, so those fields started past cavitation (nan). Only A = 1–2 held.
   - **T₀₀** on cake's c99 tier repeats the tosh Vulkan result: no charge-1 knot. One multi-charge state agrees across tiers: t2, γ = 0.1, A = 2 is E/NORM 2.863 on c99 against 2.872 on Vulkan.
   - Every steady state ends with the arrested flow's dt at 0 or near it: float32 can no longer lower the energy. The L run repeats the 72³ plate's energies (`011343`) to 3–4 digits.

   Runs: `runs/20261208-121648` (L and det, tosh Vulkan, 460 s), `-121550` (SS and AA, tosh Vulkan, 396 s), `-124116` (t1 and t2, cake c99, 30 laps in 1747 s, ended unconverged). None reached the 30-minute cap. Plates `print/plates/linea-*` and `t00-*`; records in `kills/` (see its README).

## Running

```sh
tools/ilk-remote tosh -- ilk check proto/clebsch.ilk          # c99 + vulkan cells against the float64 law
tools/ilk-remote --no-merge --fetch proto/clebsch/runs/ tosh -- ~/ilk-lanes/.venv-ref/bin/python -u proto/clebsch/loop.py
```

The loop runs `ilk check --col relax` first and refuses to run unverified cells. `--tier c99` uses every CPU core instead of the GPU. On gold, run it under `tools/gold-slot`.

### The First print

```sh
python3 proto/clebsch/print/print.py      # writes proto/clebsch/print/out/index.html
```

Plates are `print/plates/<id>.{csv,json}`; adding one needs no code change. [`judge.py`](print/judge.py) with `judge-v0.toml` is frozen. A set of inputs is scored once ([`score.py`](print/score.py)), and each scoring appends to [`print/out/history.jsonl`](print/out/history.jsonl), which is tracked. Everything else in `out/` is regenerated.
