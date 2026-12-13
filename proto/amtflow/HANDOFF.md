# amtflow: handoff after the night of 2026-12-10/11

**Correction · 2026-12-12.** These are incompressible geometry and shear diagnostics, not runs of the full AMT medium. The original description below overstates fidelity. Both the base and elastic implementations remove longitudinal forcing. No nucleon verdict follows. The campaign is retired; do not follow restart instructions. See the [retrospective](COMPRESSIBILITY-RETRO.md).

## Start here

1. Proton (`p`) and neutron (`n`) vortex-knot flows in Binyamin's AMT medium ran overnight. 182 runs finished, 0 failed, and 3 are partial. The data is on **tosh**, under `~/amtflow-data/streams/` (amtstream/1, one folder per run) and `~/amtflow-data/m3e/streams/` (the elastic medium M3e).
2. For pictures, start with the hero runs `p.M0r2000.R1.A1.N256.s1` and `n.M0r2000.R1.A1.N256.s1`, and with M3e `p.M3e.R1.A2.N192.s0` and `n.M3e.R1.A2.N192.s0`, which add his strain tensor.
3. **A video of p and n side by side takes one command and about 30 s on tosh:** see [Video](#video-p-and-n-side-by-side). Run it on tosh or cake, never on gold (AGENTS.md).
4. Every stream reads with `proto/amtstream/amtstream.py` (Python) or `amtstream.js` (browser); see [proto/amtstream/README.md](../amtstream/README.md).
5. **Verdicts: every cell is undecided, grade D.** Nothing about H0 or H1 is decided. Instrument checks, incomplete controls and an unexplained negative control stop every cell. See [Verdicts](#verdicts).
6. The night's report (tables, verdicts, gaps) is in [report/night-2026-12-11/](report/night-2026-12-11/verdicts.md). It is a snapshot of the finished runs at 06:16 EST, built by hand from commit `ab342b2`.
7. Read [Traps](#traps) before plotting anything. Times are in τ₀ = 0.37758 fm/c; |S| carries a √2; tracker quantities mean little after the knot unties.
8. The loop is still running on tosh and cake (`proto/amtflow/loop/status.sh`). It is retrying p and n at N 384, then the 6 fm box control; see [The loop](#the-loop).
9. Rules: [PREREG.md](PREREG.md) is frozen. Amendments A-001 to A-007 are in [PREREG-AMENDMENTS.md](PREREG-AMENDMENTS.md); A-005, A-006 and A-007 were written after results were seen.
10. Ask before deleting anything under `~/amtflow-data`. The streams there are the only copy.

## What ran

All runs are on tosh: cake shipped its finished streams there and verified their sha256. Times are in τ₀ and grids are N³. Box is 4 fm unless stated.

| Group | Stratum | Grids (host) | Runs |
|---|---|---|---|
| Q0 gates: smoke p, n and mirrors | M0 Re 2000, R1, A1 | 96 | 4 |
| Control sets: n, p, p_med, seeds 0–2, chaos twins, mirrors, scaled-box p_med (A-005) | M0r2000.R1.A1 | 144, 192 (cake); 192, 256 (tosh) | 42 |
| the same | M0r500.R1.A1 | 144, 192 (cake); 256 (tosh) | 24 |
| the same | M0r2000.R2.A1 (swirling jet) | 144, 192 (cake) | 17 |
| the same | M2b.R1.A1 | 144 (tosh) | 13 |
| One-factor swaps (X_b, X_b_R, X_scale, X_M; X_tw, X_oval on the 12-strand bundle with its references) | M0r2000.R1.A1, seed 1 | 192 refine tier (tosh); 144 (cake) | 28 |
| Lobe combinations: the H1b set plus ring1, ring3, tref_x1 | M0r2000.R1.A1, seed 1 | 192 refine (tosh), 144 (cake), 256 (6 so far) | 32 |
| Light nuclides ²H, ⁴He (his Module 02 placements, `data/nuclides.json`) | M0r2000.R1.A1 | 216, box 6 fm, hero | 2 |
| Mirror precision test, float32 and float64 | M0 Re 2000 and Re 500 | 96 | 18 |
| M3e, his elastic medium (A-006, run from the solver worker's lane) | M3e.R1.A2 | 96, 144, 192 (hero) | 12 |
| **Partial, unusable for lifetimes:** p, n, p_med at 384 ran out of CUDA memory at 1.0–1.5 τ₀, before any untying | M0r2000.R1.A1 | 384 | 3 |

The scaled-box p_med runs exist only at N 144, so the A-005/A-007 check reads "unknown" at finer grids.

## Key runs

Host is tosh. Paths are under `~/amtflow-data/streams/`, or `~/amtflow-data/m3e/streams/` for M3e. "sha" is the first 16 hex digits of the sha256 of the run's `records.jsonl` (its manifest), as of 06:40 EST. Cadences are in τ₀. Every run has `diag` (scalars) every 0.05.

| Run | Tier | Size | sha | Events (τ₀) |
|---|---|---|---|---|
| `p.M0r2000.R1.A1.N256.s1` | hero | 2.71 GB | 1a44fd8b1dba6dfd | untie 1.6; ends 6.55 |
| `n.M0r2000.R1.A1.N256.s1` | hero | 3.35 GB | 7b33a193de728c45 | near miss 0.3, untie 2.6; ends 7.5 |
| `p.M0r2000.R1.A1.N384.s1` | hero (partial; resumes at the refine tier) | 0.37 GB | (growing) | none yet; stopped at 0.95 |
| `n.M0r2000.R1.A1.N384.s1` | hero then refine, running now | 0.39 GB | (growing) | near miss 0.3 |
| `p.M3e.R1.A2.N192.s0` | hero + strain | 5.63 GB | 918d751851eb4d39 | untie 3.5; ends 10.0 |
| `n.M3e.R1.A2.N192.s0` | hero + strain | 5.58 GB | 954171e9ef497961 | untie 2.5; ends 10.0 |
| `d2.M0r2000.R1.A1.N216.s0.box6` | hero | 2.15 GB | 11ac6c53d1517fd4 | first merger 1.15–1.25; ends 6.15 |
| `he4.M0r2000.R1.A1.N216.s0.box6` | hero | 2.72 GB | 74d7e8a4bd1d561f | first merger 1.1–1.2; ends 6.15 |
| `n.M0r2000.R1.A1.N192.s1` / `p.…N192.s1` | refine | 0.91 / 0.66 GB | 8df5c66d805fbf73 / 8eb7d6f7cedc8998 | n untie 2.55; p untie 1.6 |
| `n.M0r2000.R1.A1.N192.s1.X_b` (n with p's pitch) | refine | 0.66 GB | 016c5eb67b0b3fbd | untie 1.6, like p |
| `uud_lobe.M0r2000.R1.A1.N256.s1` | sweep | 0.29 GB | 28d4ab06b157580c | untie 1.3 |

**Fields by tier.** Shapes are components first, then grid axes. Grid axis 0 is x. Boxes are periodic.

| Record | Kind, shape | Tier, cadence |
|---|---|---|
| `diag` | scalars: E, Z, H, wmax, smax, w999, s999, eps, Gc, dmin, Wr, ncomp, adet, Vcav, as_min, sigma_core, … | all, 0.05 |
| `core` | polylines: core lines, 11 attrs per vertex (arclength, w, sigma, tangent, curvature, torsion, alpha_s2, axial_speed, lobe) | all, 0.05 |
| `u_trk` | field [3, 80³]: velocity, enough to redo the tracking | all, 0.25 |
| `hist_w`, `hist_s`, `hist_qr`, `sh_w2` | distributions; `spec_E` (scalars) | all, 0.5 |
| `u_lo` | field [3, 64³], f16 | all, 1.0 |
| `u_final` | field [3, N³], f32 | all, once |
| `w_core` | field [3, crop]: full-resolution vorticity around the cores | refine and hero, 0.25 |
| `slice_eq`, `slice_ax0–2`, `slice_th0–2` | slice [10, N²] (th: 1.2 fm planes): ux uy uz wx wy wz S alpha_s2 p h | refine 0.25; hero 0.1 |
| `tracers` | particles: 4096 with stable ids; attrs ux uy uz w alpha_s2 group | refine 0.1; hero 0.05 |
| `amt_probe` | particles: 72 stations × 9 points, 19 attrs (the AMT sample, below) | refine 0.25; hero 0.1 |
| `u_mid` | field [3, 96³] | refine, 0.5 |
| `vid` | field [6, 128³], f16: ux uy uz w S alpha_s2 | hero, 0.1 |
| `stream_seeds`, `stream` | 512 seeds; 512 streamlines of 256 points | hero, 0.5 |
| M3e only: `strain` [6, 64³] (1.0), `vid_strain` [6, 128³] (0.1), `el_*` slices [6, N²] (0.1), `probe_strain`, `strain_final` | his Almansi strain e = (1 − C)/2, six components; his stress is 2 μ_s e | hero |

## The AMT sample: rebuilding his tensor

PP l.203 builds Û = S + A from seven numbers, all stored in `amt_probe` at every probe point:

- **The seven numbers:** α_s², v⊥ (3) and Ω (3).
- **Also stored:** the full velocity gradient `du{a}_d{b}`.
- **Constants:** `alpha` and `t_planck_fm_c` are in `run.json` params.
- **The tensor:** S₀₀ = −α_s², S_ii = 1/α_s²; A₀ᵢ = −α v⊥ᵢ/c; A_ij = −α t_p Ω_ij, with Ω_ij = ½(∂_j u_i − ∂_i u_j).
- **Two catches:**
  1. The `vperp_*` attrs hold the full velocity u/c at the point. v⊥ is u minus its part along the core tangent; the script projects it.
  2. The `Omega_*` attrs are the vorticity vector ω = curl u, in c/fm.
- **Do it in float64:** A_ij is about 1e-21.

[handoff/amt_tensor.py](handoff/amt_tensor.py) does all of this. It ran in under 1 s on tosh:

```sh
cd ~/amtflow-report-2026-12-11/code      # or any checkout with proto/amtstream
~/ilk-lanes/amtflow-env/.venv/bin/python proto/amtflow/handoff/amt_tensor.py ~/amtflow-data/streams/p.M0r2000.R1.A1.N256.s1
# p.M0r2000.R1.A1.N256.s1 t = 3.70 tau0: 648 points; U at station 0 ...
# spatial A_ij (off-diagonal) max |.|: 2.75e-21 ; points with alpha_s^2 <= 0 (S_ii = inf): 550 of 648
```

`from amt_tensor import amt_tensors; pos, U, station = amt_tensors(record, alpha, t_p)` gives U as (P, 4, 4) float64. α_s² is clipped at 0. Under A1 most probe points sit where |u| ≥ v_s (550 of 648), and there S_ii = ∞. At M0 α_s² is only a diagnostic; it acts on the flow only at M2.

## Loading

Python: any Python with numpy. On tosh use `~/ilk-lanes/amtflow-env/.venv/bin/python`.

```python
import sys; sys.path.insert(0, "proto/amtstream"); import amtstream as ams
run = ams.open_run("/home/tom/amtflow-data/streams/p.M0r2000.R1.A1.N256.s1")
run.meta["params"]["tier"], run.meta["provenance"]["git_commit"], run.meta["synthetic"]   # 'hero', '…', False
d = run.scalars()                                   # {"t" (fm/c), "E", "wmax", ...}; t / 0.37758 is tau0
v = run.records("field", "vid")                     # lazy: nothing loaded yet
w = v[30].array()[3]                                # |w| on 128^3 (float32, c/fm), component order in v[30].meta["components"]
lines = run.records("polylines", "core")[40].lines()
```

Browser: serve tosh's streams with Range requests, on the tailnet only. [handoff/serve.py](handoff/serve.py) is stdlib; it was tested with curl and returned 206 for a Range request.

```sh
ssh tom@tosh 'cd ~/amtflow-report-2026-12-11/code && python3 proto/amtflow/handoff/serve.py ~/amtflow-data/streams --bind $(tailscale ip -4) --port 8765'
```

```js
import { listRuns, openRun } from "./amtstream.js";      // proto/amtstream/amtstream.js
const run = await openRun("http://100.78.127.13:8765/p.M0r2000.R1.A1.N256.s1/");
const sl = await run.slice(run.select({ kind: "slice", name: "slice_eq" })[20]);   // Float32Array [10, 256, 256]
```

`runs.json` at the root lists the runs.

## Video: p and n side by side

[handoff/video.py](handoff/video.py) uses numpy, amtstream and ffmpeg; it needs no matplotlib.
- **What it draws:** |ω| on the z mid-plane of `vid`, p on the left and n on the right.
- **Colour:** one log scale for both, covering 3 decades below the peak.
- **Labels:** time in τ₀, medium (level, reading, amplitude), and SYNTHETIC/REAL.

Tested on tosh on 2026-12-11: **27 s** for 75 frames (t = 0–6.55 τ₀), giving a 1040×552 mp4.

```sh
ssh tom@tosh
cd ~/amtflow-report-2026-12-11/code
~/ilk-lanes/amtflow-env/.venv/bin/python proto/amtflow/handoff/video.py ~/amtflow-data/streams \
    p.M0r2000.R1.A1.N256.s1 n.M0r2000.R1.A1.N256.s1 /tmp/pn.mp4
# /tmp/pn.mp4: 75 frames, t = 0.00..6.55 tau0, log10|w| in [-1.03, 1.97] (c/fm), REAL, mid-plane z
scp tom@tosh:/tmp/pn.mp4 .
```

- **Other options:** `--axis x|y` and `--every 2` work.
- **M3e:** use the stream root `~/amtflow-data/m3e/streams` and the ids `p.M3e.R1.A2.N192.s0`, `n.M3e.R1.A2.N192.s0`.
- **Non-hero runs:** only hero runs have `vid`. For the others, `python3 proto/amtstream/amtstream.py frames RUN --name slice_eq --out DIR` renders slices.
- **Artefacts:** the log scale shows faint "+"-shaped streaks along the grid axes about 3 decades below the peak. They are spectral ringing from the 128³ downsampling. For figures, use 2 decades or the full-resolution `slice_*` records.

## Verdicts

From the snapshot at 06:16 EST. Each cell is shown in three readings (PREREG, A-005 as written, A-007); they agree in every cell, so none is EXPLORATORY. Every cell is grade D. The full text is in [report/night-2026-12-11/verdicts.md](report/night-2026-12-11/verdicts.md) and `verdicts.json` (each row has `readings`).

| | M0r2000.R1.A1 (primary) | M2b.R1.A1 (primary) | M0r2000.R2.A1 (primary) | M0r500.R1.A1 | M3e.R1.A2 |
|---|---|---|---|---|---|
| H0, H1a, H1c | undecided: instrument_check_failed (mirror at t = 0: Gc 1.04e-3 and dmin 1.25e-3 at N 192) | undecided: negative_control_failed | undecided: instrument_check_failed (mirror residual grows faster than chaos, A31) | the same (A31) | the same (A31) |
| H1b | undecided: controls_incomplete | not_run | not_run | not_run | not_run |

Overall: H0, H1a, H1b and H1c are all **undecided**.

**Observations.** These carry no verdict and are grade D at most: few seeds, controls incomplete. Some were seen before an amendment, and those are EXPLORATORY.

- **M0, both Re: the proton unties first.** At Re 2000, p unties at 1.5 τ₀ and n at 2.45–2.5, at every grid from 144 to 256. At Re 500 the times are 1.85 and 3.0. p_med tracks n: 2.5 against 2.5. `n` with the proton's pitch (`X_b`) unties at 1.6, like p. So at M0 the split is the pitch b_u, not the mass. This is the reverse of H1c's direction.
- **M3e reverses it:** p unties at 3.4–3.5 and n at 2.4–2.5. One seed each, and A-006 makes this EXPLORATORY.
- **Lobes:** every lobe combination is short-lived (0.15–3.9 τ₀). Kendall's τ for the P-order is 0.6. ring1 and ring3 survived the 20 τ₀ run; that means "survived", not "lifetime 20".
- **Born broken:** `ddd`, `uuu` (b = 0.05) and `b_obl` are `merged_at_start`. Their strands overlap at this core size, so the tracker reads det 1 at t = 0 for a trefoil curve. Their 0.15–0.4 τ₀ "lifetimes" are set by our initial condition. H1b is shown with and without them (`without_merged_at_start`); the frozen rule, with all of them, decides the cell. Every other combination starts with the right determinant.
- **²H and ⁴He:** the first event is strands of different nucleons merging (components 2→1 at 1.15 τ₀; 4→3 at 1.1), not one nucleon untying. The single-knot `untie` event does not fit assemblies; read it as the first merger.

## Known problems

- **N 384 is partial.** On tosh's 8 GB GTX 1080, n, p and p_med ran out of CUDA memory at 1.0–1.5 τ₀ in hero tier. They are being retried from checkpoint with `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` at the refine tier, and fall back to cake if that fails. A resumed run's stream switches tier part-way (hero records stop at the resume time). Until a run has its `end` record, it counts as incomplete and is never read as finished.
- **The 6 fm box control** for n and p is queued right after 384. Until it runs, the p/n lifetime order is only known in the 4 fm periodic box, where the images are close.
- **Mirror check (PREREG §7.4):**
  - At N 192, the tracker quantities Gc and dmin miss 1e-3 at t = 0 (1.04e-3 and 1.25e-3). The frozen rule fails the M0r2000.R1.A1 cells. The loop keeps spending on that stratum pending the orchestrator's ruling.
  - "Growing faster than chaos" (A31, two definitions, both in `gaps.json`) fails three strata.
  - The float64 test shows the mirror residual is round-off: it drops from about 1e-7 to about 1e-16, and does not grow in float64.
- **Scaled-box p_med (A-005/A-007):**
  - In each run's own units the scaled twin matches n at t = 0 (8e-7).
  - Later it reaches 7.3e-3 at 1.5 τ₀ (M0r2000.R1, N 192 and 256). That number rests on linear time interpolation of `u_trk` stored every 0.25 τ₀, which the solver worker distrusts at A1. Treat it as unverified.
  - R2's twin differs by 9e-3 even at t = 0: part of R2 does not scale. Unexplained.
- **M2b's negative control fails;** its scaled-box run is not in yet.
- **No real builder yet** for figdata F2–F11, `ic_check`, `his_numbers`, `budget`. Those products are SYNTHETIC placeholders and say so (`gaps.md`).

## Traps

- **Units.**
  - Streams store time in fm/c; τ₀ = 0.37758 fm/c, so `t / 0.37758` is τ₀. Lengths are in fm and speeds in c.
  - `amt_probe` `Omega_*` is the vorticity vector in c/fm.
  - `vperp_*` is the full u, not v⊥.
- **|S| = √(2 S:S).** `diag` s999/smax and the `S` components already include the √2. The CFD core's raw value does not.
- **Tracker quantities after untying.** Gc, dmin, Wr, ncomp and adet come from the core lines. After the first untying a 0.14 % change moves them by order one ([SOLVER.md](SOLVER.md)). The A-005 reading drops them as p–n effects; lifetimes still count.
- **Physical versus scaled units.**
  - In scaled units the proton's vorticity is larger by (R_max(p)/R_max(n))² = 1.327 from normalisation alone (PREREG §3).
  - The p_med/n check is meaningful only in scaled units (A-007).
  - PREREG compares p and n in physical units.
- **M0's Re (500, 2000) is ours, not his** (PREREG §2). His own viscosity (M1, Re_Γ = 4π) diffuses a knot in about 0.4 τ₀.
- **Partial streams.** A stream without an `end` record is not finished. Check `run.end` before reading lifetimes.
- **SYNTHETIC.** Fallback products and the stub-loop test data are flagged `synthetic: true`; check the flag.
- **Lobes born merged.** See `merged_at_start` in `tables/lifetimes.json` and `tables/lobes.json`.

## The loop

The drivers run on tosh (as `tom`) and cake (as `lila@cake`) from `~/amtflow-loop/current`, which is commit `ce8d701` with solver `63b5ab5`. Read [loop/README.md](loop/README.md) first.

```sh
proto/amtflow/loop/status.sh                       # <40 lines: runs, incomplete, hosts, ETA, disk, verdicts, alerts
ssh tom@tosh 'cd ~/amtflow-loop/current && python3 proto/amtflow/loop/loop.py stop'   # finish current runs, exit
proto/amtflow/loop/launch.sh                       # (re)start both (after a reboot too); idempotent
proto/amtflow/loop/deploy.sh                       # put HEAD on both hosts; then stop, wait, launch
```

**Next in the queue:**
1. n then p at 384, seed 1, at the refine tier; they decide whether the lifetime order holds at the finest grid;
2. the 6 fm box control for n and p at 256;
3. p_med at 256 and 384;
4. the rest of the lobes at 256;
5. seeds 3–7; Re 500 at 256; M2b, R2 and the other levels.

**Things to know before redeploying:**
- The deployed `ce8d701` is older than HEAD. HEAD adds the lobes table, `merged_at_start` and the assemblies' notes in the report; it does not change the solver or the loop's rules.
- The live report on tosh (`~/amtflow-data/report/`) is rebuilt each cycle without stream folders, so A-007 reads "unknown" there. For A-007, build by hand with `build.py assemble … --streams ~/amtflow-data/streams ~/amtflow-data/m3e/streams`, as was done for `report/night-2026-12-11/`.
