# Flow aligner: trefoil orientations by vortex-filament flow

UNRATIFIED, OURS. This is a quick, first-cut asymmetric-tensor fluid model for [Nuclei as trefoils](../README.md#nuclei-as-trefoils). Each trefoil centre line is treated as a vortex filament carrying the paper's Kelvin circulation Γ = h/M (tex l.469). The model then turns every trefoil so that the flow around all of them is least unfit. The code is [`flow.py`](flow.py). Its docstring lists what the paper fixes (P1–P5) and every approximation that is ours (O1–O9). Read O3 before trusting anything here.

```sh
PY="uv run --no-project --with torch --with numpy python proto/clebsch/wallchart/flow/flow.py"     # CPU
# tosh GPU (GTX 1080 = sm_61; current torch wheels dropped it, 2.7.1+cu126 still has it):
PYG="env FLOW_DEVICE=cuda uv run --no-project --index https://download.pytorch.org/whl/cu126 --index-strategy unsafe-best-match --with torch==2.7.1 --with numpy python proto/clebsch/wallchart/flow/flow.py"
tools/ilk-remote tosh --lane flow --detach -- $PYG he4 --restarts 64 --steps 800 --out proto/clebsch/wallchart/flow/receipts/he4.json
$PY align 12C [--variant KEY] [--restarts 32] [--steps 400]       # one assembly from data/assemblies.json
$PY zoo proto/clebsch/wallchart/data/zoo/best.json OUT.json [--max-a 40] [--only nuc-6-6,...]   # batch over the zoo
$PY sweep --max-a 16 --out receipts/sweep.json                     # every default paper assembly, random starts
$PY grid 4He out/4He-aligned --aligned --n 32                      # flow field for streamlines
```

## Interface (for the zoo's refinement stage)

```python
sys.path.insert(0, "proto/clebsch/wallchart/flow"); import flow
frames, flow_energy, info = flow.flow_align(assembly, restarts=32, steps=400)   # orientations only (default)
results = flow.flow_align_batch([a1, a2, ...], restarts=32, steps=400)          # list of the same triples
```

- `assembly` is `{"trefoils": [{"kind", "centre", "frame", "b_u", "scale_fm", "r_t_fm", ...}]}`. That is the per-trefoil record in `data/assemblies.json` and in the zoo's `data/zoo/best/<card_id>.json`, in fm. Frame columns are e1, e2, e3, and e3 is the spin axis.
- `frames` is a list of A 3×3 proper rotations in the same convention. Centres are unchanged unless `move=True`, and `move=True` is broken (see below).
- `flow_energy` is in MeV: the minimised F = −E_KE + E_contact. It is not a binding energy. E_KE is the cross kinetic energy of the filament flows. Its unit is set so that a lone neutron's self energy is M_n c²/2 (O2), which makes the result independent of the size of Γ.
- `info` holds `F_input` (the input frames scored the same way), `parts`, `spin_axis_angles_deg` (with `*_bond` = spin against the pair bond, 0 = coaxial, 90 = side by side), `near_best` (restarts within 5 MeV of the best), `restarts` and `centres`.
- Restart 0 is the input frames, so the result is never worse than the input under F. Restarts are capped by memory for large A (`BUDGET`): A ≤ 16 kept 32; A ≈ 56 should get about 4 (estimate, not run).
- Cost: the whole A ≤ 16 sweep (15 assemblies, each run from random starts and from the paper's frames), plus the grid dumps, took 14 min on tosh's GTX 1080 in float64. Setting `FLOW_DTYPE=float32` is untested.

The zoo's Module 02 energy and F are different energies. Combine them by alternating the two, or with a weighted sum; the zoo worker chooses. On the paper's own assemblies, F always prefers frames other than the paper's (see the sweep below).

## Validation, ⁴He (receipts/he4.json, tosh GPU, 64 random starts × 800 Adam steps, centres fixed at Module 02's)

| run | p–n | pp | nn | like pair vs bond | restarts within 5 MeV of best |
|---|---|---|---|---|---|
| paper (Module 02 seed) | 90, 90, 90, 90 | 180 | 180 | 90 (side by side) | n/a |
| **SIGN = −1 (maximise cross KE), the default** | 87.5–92.0 | 163 | 178 | 89 | 12 |
| SIGN = −1 plus contact shear (O4) | 87–92 | 174 | 177 | 88–90 | 12 |
| SIGN = +1 (minimise KE) | 87–94 | 176 | 173 | 2–4 (coaxial) | 8 |
| either sign with `--move` | collapses: every spin parallel or antiparallel, stacked | | | | |

- **Yes, with a caveat.** From random starts, SIGN = −1 reproduces the paper's 90° p–n and 180° like-pair spin-axis angles. It also reproduces the like pairs lying side by side and the 42°/48° p–n spin-to-bond angles. Relaxing from the paper's own frames changes F by only 5.7 MeV (−251.3 to −257.0).
- **The caveat:** the sign was chosen on this test. SIGN = +1 gets the angles right but puts the like pairs coaxial, so ⁴He is not an independent confirmation.
- **Phase:** with the paper's spin axes fixed, turning each trefoil about its own axis barely changes F: 0.6 MeV in the receipt (run at SIGN = +1), about 3 MeV in a short SIGN = −1 check. Over all orientations F spans about 500 MeV. Under F, the spin axes carry the alignment and the phase does not.

## Sweep over the paper's other assemblies (receipts/sweep.json, A ≤ 16, 32 restarts × 600 steps)

Each entry is the mean absolute difference, in degrees, between the sorted spin-axis angles of the random-start optimum and of the paper's assembly. The paper's assemblies come from his static energy, not from flow, so this is a weak cross-check.

- The 2α systems agree: ⁴He 2–17°, ⁸Be 3–7°.
- Most others differ by 10–40°: ⁶Li, ⁷Li, ⁷Be, ¹⁰B, ¹²C, ¹⁴C, ¹⁴N.
- ⁹Be, ¹¹Li and ¹⁶O differ most, at 40–76° on like pairs.
- For A ≥ 9 only 1–2 restarts land within 5 MeV of the best, so those optima are not converged.
- F always prefers its own frames to the paper's, by 6 MeV (⁴He) up to 370 MeV (¹¹Li).

## Flow grids for streamlines (out/, gitignored, regenerate with `grid`)

`out/<name>.json` holds the grid box, the field offsets into `out/<name>.bin`, and every trefoil's centre line (96 points) with its r_t and Γ.

- `.bin` is float32 little-endian in C order, indexed [ix][iy][iz]. It holds `u` (n,n,n,3) in units of c, and `strain_norm` |S|, `rotation_norm` |W| and Q = (|W|² − |S|²)/2 of ∇u = S + W. That split of ∇u is the asymmetric-tensor reading.
- Files present: `4He-paper`, `4He-aligned` (32³) and `12C-paper`, `12C-aligned` (40³).
- The speeds near a tube reach ~Γ/(2π r_t) ≈ 1.7c. The paper says |u_wall| ≤ √α c ≈ 0.085c (tex l.472), so with thin filaments the paper's Γ and r_t are inconsistent. Streamline shapes are unaffected; magnitudes are not physical. This is a question for Binyamin.

## Known defects, next refinements

- O3 (which sign of the energy, and minimising a conserved energy at all) is the weakest point. A real dissipative or impulse-constrained relaxation should replace it.
- `--move` needs a real short-range repulsion, for example the zoo's Module 02 energy, before centres can be freed.
- There is no image flow from the cavity walls and no compressibility (O1). Large A uses the far-field dipole limit (O7) and few restarts.
