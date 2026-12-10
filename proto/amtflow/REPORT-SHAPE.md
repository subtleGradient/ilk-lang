# amtflow: the shape of the final report

This file fixes what the campaign must produce, before anything is run. Every product below is first generated from random data and labelled SYNTHETIC ([task-amtflow-fallback-report](../../.tasks/task-amtflow-fallback-report.md)), then replaced piece by piece. Tonight's products are data. The next session draws the figures and renders the videos from them without re-running a simulation.

Definitions, thresholds and controls are in [PREREG.md](PREREG.md) (frozen). Equations and initial conditions are in [GOVERNING.md](GOVERNING.md); the queue and budgets in [PLAN.md](PLAN.md).

## 1. Where things live

| What | Where | In git |
|---|---|---|
| Raw streams (amtstream/1 roots, one folder per run) | tosh `~/amtflow-data/streams/`, cake `~/amtflow-data/streams/` | no |
| Checkpoints (full-resolution restart fields) | the same hosts, `~/amtflow-data/ckpt/<run>/` | no |
| Cross-host index | `proto/amtflow/report/index.json` | yes |
| Summary tables | `proto/amtflow/report/tables/*.json` | yes (each under 1 MB) |
| Figure data | `proto/amtflow/report/figdata/*.json`, or `.npz` when over 200 kB | yes if under 2 MB, else on tosh with an index entry |
| Gap tracker | `proto/amtflow/report/gaps.json` and `gaps.md` | yes |
| Verdicts | `proto/amtflow/report/verdicts.json` and `verdicts.md` | yes |
| Receipts (instrument checks, aborts, exclusions) | `proto/amtflow/receipts/` | yes |

`index.json` has one entry per run: `{run, host, path, bytes, sha256_of_records_jsonl, synthetic, status, stage, tier}`. Git holds summaries only; the total under `report/` stays below 20 MB.

## 2. Run identity and metadata

Run id: `<ic>.<level>.<reading>.<amp>.N<grid>.s<seed>[.<variant>]`, for example `n.M0r2000.R1.A1.N256.s0` or `p.M2.R1.A1.N192.s3.chaos`.

`run.json` parameters, required for every run (the stream's own provenance block adds commit, upstream revision, host, device, time):

| Key | Meaning |
|---|---|
| `ic` | initial-condition id from [GOVERNING.md](GOVERNING.md) §5 (`n`, `p`, `p_med`, `ddd`, …) |
| `ic_params` | every number that built it: `b_u`, `R0_u`, `a_u`, `scale_fm`, `L_fm`, `Gamma`, `sigma_core_fm`, `core_profile`, `twist_rib`, `axial_speed`, `oval_eta`, `mirror`, per-lobe values, each with a `prov` tag |
| `level`, `nu`, `Re_Gamma`, `amt_terms` | model level and the list of active terms, each with a `prov` tag |
| `reading`, `amplitude` | R1/R2/R3, A1/A2 |
| `grid_N`, `box_fm`, `dt`, `cfl`, `dealias`, `precision` | numerics |
| `seed`, `rotation` (3 × 3), `offset_fm`, `perturb_amp`, `perturb_seed` | placement and perturbation |
| `control` | none, `chaos`, `mirror`, `swap:<name>`, `ladder:<axis>`, `noise` |
| `pair_with` | run id of its partner, for controls |
| `stage`, `tier` | S0–S3; `sweep`, `refine` or `hero` |
| `prereg_sha256`, `amendments` | the frozen file's hash and the amendment ids in force |
| `tau0_fm_c` | 0.37758 |
| `units` | length fm, speed c, time fm/c; the solver-unit factors used |

Provenance tags, as in the tripwire: `tex l.N` (with NG, CM, PP or CS), `M0k l.N`, `lean THEOREM`, `OURS: why`, `numerics: why`.

## 3. Stream records per run

Kinds are amtstream's: `field`, `slice`, `polylines`, `particles`, `scalars`, `hist`, `event`. Times are in fm/c; cadences are given in τ0. Grids are the periodic box, centred on the knot's initial centroid. "all" means every run; `refine` and `hero` add to it.

| Name | Kind | Content, units | Shape, encoding | Cadence | Runs |
|---|---|---|---|---|---|
| `diag` | scalars | E, Z, H, wmax, smax, w999, s999, eps, div_rms, umax, Gc, dmin, Wr, ncomp, adet, Vcav, as_min, sigma_core, axial_flux, centroid (3), impulse (3), ang_impulse (3) | inline float64 | 0.05 | all |
| `hist_w`, `hist_s` | hist | counts of \|ω\| (c/fm) and \|S\| (c/fm), 128 log bins over 6 decades below the initial maximum | int64 | 0.5 | all |
| `hist_qr` | hist | joint counts of (Q, R), each scaled by ⟨S:S⟩ powers, 64 × 64 | int64 | 0.5 | all |
| `spec_E` | scalars | shell-averaged energy spectrum E(k), k = 1…K | inline float64 | 0.5 | all |
| `sh_w2` | field | rotational power spectrum P_l(r) of \|ω\|², 24 shells × 13 degrees | [24, 13] f32 | 0.5 | all |
| `core` | polylines | vortex-core lines: verts (fm), attrs per vertex: arclength, \|ω\| on the line, core radius σ, tangent (3), curvature, torsion, local α_s², axial speed, lobe index | f32 | 0.25; hero 0.05 | all |
| `u_lo` | field | velocity u/c, downsampled spectrally to 64³ | [3] f16 | 1.0 | all |
| `u_final` | field | velocity at the last step, full grid | [3] f32 | once | all |
| `event` | event | `rec`, `untie`, `core_loss`, `cav_loss`, `near_miss`, `abort`, `tripwire`, with the series values at the event | inline | on occurrence | all |
| `slice_*` | slice | 7 planes (§3.1): u (3), ω (3), \|S\|, α_s², p, helicity density | [10] f16, full grid resolution | 0.25; hero 0.1 | refine, hero |
| `tracers` | particles | 4096 passive tracers (§3.2): pos (fm), attrs: u (3), \|ω\|, α_s², seed group | f32 | 0.1; hero 0.05 | refine, hero |
| `amt_probe` | particles | 72 core stations × 9 cross-section points (§3.3): pos, attrs: the AMT sample (§3.4) and ∇u (9), p | f32, derived invariants float64 in `diag` | 0.1 | refine, hero |
| `u_mid` | field | velocity, 96³ | [3] f16 | 0.5 | refine |
| `vid` | field | u/c (3), \|ω\|, \|S\|, α_s², 128³ | [6] f16 | 0.1 | hero |
| `stream_seeds` | particles | 512 streamline seed points and their integrated lines as `polylines` `stream` (§3.2) | f32 | 0.5 | hero |
| `ckpt` | (checkpoint folder, not a stream record) | full-grid u, float32, plus the extra state of M3 | [3] f32 | 10; hero 5 | refine, hero |

Quantisation: f16 fields carry amtstream's stated error bound. Any series used in a verdict (`diag`, `hist_*`, `spec_E`, `sh_w2`, `core`) is float32 or better and computed on the GPU from the unquantised field.

Strain-rate convention: \|S\| = √(2 S:S). The CFD core's `diag` column returns √(S:S); the instruments multiply by √2.

### 3.1 Slice planes

Defined once from the initial knot and fixed in the box frame (the frames follow the knot's centroid, not its rotation):

1. `slice_eq`: the plane through the centroid normal to the knot axis d̂.
2. `slice_ax0`, `slice_ax1`, `slice_ax2`: three planes containing the axis and one lobe apex each (the lobe cross-sections: they cut the outer arch of a lobe and the opposite throat).
3. `slice_th0`, `slice_th1`, `slice_th2`: three planes normal to the core line at the three throat stations (φ = 60°, 180°, 300°), 1.2 fm square.

For knots without three lobes, the same seven planes are placed at the lobe apices that exist and the remainder at equal angles about the axis.

### 3.2 Tracers and streamlines

Seed groups, fixed per run from the seed: 1024 on the core line (uniform in arc length, at r = 0.5 σ_core), 1024 on the tube surface r = σ_core, 1024 in the central aperture disc (the nozzle region on the axis), 1024 on a sphere of radius 1.5 R_max. Tracers are advected with the solver's velocity (RK4, spectral or trilinear interpolation, stated in `attrs`). Streamlines are integrated in the frozen field at their record time, 256 points each, from 512 seeds: 256 on the aperture disc and 256 on a ring around one lobe.

### 3.3 Probe stations

72 stations uniform in arc length on the current core line. At each: the centre and 8 points on the circle r = σ_core(0) in the normal plane. The station index and lobe index travel with the record so that a lobe can be followed.

### 3.4 The AMT sample

His tensor at a point is Û = S + A (PP l.203): S₀₀ = −α_s², S_ii = 1/α_s², A₀ᵢ = −α v⊥ᵢ/c, A_ij = −α t_p Ω_ij. The recorded sample is the seven numbers it is built from:

`amt7 = (α_s², v⊥x/c, v⊥y/c, v⊥z/c, Ωx, Ωy, Ωz)`, with Ω in c/fm.

The factors α and t_p (Planck time, 1.6163e-20 fm/c) are in `run.json` and are applied on reading, in float64, because A_ij is of order 1e-19 and would vanish in float16 or float32. Derived, in `diag` and at probes: I₂ − 4 = Û:Û − 4, the stress T̂ = P_c(Û − η) components, and the split into S:S and A:A. In `vid` and the slices the sample is carried by u, \|ω\| and α_s².

## 4. Summary tables (`report/tables/`)

Each is a JSON array of rows with a header block `{schema, units, prereg_sha256, generated, synthetic_fraction}`. Every row carries `stratum`, `grid_N`, `n_seeds`, `synthetic`.

| Table | One row per | Columns |
|---|---|---|
| `runs` | run | id, status (queued, running, done, aborted, excluded), stage, tier, wall_s, steps, bytes, events (t_rec, t_untie, t_core, t_cav, t_life, censored), tripwire result, receipt path |
| `ic_check` | initial condition | each of his printed values (PREREG §8), ours, deviation, tolerance, pass |
| `ladder` | (ic, stratum, metric) | values at each grid, observed order, Richardson value, GCI, converged flag; the same for the dt, box, precision and dealias axes |
| `chaos` | (ic, stratum, grid) | D(t) series summary for each distance: growth rate, saturation time, saturation level; same-kind spread of each scalar; Lyapunov estimate with its interval |
| `pn` | (stratum, grid, metric) | p value, n value, log ratio, floor, ratio to floor, fraction of window above 3 floors, Richardson effect with error bar, Hedges' g with interval |
| `swap` | (stratum, swap, direction, metric) | effect of the single factor, share of the p–n effect, floor |
| `mirror` | (ic, stratum, metric) | residual, pass |
| `lifetimes` | (ic, stratum, grid) | t_life median and interval over seeds, censored count, class, cause, cause agreement across grids |
| `lobes` | lobe combination | geometry numbers, his closure deficit, lifetime class per stratum, cause, Kendall τ for P-order |
| `his_numbers` | his stated flow quantity | his value and source, measured value per stratum, deviation (wall speed, pipe speed, swirl at r_t, circulation, H = Γ²(Wr + Tw), anapole ratio 1.3088, spin area) |
| `budget` | host | runs done, GPU hours, bytes written, bytes free |

## 5. Figure data (`report/figdata/`)

Each file holds exactly the arrays a figure needs, with axes, units and the list of source runs. No figure is drawn tonight.

| Id | Figure it will feed | Arrays |
|---|---|---|
| F1 | p and n time series, with floor bands | t; for each of E, Z, H, w999, s999, wmax, dmin, Wr, Vcav: p median, n median, 5–95 % band over seeds, floor band; per stratum |
| F2 | divergence curves | t; D_pn, D_pp′, D_nn′, D_num for each of the four distances; SCR(t); per stratum and grid |
| F3 | grid convergence | N; each primary scalar at fixed times (5, 10, 20, 40, 60 τ0); Richardson value and GCI |
| F4 | vorticity and shear distributions | bin edges; p and n histograms of \|ω\| and \|S\| at 0, 5, 10, 20, 40, 60 τ0 |
| F5 | QR diagrams | 64 × 64 joint histograms, p and n, the same times |
| F6 | spectra | k; E(k) for p and n, the same times |
| F7 | attribution | per swap: share of the effect with interval, both directions |
| F8 | lifetimes of the lobe combinations | per combination and stratum: t_life median, interval, class, cause |
| F9 | b_u sweep | b_u; t_life, time-mean w999 and s999, initial dmin/2σ, writhe; his landmark values marked |
| F10 | lobe cross-sections | pointers to `slice_ax*` and `slice_th*` records of the hero runs, with the frame times of each event |
| F11 | core lines over time | pointers to `core` records; per frame the knot type and component count |
| F12 | verdict matrix | hypothesis × stratum: verdict, grade, deciding metric |
| V1–V4 | videos | manifests: run, record names (`vid`, `slice_*`, `core`, `tracers`, `stream`), frame count, cadence, grid, value ranges for colour scales (global over the p and n runs so the two are comparable), event times. V1 p and n side by side, \|ω\| volume; V2 lobe cross-sections; V3 tracers and streamlines through the aperture; V4 a short-lived lobe combination with its cause |

## 6. Verdicts (`report/verdicts.json`)

One row per (hypothesis part, stratum): `{hypothesis: H0|H1a|H1b|H1c, stratum, verdict: supported|rejected|undecided, reason, grade: A–D, deciding_metric, statistic, value, interval, threshold, floor, grids, n_seeds, controls: {chaos, ladder, swaps, mirror, seeds, negative_control}, ours_terms, amendments, synthetic}`.

Then one overall row per hypothesis part by the rule of PREREG §2, and for H0 rejections the attribution sentence of PREREG §6. A row with `synthetic: true` is never shown as a verdict; it renders as "SYNTHETIC placeholder".

## 7. Sections of the final report

1. Question, hypotheses and the frozen preregistration (hash, amendments).
2. What was simulated: medium, levels, readings, initial conditions, with provenance counts (HIS, OURS, numerics) per stratum.
3. Instrument validation: CFD benchmarks, initial conditions against his numbers, conservation.
4. Noise floors: chaos, ladder, mirror.
5. Proton against neutron: tables `pn`, `swap`; F1–F7.
6. Lobe combinations: `lifetimes`, `lobes`; F8–F11.
7. Verdicts with confidence; F12.
8. His stated numbers against the measured flow (`his_numbers`).
9. Gaps: to reality and to the ideal (§8 below, with tonight's status).
10. Questions for Binyamin (from [GOVERNING.md](GOVERNING.md) §8).
11. Excluded and aborted runs, with receipts. Amendments. EXPLORATORY findings, kept apart.

## 8. Gap list

`gaps.json` rows: `{id, kind: reality|ideal, target, our_product, status: synthetic|partial|real|not_comparable, distance, note}`. The tracker recomputes `status` and `distance` from the tables after each loop cycle.

### 8.1 Against observations of reality

| Id | Observation | Value | Comparable tonight? | Why, and what we report |
|---|---|---|---|---|
| R1 | proton stability | τ_p > 1e34 yr | no | horizon is 200 τ0 = 2.5e-22 s. We report only "no loss of identity within T", and any untying as a failure of the model level |
| R2 | free-neutron lifetime | 878.4 ± 0.5 s | no | 7.0e26 τ0. In his theory it is an activated rate (CM l.1023: 880.5 s; M06 output: T½ = 641.7 s, so τ = 925.8 s; the two disagree). A flow run can give only the ordinal proxy of PREREG §3, and a margin: how far the neutron's peak load sits from the cavitation limit compared with the proton's |
| R3 | magnetic moments | μ_p = +2.7928, μ_n = −1.9130 μ_N | partly | his values come from a static surface integral with a per-kind sign σ_ϑ (NG l.538, l.545). We report the flow analogue, the first moment of vorticity ½∫x × ω dV along the axis, for p and n, and state that its sign cannot differ unless the sign is put in by hand |
| R4 | proton charge radius | 0.84075 fm | no | charge is a boundary condition of the exterior potential (NG l.511), not in the flow. We report rms radii of \|ω\|² and of kinetic energy as geometry, not as charge radii |
| R5 | neutron mean-square charge radius | −0.1155 fm² | no | the same; the sign needs a charge density, which the flow model lacks |
| R6 | spin ½ | ħ/2 each | partly | his spin is S = MΓ/4π (NG l.470). We report the flow's angular impulse about the axis in units of ρ_τ-free ratios (p over n) and whether it is conserved; the absolute value needs his density and the added-mass reading |
| R7 | mass difference | m_n − m_p = 1.2933 MeV | partly | his split is elastic twist and bend energy plus EM (CM l.1006–1010: +1.1832 MeV). We report the kinetic-energy ratio E_n/E_p of the initial flow and at M3 the elastic energy ratio; an absolute MeV value needs ρ_τ and is given only with the stated normalisation (half the rest mass in the exterior field, NG l.472) |
| R8 | equal baryon number, opposite parity partners | — | yes | mirror control: n̄ and p̄ behave as exact mirrors |
| R9 | short lifetimes of other light baryons (Δ: 5.6e-24 s ≈ 4.5 τ0) | Γ_Δ ≈ 117 MeV | ordinal only | the one physical lifetime that falls inside the horizon. `uuu` and `ddd` stand in for Δ⁺⁺ and Δ⁻ by our extrapolation; we report their t_life beside 4.5 τ0 and say the mapping is ours |
| R10 | charged pion | lifetime 2.6e-8 s, mass 139.57 MeV | no | 2e16 τ0. We report the 2-lobe figure-eight's t_life as a flow fact only |

### 8.2 Against the ideal state

| Id | Wish | Measured by |
|---|---|---|
| I1 | converged: every deciding metric with GCI below 5 % at three grids | fraction of verdict rows with `converged` |
| I2 | his equations only: no OURS term in the model | count of OURS tags per stratum (target 0); today M0 is wholly ours in Re, and M2–M3 carry our readings of Ma, M_s and the core |
| I3 | the cavity as a free boundary with his traction conditions (NG l.647–655), not a smooth vortex core | not done; listed with what it would need |
| I4 | compressible medium with both wave speeds c and v_s | not done at M0–M2; M3 carries v_s only |
| I5 | one unambiguous flow reading from him (R1, R2 or R3) and one viscosity | open questions Q1–Q3 in [GOVERNING.md](GOVERNING.md) |
| I6 | every initial condition from his geometry | count of ICs with OURS geometry (the per-lobe and extrapolated ones) |
| I7 | ensembles of ≥ 16 seeds on every compared pair | seeds per verdict row |
| I8 | box-independent: 1.5× box changes no deciding metric beyond the floor | `ladder` box rows |
| I9 | no SYNTHETIC record left in any product | `synthetic_fraction` per product (target 0) |
| I10 | light nuclides (²H, ³H, ³He, ⁴He) as multi-knot flows | not run tonight unless the single-nucleon queue completes; listed with its queue position |
| I11 | every product reproducible from `run.json` and the commit | re-run check of one sweep run on the other host |

## 9. SYNTHETIC rule

A record or row made from random data has `synthetic: true` at the stream level and in every table row and figure array derived from it. A product is `real` only when every input is. Mixed products report `synthetic_fraction`. The fallback generator uses the same schemas, cadences and shapes as above at reduced grid (32³ fields), so that readers, the tracker and the figure pipeline can be tested before the first real run finishes.
