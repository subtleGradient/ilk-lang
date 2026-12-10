# amtflow: method, queue, loop and budgets

How the campaign of [PREREG.md](PREREG.md) (frozen; amendments in [PREREG-AMENDMENTS.md](PREREG-AMENDMENTS.md)) is run. The equations and initial conditions are in [GOVERNING.md](GOVERNING.md); the products in [REPORT-SHAPE.md](REPORT-SHAPE.md).

Every time and size estimate below is a guess made before the solver's throughput was measured. The loop replaces them with the numbers from `proto/amtflow/bench/throughput.py` on each host before it plans anything.

## 1. Method

**Choice.** Fourier pseudo-spectral incompressible Navier–Stokes in a periodic cube: truncated Galerkin (2/3 rule), fourth-order Runge–Kutta, viscosity integrated exactly. This is the CFD core already being built ([amtflow.ilk](../amtflow.ilk/spec.ilk)). The AMT terms of GOVERNING §2 are added on top of it: a compliance field, a variable viscosity, and at M3 a Maxwell stress.

**Why this and not the others.**

- It is the reference method for vortex reconnection and knotted vortex tubes, with published results to check against, and it has no numerical dissipation to confuse with his viscosity.
- Vortex filaments (Biot–Savart, as in our [flow.py](../clebsch/wallchart/flow/flow.py)) assume a core much thinner than the strand spacing and need an added rule to reconnect. The neutron's strands start two core radii apart. Filaments are kept only as a check of the initial induced velocity.
- Gross–Pitaevskii would fit a superfluid. His medium has a viscosity (Re_c = 2, CM l.1042) and Maxwell elasticity; only the quantised circulation is superfluid-like. GP would bring a healing length and a quantum pressure he does not have. Not run.
- A compressible solver with a free cavity surface is what his static problem (NG l.647–655) asks for. It is beyond one night and is listed as gaps I3 and I4.

**Standard references and the benchmark each supplies.**

| Use | Reference |
|---|---|
| dealiasing | Orszag 1971, J. Atmos. Sci. 28, 1074 |
| Taylor–Green Re 1600 (dissipation history; the core's gate) | Brachet et al. 1983, J. Fluid Mech. 130, 411; van Rees et al. 2011, J. Comput. Phys. 230, 2794 |
| vortex-ring speed, Gaussian core | Saffman 1970, Stud. Appl. Math. 49, 371 |
| trefoil vortex knots: untying by reconnection | Kleckner & Irvine 2013, Nat. Phys. 9, 253; Kida & Takaoka 1987, Phys. Fluids 30, 2911; Yao, Yang & Hussain 2021, J. Fluid Mech. 923, A19 |
| helicity, writhe and twist of knotted tubes; building twisted tubes | Scheeler et al. 2014, PNAS 111, 15350; Xiong & Yang 2019, Phys. Fluids 31, 047101 and 2020, J. Fluid Mech. 895, A28 |
| reconnection diagnostics | Yao & Hussain 2022, Annu. Rev. Fluid Mech. 54, 317 |
| grid convergence index | Roache 1994, J. Fluids Eng. 116, 405 |
| velocity-gradient invariants (Q, R); vortex identification | Chong, Perry & Cantwell 1990, Phys. Fluids A 2, 765; Jeong & Hussain 1995, J. Fluid Mech. 285, 69 |
| Maxwell and Oldroyd-B stress in a spectral code | Sureshkumar & Beris 1995, J. Non-Newtonian Fluid Mech. 60, 53; Fattal & Kupferman 2004, ibid. 123, 281 |
| alternatives not run | Ricca, Samuels & Barenghi 1999, J. Fluid Mech. 391, 29 (filaments); Proment, Onorato & Barenghi 2012, Phys. Rev. E 85, 036306 and Kleckner, Kauffman & Irvine 2016, Nat. Phys. 12, 650 (GP) |

The citations are from memory. A builder who takes a number from one of them checks it against the paper and records the page.

**Grid and step.** Box 4.0 fm (6.0 fm for M2a and the box control). Grids N ∈ {96, 144, 192, 256, 384, 512}; 96 is smoke only (fewer than 4 cells per σ). CFL 0.5 on the peak speed, with the 0.25 and 0.125 controls. float32 on the GPUs, float64 on CPU for the precision control.

**Instruments** (part of [task-amtflow-amt-terms](../../.tasks/task-amtflow-amt-terms.md) and [task-amtflow-loop](../../.tasks/task-amtflow-loop.md); each needs its own check before its numbers count):

| Instrument | Method | Check |
|---|---|---|
| initial conditions | GOVERNING §4–5, from the core's `blobs` | every curve integral of PREREG §8 against his printed values (the tripwire's `ic_check`) |
| core lines | from the previous sample's line: step along ω, re-centre on the \|ω\|-weighted centroid in the normal plane; reseed from λ₂ < 0 regions when a line is lost | recovers the analytic curve at t = 0 to 0.1 σ; component count and knot type right on synthetic trefoil, unknot, figure-eight and two linked rings |
| knot type | Alexander determinant from the crossings of three projections, float64 on CPU; writhe by the Gauss integral | trefoil 3, unknot 1; Wr(n) = −3.9005, Wr(p) = −3.6447 |
| pattern distances | REPORT-SHAPE §3 records `spec_E`, `sh_w2`, `hist_qr` | a rotated and shifted copy of a field gives distance below 1e-3 |
| events and causes | PREREG §4 and the mechanism table, from `diag` and `core` only | replay on the Kleckner–Irvine benchmark gives `reconnect` |
| chaos pairs | perturbation of PREREG §7.1 | D(0) matches the injected amplitude |

## 2. Stages

| Stage | Purpose | Grid, horizon | Recording tier |
|---|---|---|---|
| S0 | gates and smoke: benchmarks current, IC checks, one p and one n through the whole pipeline | 96, 5 τ0 | sweep |
| S1 | broad sweep | 144–192, T1 = 20 τ0 (10 τ0 at M1, where everything has diffused) | sweep |
| S2 | refinement of the contested | 192–256, T2 = 60 τ0 | refine |
| S3 | hero runs for the videos and the finest grid of the ladder | 384, then 512 if it fits, T2 | hero |
| S4 | survivors | 192, T3 = 200 τ0 | sweep |

## 3. Queue, in priority order

Strata are named (level, reading, amplitude). "pair" means `n`, `p`, `p_med`. Seeds are PREREG §7.5's. Counts are runs.

| # | Block | Runs | Stage | Est. cost (tosh) |
|---|---|---|---|---|
| Q0 | Gates: CFD benchmark receipts for this build; `ic_check` for every IC (CPU); smoke p and n; mirror test; the fallback's products for these runs replaced by real ones | 4 | S0 | 15 min |
| Q1 | Primary pair, (M0 Re 2000, R1, A1): pair × seeds {0, 1, 2}; chaos partners of n and p at seeds 0, 1; mirrors `n_bar`, `p_bar` | 15 | S1, N 192 | 1 h |
| Q2 | His levels on the pair, R1: M1, M1b, M2b under A1 and A2, pair × seeds {0, 1} with chaos partners of n and p at seed 0; M2a (box 6 fm, N 216) for n and p | 52 | S1, N 144, 10 τ0 | 1 h (short horizon) |
| Q3 | Numerical ladder on n and p seed 0 in the primary stratum: N 144 and 256; CFL 0.25 and 0.125; box 6 fm; float64 at N 96 on CPU; core σ/r_t 0.75 and 1.5; alternative dealias; chaos partners at N 144 and 256 | 22 | S1–S2 | 2.5 h |
| Q4 | Null swaps, primary stratum, seeds {0, 1}: `X_b`, `X_b_R`, `X_scale`, `X_M` both directions; `X_tw`, `X_oval` on the bundle core, seed 0 | 24 | S1, N 192 | 1.6 h |
| Q5 | Lobe combinations (GOVERNING §5 rows 4–13), primary stratum: seeds {0, 1} for `ddd`, `uuu` (two pitches), the five landmarks, `uud_lobe`, `udd_lobe`, `pi8`, `ring1`, `ring3`, `tref_x1`; seed 0 for the eight tilt and lag variants. The same list at M1 and M2b, seed 0 | 36 + 44 | S1 | 2.5 h + 0.6 h |
| Q6 | Refinement by the rules of §4: ensembles of 8 seeds for the pair at T2; contested cases one grid up | rule-driven | S2 | the rest of tosh's night |
| Q7 | Reading R2, (M0 Re 2000, R2, A1 and A2): pair × seeds {0, 1}, chaos partners, `X_sgn`, `X_tw` | 20 | S1 | 1.3 h |
| Q8 | Hero runs, cake: `n` then `p` seed 0 in the primary stratum at N 384; then `p_med`; then N 512 for n and p if throughput allows; then the two most contested lobe combinations; then n and p at M2b | 3–6 | S3 | cake, all night |
| Q9 | Survivors of T2 to T3 | rule-driven | S4 | if time |
| Q10 | Stretch, only when everything above is done or blocked: Re 500 stratum; R3; M3; `t25`; the physical-noise ensemble; light nuclides (²H, ³H, ³He, ⁴He from `proto/clebsch/wallchart/data/assemblies.json`) as multi-knot flows in the primary stratum | — | S1 | if time |

Q8 starts on cake as soon as Q0 passes and runs beside Q1–Q7 on tosh. If the AMT terms are late, Q2 and the M-level parts of Q5 wait and the M0 blocks go ahead: M0 needs only the CFD core.

Cost model behind the estimates: steps = T·u_max·N/(CFL·L_box) with u_max ≈ 1.1c under A1; about 0.3 s per step at 192³ and 0.7 s at 256³ on the GTX 1080, 2.5 s at 384³. So an S1 run is about 4 minutes, an S2 run at 256³ about 40 minutes, a hero run at 384³ about 3.5 hours.

## 4. The control loop

One plain Python driver per host. It calls no model. State is on disk: `queue.json`, `status.json`, the streams and the tables. A cycle:

1. **Plan.** Take the highest-priority runnable items that fit the stage's time budget; pack runs of equal N and level into one batch.
2. **Run.** Record at the item's tier. Write a heartbeat every minute.
3. **Check.** PREREG §8. A failed check aborts the run, writes a receipt under `receipts/aborts/` and marks its path (the IC, or the whole stratum if the negative control or the mirror test failed) as blocked. Nothing is retuned.
4. **Measure.** Instruments → tables (REPORT-SHAPE §4) → `verdicts.json`.
5. **Refine.** Apply the rules below; they only append queue items.
6. **Track.** Rewrite `gaps.json`, replace SYNTHETIC products whose inputs are now all real, update `index.json`.
7. **Ship.** cake pushes finished streams to tosh, verifies sha256, then prunes its copy.

**Refinement rules** (deterministic; the loop has no other way to add work):

| Trigger | Action |
|---|---|
| a p–n or swap effect between 1.5 and 6 floors | add seeds up to 8, then 16 |
| a deciding metric `not_converged`, or the verdict differs between the two finest grids | add the next grid up for both members of the pair and their chaos partners (192 → 256 on tosh; 384 from cake's hero runs) |
| a lifetime within 20 % of a class boundary (10 or 60 τ0), or seeds disagree on the class | add seeds to 8; extend the horizon one stage |
| no event by the horizon | queue for the next horizon (T1 → T2 → T3) |
| a cause `unclassified` | re-run at `refine` tier so slices and probes exist for the morning |
| chaos saturated before t_life | switch that comparison to ensemble statistics and add seeds to 8 |

**Stop rules.**

- A comparison stops being refined when its verdict is supported or rejected at grade B or better, or after three refinement rounds, or at the largest grid the host holds. Then it is "undecided" with its reason.
- A run stops at its horizon, or 5 τ0 after t_life (enough to record the aftermath), or on an abort. A blow-up (NaN, or the CFL estimate exceeded) is retried once at half the step, then aborted.
- A stratum stops when its negative control (`p_med` against `n`) or its mirror test fails; its runs so far are kept and marked.
- The loop stops at the deadline given at launch (default 10 hours), or when the queue is empty, or when disk use passes 95 % of the cap. On stopping it finishes step 4–7 once more and writes `status.json: done`.

## 5. What the loop may tune, and what it must never tune

May change, each logged with its tag:

- **numerics:** N, the step and CFL, the box, batch size, the dealias variant, the number of puffs per knot, the viscosity floor, the solvent share β and the stress diffusivity at M3, and recording cadences under disk pressure (§7).
- **his free or ambiguous parameters, only on the declared grids:** Re at M0 {500, 2000}; reading {R1, R2, R3}; amplitude {A1, A2}; M2a or M2b; core σ/r_t {0.75, 1, 1.5}; the b_u values of GOVERNING §5; vacuum or in-medium shape. A new value needs an amendment before its runs.

Must never do:

- choose any parameter, grid value, seed, horizon or threshold by its effect on whether the proton survives, the neutron dies, or the two look alike or different;
- match a target: Γ, σ or ρ are never adjusted to hit his wall speed, his energies, ħ/2 or 878 s. Those are reported as deviations (`his_numbers`);
- add a term that holds a knot in shape (a tether, a forcing, a penalty toward the initial curve), or any per-species constant. The tripwire's fail terms apply: `per_nuclide`, `restraint`, `fitted_to` ([tripwire-v0.toml](../clebsch/tripwire/tripwire-v0.toml));
- drop, stop early or re-seed a run because of how its result looks;
- let a SYNTHETIC record into a statistic.

How this is enforced: the grids are one file, `campaign.toml`, hashed at launch and written into every `run.json`. The driver refuses a parameter that is not in it. The refinement rules read only floors, convergence flags and class boundaries, never the direction of an effect.

A fitted rule is a fake rule. If a path can only be kept alive by adjusting something, it is aborted and the receipt says what it would have taken.

## 6. Hardware

| Host | Role | Limits |
|---|---|---|
| tosh (GTX 1080 8 GB, 8 cores, 31 GB RAM, 822 GB free) | Q0–Q7, Q9: many runs, batched, N ≤ 256 (384 only if one run fits in 8 GB). Instruments on 6 CPU workers. The float64 reference at N 96 on CPU. Holds all data | GPU: one batch at a time. Everything under `nice -n 10` |
| cake (M4, Metal, 10 cores, 24 GB, 68 GB free) | Q8 hero runs, one at a time, N 384–512, float32 (MPS has no float64). Its CPU runs the float64 precision control at N 96 | disk: 40 GB of streams at most, shipped to tosh each cycle |
| gold | launch and the rare check-in only, through `tools/ilk-remote`. No solver, no instrument, no browser | AGENTS.md |

If MPS lacks an operation the core needs, cake falls back to its CPU for the precision control and the ladder's N 144 runs, and tosh takes the hero runs at N 384 after Q5.

## 7. Data volume

| Tier | Per run | Runs | Total |
|---|---|---|---|
| sweep (`diag`, hists, spectra, `core`, `u_lo` 64³, `u_final`) | 0.1–0.2 GB | ~250 | 40 GB |
| refine (adds 7 slices at 0.25 τ0, `u_mid` 96³, tracers, probes, checkpoints) | ~4 GB | ~35 | 140 GB |
| hero (adds `vid` 128³ at 0.1 τ0: 25 MB × 600; slices at 0.1 τ0; checkpoints every 5 τ0) | ~35 GB | ≤ 6 | 200 GB |
| reserve | | | 20 GB |

Cap: 400 GB on tosh under `~/amtflow-data`, 40 GB on cake. Field chunks are gzip'd f16. When the projected total passes the cap the loop degrades in this order: hero slices to 0.2 τ0; checkpoints halved; `u_mid` dropped; `vid` to 0.2 τ0. It never drops `diag`, `core`, the histograms or events. Git gets only `report/` (under 20 MB) and receipts.

## 8. AI quota

The loop runs unattended. Scheduled check-ins: at most three (about +2 h, +5 h, and at the end), each by a small model reading `report/status.json` (under 4 kB) and the top of `report/gaps.md`, with a budget of about 30k tokens.

A check-in may: restart a dead driver; reorder blocks within the declared grids; write an amendment for runs not yet started; write the handoff at the end. It may not edit thresholds, exclude runs, or look at results to choose parameters.

`status.json` raises `ALERT` when: no heartbeat for 20 minutes; three aborts in a row; a benchmark receipt does not match the running build; the negative control fails; disk passes 90 % of the cap. An alert is the only reason for an unscheduled check-in.

## 9. Order of work for the builders

1. From [REPORT-SHAPE.md](REPORT-SHAPE.md): the fallback generator writes every record, table and figure file as SYNTHETIC, and the gap tracker runs on it.
2. From GOVERNING §4–5: the IC builder and `ic_check`. This needs no AMT term and unblocks Q0, Q1, Q3, Q4 and the M0 part of Q5. The builder takes a list of knots, each with its own centre and frame, so that the nuclides of Q10 need no new code.
3. Instruments of §1, each with its check.
4. The AMT terms in the order M1, M1b (a viscosity value only), M2b, M2a, then M3.
5. The driver of §4 with `campaign.toml`, a dry run of one full cycle on both hosts at N 96, then the night.

## 10. Risks

1. **His theory does not fix the flow.** Three readings, two amplitudes and three viscosities are all in his texts. At his own viscosity (Re_Γ = 4π, or 0.6 with the wall-speed bound) a vortex knot diffuses in about 0.4 τ0 and there is nothing to compare; knot dynamics exist only at M0, where Re is ours, or through the throttle and the elasticity, which carry our readings. The likely outcome is "depends on the reading", and the likely cause of any M0 difference is that his neutron starts with its strands in contact and his proton does not. The swaps and `p_med` are there to say so plainly.
2. **Resolution, chaos and immature instruments.** The core is 1.5 % of the knot's length and the neutron's throat strands are two core radii apart, so reconnection is marginally resolved below 384³. Chaos may saturate before the events. Core-line tracking through a reconnection and the knot-type test are the least proven code. M2–M3 add a variable viscosity and a Maxwell stress at Weissenberg number 7.5, which is where spectral viscoelastic codes become unstable. Expect many `not_converged` and `controls_incomplete` cells.
3. **Lifetimes cannot be compared with reality, and it is easy to over-read them.** The horizon is 2.5e-22 s; the neutron lives 878 s and decays in his theory by an activated process, not a flow instability. A neutron that unties in a run contradicts his theory and nature rather than confirming H1c. The lobe-combination lifetimes rest on shapes we extrapolated (`uuu`, `ddd`, the per-lobe rule). The preregistered wording for these cases must be used as written.
