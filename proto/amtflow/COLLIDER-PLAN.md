# amtflow: razors, the collider and what we keep

**Historical plan.** The [accelerator handoff](ACCELERATOR.md) supersedes the launch and collision order below. In particular, G5 supplies sliding layers; it cannot establish first slip. A box boost needs independent preparation and frame checks. [Source hold](../../.tasks/task-source-reset.md).

**2026-12-12 starting-state correction (supersedes §1–2 where inconsistent).** For the current collider question every run starts at uniform stable rest under reference pressure with zero tensor strain, zero stress memory and no defects. Excite it with reproducible random disturbances, then let it evolve freely. No supplied cavity even for selecting launches, no prestretch, no implanted vortex. Record rate crossing, actual change of material response, fracture, open volume, attempted closure, circulation and subsequent survival separately. A planted-wall probe cannot serve as a stage of this experiment. See [first random loading test](RANDOM-LOAD.md).

Drafted 2026-12-11, UNRATIFIED; rewritten the same day after the user's corrections. Nothing here has been run. It extends [SHATTER-PLAN.md](SHATTER-PLAN.md): the axioms, axes L1–L11, scorecard, knob rule and holdout rule there stand. Where the two differ on order or on what counts as evidence, this file wins. Estimates are marked.

The user's rules, in their words:

- "We want all of the zoo of cavitation patterns to fall out of the fluid formula and collisions naturally, without pre-programming any expected shapes or patterns."
- "We need to tweak the properties and behaviour or rules for the fluid and the simulation engine until the patterns we're looking for begin to happen, or we run out of time and energy without finding anything."
- "If we record every single run we'll run out of space. So compress or optimize them, and at some point throw away the ones that are least educational."
- "At any given point, the time and energy we expend should maximize the rate of learning per wall-clock minute."

## 1. No planted shapes

Two kinds of run, never mixed:

| | Evidence run | Check run |
|---|---|---|
| Starts from | a generic flow of §2: no void, no ring, no knot, no particle-like structure | anything, including a planted hollow vortex, ring, trefoil or one of his knots |
| Label | `evidence` | `planted` |
| May | kill a variant, support a species, score a target | check an instrument against a known answer; give the scheduler a prior |
| May not | — | enter the razor map as a kill, count toward recurrence, or score any target |

The label is in `run.json` and every table row, and the map builder refuses `planted` rows, as it refuses SYNTHETIC ones. The 1D line runs of SHATTER-PLAN (a hollow vortex handed to the medium) are therefore **probes**: they order the queue and test the detector, and decide nothing.

**The only knobs** are the fluid's laws (L1–L11) and the engine's numerics (N axes: grid, reconstruction and limiter, the density floor of a void, the step rule, each with a declared range). A result that needs one particular value on an N axis is `engine-dependent`: reported, never a species, never at a gate. Initial conditions are not knobs: they are the declared ensemble below, never tuned toward a target.

**Genericity is checked, not asserted.** At t = 0 the structure detector must find nothing in an evidence run: no void, no closed vortex tube above the ensemble's own noise level, and in 3D no vortex line that is knotted or linked beyond the count expected for a random field of that spectrum.

## 2. The generic ensemble

Fixed in the preregistration before any evidence run. A cell is (family, Mach number, scale, symmetry class); a run is a cell plus a seed.

| Family | Initial flow | Parameters |
|---|---|---|
| G1 random swirl | smooth solenoidal field, random phases, spectrum E(k) ∝ k⁴ exp(−2k²/k₀²), zero net momentum | in 3D: helical content 0, or +1 and −1 in equal halves of the box (zero net) |
| G2 random compression | the same spectrum as a potential flow; and half-and-half with G1 | |
| G3 colliding jets | two opposed jets of Gaussian profile, head on or offset by ½ or 1 width | noise 1e-3 |
| G4 impact | two slabs of medium meeting at ±M, interface perturbed by noise | |
| G5 shear layer | tanh profile with speed difference M·c, noise 1e-3 (his Tresca roll-up, CM l.169–189, without the vortex put in) | |
| G6 pressure pulse | a Gaussian over- or under-pressure, ΔP/P_c ∈ {±0.3, ±1, ±3}; planar, cylindrical, spherical; and two pulses crossing | |
| G7 starting jet | an impulsive jet into still medium | stroke over width ∈ {2, 4, 8} |
| G8 long decay | G1 or G2 run on until nothing more happens | |

- **Mach number** M = rms or closing speed over c: 0.1, 0.3, 0.6, 0.9, 1.2. Shocks and compressibility are in; nothing in a fluid forbids exceeding its own signal speed, so 1.2 is run and labelled.
- **Scale** of the flow over the medium's own length c t_r: 0.01, 0.1, 1, 10, 100. This is how one law is tested in both the proton's regime and the electron's.
- **Symmetry class**, labelled: 2D planar; axisymmetric (jets, pulses and impacts on an axis); 3D.
- **Seeds** come in blocks of 8, logged in a seed ledger. Block 0 is for development. A law tweak adopted because a wanted pattern appeared is **re-judged on the next unused block**, which it has never seen; the tweak stands only if the pattern recurs there. Holdout blocks are drawn at gates only.

A new family needs an amendment and must pass the genericity check.

## 3. The collider: what the medium makes, and what that makes

Nothing is seeded. Structures are whatever the detector finds in evidence runs after the medium has been pushed past its breaking point.

**Detection** (instrument; its known-answer tests use `planted` runs): every connected void, the shattered region around it, vortex lines and tubes. Per structure: genus, knot type and linking; size as Γ/2πc over c t_r, and aspect; circulations around and along; handedness (sign of helicity in its shattered region); charge as his winding number, read as that sign in whole units; energy, impulse, angular impulse; birth, death, merger and split times.

**Collisions**, cheapest first:

1. **Natural.** In G1, G2 and G8 the structures the medium made meet by themselves. Collisions are mined from the event log at no extra cost.
2. **Flow on flow.** G3, G4 and G6 are collisions of generic flows at up to M = 1.2.
3. **Box on box.** Two stored states that each hold emergent structures are set side by side and given opposite uniform velocities, as two slabs in G4. Nothing is cut out or placed; the provenance names both source runs. This is the accelerator: closing speeds from 0.2c to 1.2c, head on and offset.

Order: 2D planar (minutes per run, estimate), then axisymmetric, then 3D.

**Books.** Energy (kinetic, compression, elastic, dissipated, radiated through the boundary), momentum, angular momentum, circulation, helicity, net handedness, before and after. A run whose books do not close to 1 % is void.

**Recurrence is the evidence.** Structures and debris are clustered in dimensionless features. A cluster is a **candidate species** only if it appears in at least 3 evidence runs from at least 2 families, at 2 or more Mach numbers, in 2 seed blocks, at two grids and two settings of each N axis, with features within 5 %, and persists by the global test of SHATTER-PLAN §3. Things seen once are noise. The scorecard is scored on species only; E1 and P1 read "a persistent unknotted species" and "a persistent knotted species".

**The observed zoo.** The catalogue of species is sliced after the fact, hyperslice-jr fashion (spinning or not, closed or open, handed or not, knotted or not, one scale or the other), and its empty cells are listed: each is a prediction of what the ensemble should be able to make, or a wall.

**Planted controls of the pipeline** (labelled `planted`, never evidence): a ring and a trefoil must be classified as such; random debris fed to the clustering gives the false-species rate; a variant that never breaks must yield no species; the same run turned on the grid and mirrored must yield the same species, mirrored.

## 4. Razors on evidence

Rules as before: razors only kill; a kill must reproduce at a second seed block and a second grid; every pass mark is written before the razor runs (the first ten in [`SHATTER-PREREG.md`](SHATTER-PREREG.md), later ones by amendment). The map (`report/razor-map.json`, `.md`) records per razor the pass mark, the variants tested, the kill rule in axis terms, its validation sample of 20 fresh variants, the evidence runs and the current survivors. A razor that kills nothing is retired as a finding. One that kills everything is an **unsliceable wall**: it goes to `walls.md` as a candidate missing ingredient, with the smallest change that would let anything pass, and to the user.

| # | Razor, on the generic ensemble | Stage | A "no" kills |
|---|---|---|---|
| E1 | Does the medium break at all, anywhere in the ensemble, without the run blowing up? | 2D | variants that never open a void up to M = 1.2, and variants that break everywhere. **All dead: stop** |
| E2 | Do the books close through breaking and healing? | 2D | laws that make energy |
| E3 | Does any void outlive the flow that made it? | 2D | variants where every void closes within a few Rayleigh times. **All dead: stop** |
| E4 | Are the survivors the spinning ones? | 2D | variants that keep spinless voids (inert junk), or keep nothing with spin |
| E5 | Do the survivors come in kinds? A histogram of Γ and size with gaps, the same across families | 2D | variants whose survivors form a continuum. **Expected wall:** a fluid has no ħ |
| E6 | Is net handedness conserved, with new structures born in opposite pairs? | 2D | variants that do not conserve it |
| E7 | Two scales, one law: do structures persist both far below and far above c t_r? | 2D | variants that hold one regime only |
| E8 | Do closed voids form and persist? | axisymmetric, 3D | variants that make only open lines |
| E9 | Do handed closed structures form in both hands and persist equally? | 3D | variants with no chiral species: no charge or spin is possible |
| E10 | Do box-on-box collisions give recurring debris, in mirror pairs? | 2D up | variants whose species do not survive or recur under impact |

The paper bound R0 and the planted 1D probes R1–R6 of the earlier draft remain as priors for the scheduler.

## 5. The scheduler: learning per wall-clock minute

The loop always runs the candidate with the highest expected information per minute of the host that is free.

**The belief, kept cheaply.** For each razor, a logistic model of p(pass) on the one-hot axis values, the ensemble cell, and the outcomes of probes and coarser runs of the same variant. It is refitted after every run, in milliseconds, on the sampled variants (2000 to start, more drawn as regions empty).

**A candidate** is (variant, cell, seed, stage, grid). Its value is

    H(p̂) × n / ĉ

- H(p̂) = −p̂ log₂p̂ − (1 − p̂) log₂(1 − p̂): how uncertain its razor's outcome is;
- n: how many undecided sampled variants lie within one axis change of it, so one result informs a region;
- ĉ: expected minutes on that host, from a table by stage, grid and Mach number that is updated with measured times, and including the chance of an early stop.

**Cheap first, by construction.** The cheapest stage that can answer a razor is the only one offered for it. A coarse grid is a probe for the fine one. A run stops the moment its razor is decided (no void by the time the flow has decayed below the breaking level; every void gone).

**Honest about its own model.** One tenth of each host's time goes to candidates drawn uniformly at random, including variants the model or a probe calls dead. They measure the model's calibration. If outcomes predicted at 95 % are wrong more than 15 % of the time, the random share doubles until it recovers. A planted probe that mispredicts evidence is dropped as a prior.

**Both hosts full.** One queue on tosh, with claims as in the existing loop. Each host takes the best candidate it can run: tosh one GPU job and six CPU jobs; cake one GPU job, eight CPU jobs, float64 references. Analysis and detection run on spare cores. If the best candidates wait on a solver not yet built, hosts take confirmations (second grid, second seed block) and random candidates. Nothing heavy on gold.

**The rate.** Learning is measured as the fall in the map's entropy (the summed H(p̂) over razors and sampled variants) per wall-clock minute, with new outcome classes per hour beside it, over a window of 2 hours or 200 runs.

**Diminishing returns.** When the rate falls below a fifth of its running peak, or 300 runs in a row change no kill rule and add no outcome class, the loop changes axis, in this order:

1. move the survivors up a stage (2D, axisymmetric, 3D);
2. widen a declared range, or open the next N axis, by amendment;
3. take up a wall's candidate ingredient, if the user has allowed it;
4. stop, and report the map, the walls and the survivors.

A total budget in host-days is set at launch; reaching it is also a stop.

## 6. What we keep

**Every run is a recipe first.** `run.json` holds the commit, upstream revision, variant, cell, seed, generator and solver versions, numerics, device and precision, and its own sha256. A **determinism check** on each build and host re-runs one short recipe twice: `exact` (equal state hashes; required on CPU in float64) or `close` (GPU: largest relative difference under 1e-6, and the same event log). A discarded run can therefore be regenerated; a host that is only `close` regenerates the same events, not the same bits.

| Tier | Kept for | Content | Size (estimates) |
|---|---|---|---|
| T0 recipe | every run, for good | recipe; `diag` scalars and books; event log (births, deaths, mergers, collisions, stops); the detected-structure table | 0.2 MB |
| T1 summary | most runs | downsampled fields in q16 (ρ, speed, vorticity, α_s², shattered flag) at 128² or 64³, up to 64 frames; void and shattered-region boundaries (curves as `polylines`; 3D surfaces as meshes); vortex lines; tracers | 2D 5 MB; 3D 40 MB |
| T2 replayable | runs flagged by the rule below | lossless checkpoints from which any stretch re-simulates; full-grid `amt` fields (from which his tensor is rebuilt, [REPORT-SHAPE.md](REPORT-SHAPE.md) §3.4) and the Maxwell stress at full cadence | 2D 2 GB; axisymmetric 3 GB; 3D 35 GB |

Storage is [amtstream](../amtstream/README.md). 3D surfaces need one small addition to it, a `mesh` kind (vertices, faces, per-vertex attributes); until then a cropped distance field stands in. T2 is not saved speculatively: a flagged run is regenerated from its recipe at T2.

**Flagged for T2** if any holds: it contains a structure of a class with fewer than 3 T2 examples; it is cited by a kill rule (two per rule: a kill and the nearest survivor); it is gate evidence or on a holdout seed block; it holds a collision of emergent structures whose debris are of a new or recurring class (at most 5 per class pair); its books fail without explanation (at most 20, for debugging).

**Least educational** is ranked by surprise per gigabyte: −log₂ of the probability the scheduler's model gave the run's outcome before it ran, divided by its size. Lowest goes first, T2 to T1 and T1 to T0, when a tier passes 85 % of its cap. In practice that means: outcomes the model already knew; runs dead early beyond the first few per kill rule; and runs with a stored neighbour of the same outcome class one axis change away in the same cell.

**Never evicted:** the only stored example of an outcome class at its tier; evidence cited by a razor or a gate; runs on fresh or holdout seed blocks used for a judgement; the current build's control runs. T0 is never evicted. Every eviction is logged with the recipe hash.

**Budgets** (tosh about 740 GB free by the orchestrator's figure, 665 GB by ours this afternoon; cake 28–40 GB):

| Tier | tosh | cake |
|---|---|---|
| T0 | 20 GB (100 000 runs) | shipped |
| T1 | 130 GB (about 20 000 runs in 2D, 800 in 3D) | 5 GB working |
| T2 | 250 GB (about 40 in 2D, 20 axisymmetric, 3 in 3D) | 5 GB working |
| **cap** | **400 GB** | **10 GB** |

cake ships each finished run to tosh, verifies the hashes and prunes.

**The replay tool** is a later task: `amtstream.js` for reading, the wallchart's shared renderer (`proto/clebsch/wallchart/trefoilgl.client.js`) for tubes, lines and meshes, a time scrubber, and regeneration of a chosen stretch on tosh from its recipe or checkpoint.

## 7. How this fits the order

| SHATTER-PLAN | Now |
|---|---|
| S0 paper | a prior, and the pass marks of E1–E10 |
| S1 line sweep | planted probes for the scheduler and the instruments; decides nothing |
| go/no-go after the sweep | stop if E1 or E3 kills everything; E5 as a wall does not stop it |
| S2 ring, S3 knots | rings and knots are not put in. E8 and E9 ask whether the medium makes them. The planted versions check the detector |
| S4 creation | this is now the main line: §2–§4 above |

The knob rule and the holdout gate are unchanged, with the fresh-seed rule of §2 added. Kill rules are not knobs; axes moved off his values are.
