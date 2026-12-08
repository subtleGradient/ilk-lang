---
id: task-continuum-t00-energy
level: low
status: done
blocked_by: []
---

# The paper's T₀₀ energy as a clebsch.ilk variant

Add the energy density T₀₀ = P_c(1 − α_s²) (preprint §4.1) as an option of the `cell` column, so a fully cavitated core costs a finite P_c per unit volume (a bag constant). Requirements:
- a float64 law in `ref/spec.py`;
- c99 and Vulkan cells;
- `ilk check` passing on tosh.

Then run `loop.py` with it, at A = 1–6.

## Evidence

**Done 2026-12-08** (lane/continuum). Details are finding 3 in the [clebsch README](../proto/clebsch/README.md).

**Commits.** `a2c4ec3` (law, c99 and Vulkan cells, evidence lines, `loop.py --no-score`, ledger), then the commit carrying this note (run JSON, README).

**What was built.** `prm[3]` selects the energy: 0 = Lagrangian (unchanged), 1 = T₀₀ = min(s, 1/ζ), 2 = min(s, 1/ζ) + vorticity.
- **Where it differs from the task text:** there are two forms, not one. Preprint §4.1 (as vendored in `repos/asymmetric-tensor`) gives T₀₀ no A_ij term, so the literal form 1 has no stabilizer at γ = 0. Form 2 is our addition (stroke T3).

**Checks.**
- `ilk align`: 7 columns aligned.
- `ilk check proto/clebsch.ilk` on tosh (x86_64, GTX 1080, BLAS on 1 thread): 14/14 cells PASS (c99 and Vulkan).
- Float64 finite-difference gradient check of forms 1 and 2: relative error below 1e-8.
- Not verified: gold and cake GPUs.
- Evidence sizing: the new lines draw γ up to 2.5. The fully cavitated `cell` line uses abs 2e-3 (older lines 2e-4), and the new `relax` line runs 1 step. The first attempt failed on float32 cancellation. The older evidence lines are unchanged.

**Run** (`runs/20261208-114827.json`: N = 72, h = 0.203, A = 1–6, 2 seeds, ζ = 0.04, γ = 0, 36 configurations, 91 s).
- Forms 1 and 2: 0 of 12 configurations each pass the loop's steady-state filter. All end at |Q| < 0.01.
- Lagrangian control: 7 of 12 pass, with energies within 7e-4 (relative) of `20261208-011343`.

**Follow-up checks** (`-115344`, `-115455`, `-115957`).
- No charge-1 knot in any T₀₀ setting tried (ζ = 0.005–0.1, γ = 0–1, h = 0.203; at h = 0.125, γ = 0 only).
- Four multi-charge states pass the filter at γ > 0. Two of them are A = 5 entries holding Q ≈ 3.8–3.9: the filter's 35% charge tolerance admits a lost unit.

**Not scored** against measured data, as instructed. These run files hold no `score` or `reality` keys. Without E(1) there is no b(A) to put on a plate.
