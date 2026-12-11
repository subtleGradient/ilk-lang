# amtflow: the solver and its instruments

How the runs of [PLAN.md](PLAN.md) are computed. The physics is in [GOVERNING.md](GOVERNING.md), the definitions and thresholds in [PREREG.md](PREREG.md), the contract in [`amtflow.ilk/spec.ilk`](../amtflow.ilk/spec.ilk). Drafted 2026-12-10, UNRATIFIED.

```sh
proto/amtflow/bench/on tosh python proto/amtflow/run.py n.M0r2000.R1.A1.N192.s0      # sync, run on tosh, stream under ~/amtflow-data
proto/amtflow/bench/on -d tosh q1 bash proto/amtflow/bench/block proto/amtflow/bench/blocks/q1-tosh.txt     # detached
proto/amtflow/bench/on tosh python proto/amtflow/bench/peek.py '~/amtflow-data/streams/n.*'                 # a quick look
python proto/amtflow/run.py --help          # run ids, variants, exit codes, the loop's contract
```

## Files

| File | What |
|---|---|
| [`ref/spec.py`](ref/spec.py) | the float64 NumPy laws: advective form, full FFTs |
| [`solver.py`](solver.py) | the torch tier: rotational form, 2/3 rule, RK4 with exact viscosity, batches, tracers |
| [`check.py`](check.py) | holds the torch tier to the spec's `\ev` lines, per device |
| [`nucleon.py`](nucleon.py) | every initial condition of GOVERNING §3–5, the swaps, his printed numbers against ours |
| [`terms.py`](terms.py) | the model levels M0, M1, M1b, M2a, M2b, M3, each term with its provenance |
| [`measure.py`](measure.py) | GPU measurements. The only place that defines \|S\| = √(2 S:S) |
| [`topo.py`](topo.py), [`cores.py`](cores.py) | core lines, knot determinant, writhe, linking, strand gap, core circulation (CPU workers) |
| [`run.py`](run.py) | one run id in, one amtstream run out: events, checks, checkpoints, status |
| [`bench/`](bench/) | benchmarks, throughput, smoke test, launcher |

## Benchmarks

Tolerances are ours and were fixed before the runs, because the sources set none.

| Benchmark | Reference | Result | Verdict |
|---|---|---|---|
| spec columns, CUDA and MPS | float64 laws | at most 8 % of the tolerance | pass |
| Taylor–Green Re 1600, 256³, tosh and cake | 512³ spectral DNS of the High-Order CFD Workshop | peak +0.5 %, 0.095 early. Energy within 2e-5 until t = 7. ε(t) off by 3.4 % in L2 (limit 2 %), all of it after t = 8, where k_max η ≈ 1.0 | **fail: under-resolved** |
| Taylor–Green Re 1600, 384³, tosh | the same | peak −0.02 %, 0.029 early; ε(t) within 0.40 % in L2 over t = 0–20; k_max η ≥ 1.49 | pass |
| vortex ring speed, thin cores, box 2π | Kelvin–Saffman, Gaussian core | −0.4 % at a/R = 0.075. Residual bracket extrapolates to −0.008 (limit 0.03) | pass |
| the same, deliberately tight box 1.5π | the same | −0.037 (limit 0.03): our image correction keeps only the dipole term. The two boxes extrapolate to +0.001 | **fail, explained** |
| vortex ring speed, fat cores (a/R 0.15–0.3) | the same | −0.126. These cores have not settled into the ring's strain when measured, and the formula is a thin-core limit | **fail: wrong regime** |
| trefoil knot, Re 2000 | Scheeler 2014 (arXiv 1404.6513), Kerr 2023 (2304.07697) | H = Wr Γ² at the start, conserved to 0.1 % early. Reconnects at t′ = 4.0 (laboratory 2.7–3.3 at Re 2e4; Kerr's simulations 3.6–6). Ends as two unlinked loops, tracked without a break from 4.8 to 9 | pass |
| his printed curve integrals (PREREG §8) | NG l.296–386 | all 27 within half a unit of his last digit plus the stated discretisation error | pass |

The first ring receipts failed because of a sign slip in our constant (0.442 for 0.558). They were re-judged from the stored speeds; `bench/ring.py` says so.

The tracker's two settings (filter 0.7 σ, threshold 0.45) were chosen on the N 192 benchmark trefoil, not on any nucleon. The independent check, N 256 with a thinner core on cake, **passes**: one trefoil until t′ = 3.8, two unlinked unknots from 4.6 to 8.0, with a stray open fragment in the last sample (`receipts/trefoil-re2000-n256-cake.json`).

## The negative control: `p_med` against `n`

Seed 1, M0 Re 2000, R1, A1, N 192 (`bench/negcontrol.py`). The `p_med`–`n` split is **1000 to 10 000 times the chaos split**, from t = 0 on. It is not a chaos effect, so against the chaos floor alone the control fails. The other two parts of PREREG's floor (grid error and mirror asymmetry) do not exist yet.

| | `n`–`p_med` | `n`–`n′` | `p`–`p′` | `n`–`p` |
|---|---|---|---|---|
| D_sh at 0, 2.5, 6.5 τ0 | 0.005, 0.015, 0.063 | ≤ 3e-5 | ≤ 6e-6 | 0.78, 0.74, 0.70 |
| D_spec, largest | 0.019 | 2e-6 | 7e-7 | 0.42 |
| E, Z, H, \|ln ratio\|, largest | 0.0064 | 1e-6 | | 0.38 |
| `dmin`, `Wr` at 4 τ0, \|ln ratio\| | 0.53, 2.5 | 1e-4 | | 0.17, 0.40 |

**Explained** (`bench/similarity.py`, `receipts/similarity-pmed-n192.json`). `p_med` is the neutron with every length and Γ times M_n/M_p = 1.00138, and at M0 such a knot is an exact copy of the neutron in scaled units. With its box scaled as well, it reproduces the neutron to 1e-7 to 1e-4 in every scalar through the untying to 7 τ0. The campaign's split is therefore two things: the 0.14 % size itself (E goes as its cube, 0.41 %), and the fixed grid and box, which move the bulk scalars by at most 0.3 %, the peak vorticity by up to 14 % late, and the core-line fragments by order one after the untying.

Whether the stratum stands is the planner's decision. Comparing `p_med` with `n` in scaled units in a scaled box would make the control the exact null PREREG meant, but it needs an amendment.

## Throughput and grid limits

| N | cells per σ (box 4 fm) | tosh ms/step | tosh GB | cake ms/step | cake GB |
|---|---|---|---|---|---|
| 96 | 2.9 (smoke only) | 11.5 | 0.07 | 33 | 1.2 |
| 144 | 4.4 | ~38 | 0.25 | ~135 | 1.4 |
| 192 | 5.8 | 88 | 0.57 | 285 | 1.8 |
| 256 | 7.8 | 202 | 1.4 | 480 | 3.6 |
| 384 | 11.6 | 693 | 4.5 | 2490 | 11.4 |

- **The 4-cell rule needs N ≥ 132 in the 4 fm box and N ≥ 198 in the 6 fm box.** 384 is the largest grid either host holds, and a hero-tier run (slices, probes, video fields, tracers) fits on tosh there; 512 would need about 11 GB on tosh and 27 GB on cake.
- tosh is 2.5 to 3.5 times faster than cake at every size. Batching gains nothing above N 96, so runs go one at a time.
- Steps per τ0 at CFL 0.5 are about 0.9 N at M0, and more once the cores stretch.
- M2 steps are limited by its explicit viscosity: about 750 per τ0 at N 144 and 1330 at N 192, each costing 2.2 times an M0 step.

## Choices a reader should know

- **Units.** The solver runs in fm, c and fm/c directly, with the box side in fm.
- **Core lines** are traced on vorticity filtered by exp(−k²(0.7σ)²/4). A reconnection leaves thin antiparallel threads, and the filter cancels them. At t = 0 the ridge sits up to 0.4 σ inside his centre line at the neutron's throats, because neighbouring Gaussian cores overlap there. PLAN asks for 0.1 σ; this is the flow's own ridge, not a tracking error.
- **`u_trk`** (80³, every 0.25 τ0) holds all the tracker uses, so the tracking can be redone from disk.
- **Core lines are traced at every 0.05 τ0**, as PREREG §5 asks, by up to six CPU workers beside the GPU. The inner loop is C ([`_trace.c`](_trace.c), compiled on first use; `python topo.py` holds it to the Python version). Runs made before 20:20 EST on 2026-12-10 have 0.25 τ0 and are smoke.
- **After a knot unties, `dmin`, `Wr` and `adet` are fragile.** A 0.14 % change of size flips which fragments count as closed lines, and with them `dmin` and `Wr` by order one (next section). Do not read a p–n effect from them there.
- **`tail`** is the share of enstrophy beyond 0.8 k_max. It is the resolution indicator at every level; k_max η means nothing where the viscosity is throttled to zero.
- **M2, M3.** The variable viscosity is explicit in time. GOVERNING suggests its mean in the integrating factor, but the two parts cancel in the inviscid core and cost 4 % of the energy loss in the first 0.4 τ0.
- **Bundle core (R2, `X_tw`, `X_oval`).** 12 outer strands, by amendment [A-004](PREREG-AMENDMENTS.md). With six strands and half-integer closure the swapped twists round to each knot's own linking number, so `X_tw` was the same initial condition as `bundle`. (An earlier version of this file blamed closure at 1/6 turn. That was wrong.) The mean profile is within 5.6 % of the Gaussian; GOVERNING asks for 5 %.
- **M3 is withheld from the loop.** Kinetic plus elastic energy closes to 1e-4. But at A1 the conformation tensor 1 + τ/μ_s loses positive definiteness from about 1 τ0 (`V_not_spd`: 4.9 fm³ at 2 τ0 on N 96, 2.1 fm³ on N 144), which the exact equations forbid. N 96 then blows up at 3.3 τ0. A2 stayed positive at every sample read up to 5 τ0 at N 96, a smoke test. A1 needs a log-conformation form (Fattal & Kupferman 2004) or more stress diffusion.
- **Chaos pairs stay on one host.** Two GPUs round differently by about as much as the 1e-6 perturbation.
