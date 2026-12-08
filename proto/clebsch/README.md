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
