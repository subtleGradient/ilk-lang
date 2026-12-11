# amtflow: razors, the collider and replay

Drafted 2026-12-11, UNRATIFIED. Nothing here has been run. It extends [SHATTER-PLAN.md](SHATTER-PLAN.md) with the user's additions: search by slicing, a collider that does not presume what a particle looks like, and recordings that can be replayed. The axioms, axes L1–L11, scorecard, knob rule and holdout rule of that plan are unchanged. Estimates are marked.

The user's words: "we're building a simulated particle accelerator without first defining what a particle looks like … create all kinds of differently shaped cavitation patterns and smash them into each other … Somewhere in the latent space is a simple formula for a fluid that has all the properties we expect. We just need to slice away every part of the latent space that does not contain it."

## 1. The search as slicing

**The hyperblob** is every (variant, starting state): a variant is one choice on each axis L1–L11; a starting state is a shape from the zoo of §2 with its size, circulation and speed. Our universe's fluid, if it is in there, is one small region.

**A razor** is a cheap yes/no test of a variant. It asks for something any viable fluid must do. A "no" kills that variant and, through a kill rule, the region around it. Three rules from hyperslice govern them:

- **Disconfirm.** Razors only kill. A pass means "not dead yet".
- **Repeatable.** A kill has to reproduce at a second seed and a second grid before it enters the map. A pass that depends on a numerical choice is a kill of the pass, as with the face rule in [CAVITY-RESULTS.md](CAVITY-RESULTS.md).
- **Inverted.** Each razor is also run where the answer is known to be the other one (a planted control), so that a razor that cannot say "no" is caught.

**Every pass mark is written before the razor runs.** R0–R9 go into `SHATTER-PREREG.md` before it is frozen; later razors are added by amendment before their first run.

### Choosing the next razor: twenty questions, not a grid scan

Variants are held as a seeded sample of the space (2000 to start) plus kill rules.

1. For each candidate razor, estimate p, the share of surviving variants it would pass: from a paper argument, or from a pilot on 32 survivors drawn at random.
2. Its value is the information per unit cost: H(p)/c, with H(p) = −p log₂p − (1 − p) log₂(1 − p) and c the measured cost of one test. A razor near p = ½ and cheap comes first. A razor with unmet prerequisites (a ring test for a variant that holds no line) is not a candidate.
3. Run the best one on all survivors. Fit a kill rule in axis terms ("L3 = T with L4 = never is dead"), by a shallow decision tree on the axis values.
4. Check the rule on 20 fresh variants drawn from the region it claims: all must die, or the rule is narrowed.
5. Update the map and choose again.

### The map

`report/razor-map.json` and `razor-map.md`, rebuilt after every razor:

| Field | Content |
|---|---|
| razor | id, question, pass mark, preregistration or amendment that fixed it |
| tested | variants tested, grids, seeds, cost |
| killed | count, the kill rule in axis terms, the validation sample, links to the evidence runs |
| survivors | the list, always current |
| finding | `splits`, `kills nothing`, `kills everything` |

Nothing is tested twice: before a run, the driver looks the variant up in the kill rules.

**Walls.** A razor that kills nothing is a finding: every surviving fluid does that thing, so it is robust, and the razor is retired. A razor that kills everything is an **unsliceable wall**: no choice on the declared axes can do it. That points to a missing axis. It is recorded in `walls.md` as a candidate extra ingredient, with the smallest change that would let anything pass, worked out on paper, and it goes to the user: the ingredient may be outside "his formulas, slightly tweaked". The search continues past a wall with the target marked unmet, unless the wall is R1 or R4.

### The first ten razors

In the order the information rule gives from today's estimates. It will be re-ranked after each one.

| # | Razor | Stage, cost | Pass mark (draft) | What a "no" kills |
|---|---|---|---|---|
| R0 | Is there a steady state with no dissipation at all? | paper, none | a steady hollow vortex exists whose medium carries no stress wherever it shears | every L3 × L5 choice that leaves viscosity or a relaxing stress acting on the swirl: life about Γ/(4π²ν) turns at best |
| R1 | Does it hold anything? | 1D, minutes | some hollow line cavity, at some size and Γ, persists by the global test of SHATTER-PLAN §3 | variants that hold nothing. **If all die: stop** |
| R2 | Does the hold survive attack? | 1D, minutes | the same result under all three face rules, at two grids, with ±10 % on every continuous axis value | survivors that are an artefact of a numerical rule or of a fine-tuned value |
| R3 | Is the whole structure steady, or only the wall? | 1D, longer runs | the outer edge of the shattered region and the total angular momentum inside it drift no faster than the ideal-fluid floor | sheaths that erode from outside while the wall still reads full spin |
| R4 | Two sizes, one law? | 1D | an electron-sized cavity (137 c t_r) and a proton-sized one (0.075 c t_r) both persist | variants that hold one regime only. **If all die: stop** |
| R5 | Does a void without spin collapse? | 1D, seconds | collapse within twice the Rayleigh time | variants that keep spinless bubbles: a universe full of inert junk (he says they collapse, CM l.223, l.1064) |
| R6 | Does anything select a circulation or a size? | 1D | over Γ × {¼ … 4} and sizes over four decades, at least one case fails between two that persist | variants where every Γ and size persists equally. **Expected wall:** a fluid has no ħ. If it is one, record it and go on with Q1 and Z1 unmet |
| R7 | No free energy in a hard collision? | 2D, minutes | two hollow pairs head on at closing speed 0.5c: energy, momentum and circulation books close to 1 % | laws that make energy when the medium heals under load (as S and Q did, CA-2) |
| R8 | Does a closed ring hold? | axisymmetric | a toroidal void persists at two aspect ratios | variants whose shattered sheath does not fit inside a loop (the CA-5 question) |
| R9 | Is handedness held and conserved? | axisymmetric | a ring with swirl persists equally in both mirror forms; in head-on collisions net handedness is unchanged and new voids appear in opposite pairs | variants with no chiral structure (no charge or spin is then possible), and variants that do not conserve it |

From R10 on the razors come from the collider: do any debris recur (§2); do they recur in mirror pairs only; does the recurring set contain exactly two stable unknotted handed species and their mirrors.

## 2. The collider

Run on variants that survive R0–R7, at most 8 at a time, chosen by m − k, plus 2 planted variants that are known dead.

### The zoo

Shapes are added one at a time, each as different as possible from all the others, then sliced. Heads is the barer side, tails the one with more structure.

| Slice | Heads | Tails | Heads examples | Tails examples |
|---|---|---|---|---|
| circulation | none | threaded | Z01 spinless bubble; Z14 flat void sheet | Z03 hollow line |
| closure | open, reaches the boundary | closed | Z03 line; Z15 hollow jet | Z06 ring |
| count | one | several | Z06 ring | Z04 co-rotating pair; Z05 dipole; Z19 cloud of small bubbles |
| impulse | at rest | self-propelled | Z04; Z10 linked rings | Z05 dipole; Z06 ring |
| aspect | thin (R/a = 10) | fat (R/a = 1.5) | Z06 | Z07 fat ring |
| swirl | none, achiral | swirling, handed | Z06 | Z08± ring with swirl |
| linking | unlinked | linked | Z09 two coaxial rings | Z10± Hopf link; Z17 ring threaded by a line |
| knotting | unknotted | knotted | Z16 twisted unknot (his meson curve) | Z11± trefoil; Z13 (2,5) knot |
| handedness of a knot | its own mirror image | not | Z12 figure-eight knot | Z11± trefoil |
| mirror partners | same hand | opposite hands | Z08+ with Z08+ | Z08+ with Z08− |

Every shape is built at the wall speed its variant gives (c under the base law), in two sizes. Z12, a knot that is its own mirror image, and Z16, a twisted unknot, separate "knotted" from "handed" from "writhed".

### The smash

- **Speeds.** Self-propelled shapes already move fast when the wall is at c: a hollow dipole of spacing d moves at c·a/d (0.25c to 0.48c for d/a = 4 to 2.1), a fat ring at about 0.5c. Closing speeds of 0.5c to 1c need nothing added. For more, a short kick before t = 0 (a body force on the region, logged as preparation, off during the collision) takes a projectile to 0.9c and 1.2c. Nothing in a fluid forbids passing its own signal speed, so the supersonic case is run and labelled.
- **Geometry.** Head on; offset by ½ and 1 projectile widths; a miss at 2 widths as a control (both must come out unchanged). In 3D also crossed at 90°.
- **Cheapest first.** C1: 2D cross-sections (hollow vortices and dipoles; seconds to minutes each). C2: axisymmetric head-on rings, with and without swirl. C3: 3D, for offsets, links and knots.

### What comes out

At fixed times after the collision, every connected void is measured: knot type and linking; size as Γ/2πc and aspect; circulations around and along the tube; handedness (sign of helicity in its shattered region); charge as his winding number, read as that sign in whole units; energy, impulse, angular impulse; and whether it persists.

**Books.** Energy (kinetic, compression, elastic, lost to dissipation, radiated through the boundary), momentum, angular momentum, circulation, helicity or linking, and net handedness, before and after. A run whose books do not close to 1 % is void.

**Recurrence is the evidence.** Debris are clustered in dimensionless features (aspect, swirl ratio, knot type, handedness, size over c t_r). A cluster is a **candidate species** only if it appears in at least 3 collisions whose inputs come from at least 2 different zoo slices, at 2 or more speeds, with features within 5 %, at two grids, and persists. Debris seen once are noise. Species, however found and whatever their shape, are what the scorecard scores: E1 and P1 of SHATTER-PLAN read "a persistent unknotted species" and "a persistent knotted species", with the shape recorded and not required.

**Planted controls.**

| Control | Must give |
|---|---|
| a variant that holds nothing (failed R1) | no recurring debris |
| random debris of the same count fed to the clustering | the false-species rate; real species must exceed it |
| an ideal-fluid variant with a hollow pair, whose outcome is known | recovered as a species: the pipeline can say yes |
| the same collision turned relative to the grid, and mirrored | the same species, mirrored |
| a miss | both shapes unchanged |

### The first batch (C1, 2D)

Per variant (8 survivors and 2 planted): seven collisions at three closing speeds (0.5c, 0.8c, 0.96c, from d/a = 4, 2.5, 2.1), 21 runs.

1. dipole on dipole, head on (mirror-symmetric);
2. the same, offset by ½ width;
3. the same, offset by 1 width;
4. dipole on a single hollow vortex of + sense;
5. dipole on a single hollow vortex of − sense (the mirror of 4: must mirror);
6. dipole on a spinless void;
7. large dipole on small dipole (sizes 2:1), head on.

210 runs, minutes each (estimate), survey tier. It answers R7, gives the first recurrence table, and exercises every control before anything costly is built.

## 3. Replay

Every run can be re-simulated exactly from its own files and re-drawn without re-running. Storage is [amtstream](../amtstream/README.md) as it is: no format change.

| Record | Kind | Content | Survey tier | Keeper tier |
|---|---|---|---|---|
| `ckpt` | field, lossless (`raw` for float64, `f32` for float32) | the full solver state | 4 per run | 20 per run |
| `amt` | field, f16 | ρ, u (3), ω (3), α_s², shattered flag, p: with `alpha` and `t_planck` in `run.json` his tensor Û is rebuilt as in [REPORT-SHAPE.md](REPORT-SHAPE.md) §3.4 | 200 frames at half grid (3D: 100 at 128³) | 400 at full grid (3D: 300 at 128³, and full grid cropped around the voids) |
| `stress` | field, f16 | the Maxwell stress components | every 4th `amt` frame | every `amt` frame |
| `void`, `shattered` | polylines in 2D and (ρ, z): the boundary curves, with wall speed and normal speed per vertex. In 3D: `void_phi`, a field giving distance to the void surface in a cropped band | every `amt` frame | the same |
| `vortex` | polylines: vortex lines and void core lines with circulation and handedness | every `amt` frame | the same |
| `tracers` | particles with stable ids | every `amt` frame | every frame, 4× as many |
| `diag` | scalars: the books, void count, extreme values | 1000 per run | the same |
| `debris`, `replay_check`, `tripwire` | event | per-void measurements; the check below; aborts | on occurrence | the same |

A run starts as survey. It is promoted to keeper, and re-run from its first checkpoint at keeper cadence, when its debris join a candidate species or it decides a razor.

**"Replayable" is a check the runner performs before it writes the run's `end` record:**

1. `run.json` holds everything that determines the run: commit, upstream revision, variant (all axis values), shape and its numbers, seed, grid, step rule, device, precision, and the determinism settings.
2. Round trip: load the last-but-one checkpoint from disk, re-simulate to the last, compare. `exact` if the state hashes are equal (required on CPU in float64); `close` if the largest relative difference is under 1e-6 (allowed on a GPU that cannot be made deterministic); otherwise `no`.
3. `amtstream verify` passes, and every record the tier requires is present at its cadence.
4. One frame decodes from the first and the last `amt` record.

The result is the `replay_check` event. A run marked `no` cannot be a keeper or decide a razor. Any stretch is re-simulated from the nearest checkpoint before it.

**Storage budget** (estimates; tosh has 665 GB free and cake 28 GB, measured 2026-12-11; the other campaign is still writing):

| Run type | Per run | Runs | Total |
|---|---|---|---|
| 1D razor runs (float64, 3 checkpoints, 16 profiles) | 2 MB | 20 000 | 40 GB |
| 2D survey (1024², 8 fields) | 0.25 GB | 300 | 75 GB |
| 2D keeper | 2 GB | 20 | 40 GB |
| axisymmetric survey (1024 × 512) | 0.2 GB | 300 | 60 GB |
| axisymmetric keeper | 3 GB | 20 | 60 GB |
| 3D survey (256³, 3 checkpoints of 0.8 GB) | 4 GB | 15 | 60 GB |
| 3D keeper (384³, 8 checkpoints of 2.7 GB) | 35 GB | 2 | 70 GB |
| **cap** | | | **405 GB on tosh** |

cake keeps at most 10 GB: it ships each finished run to tosh, verifies the hashes and prunes. When the projection passes the cap, the runner thins in this order: survey checkpoints to first and last; `amt` cadence halved; `stress` dropped from survey runs. It never drops `diag`, events, `run.json` or the last checkpoint.

**The replay tool** is a later task: `amtstream.js` for reading, the wallchart's shared renderer (`proto/clebsch/wallchart/trefoilgl.client.js`) for tubes and lines, a time scrubber, and re-simulation of a chosen stretch on tosh from its checkpoint. What it needs from the recordings is fixed by the table above.

## 4. How this fits the order

| SHATTER-PLAN stage | Becomes |
|---|---|
| S0 paper | R0, and the pass marks of R1–R9 |
| S1 line sweep | R1–R6, chosen adaptively instead of swept. The 1D sample is the same |
| go/no-go after the sweep | stop if R1 or R4 kills everything; R6 as a wall does not stop it |
| S2 ring | R8, R9, then collider stage C2 on the survivors |
| (new, beside the building of S2's solver) | R7 and collider stage C1 in 2D |
| S3 knots | collider stage C3; knots enter as zoo shapes and as debris, not as his trefoil put in |
| S4 creation | part of the collider: smooth flows with no void are zoo entries of the "none" kind |

The knob rule and the holdout gate are unchanged. Kill rules count nothing against a variant; only axes moved off his values are knobs. Holdout targets are evaluated on candidate species at a gate, once, by the orchestrator.

**Stops.** The slicing stops when no candidate razor has value above a tenth of the best so far, or when one survivor region remains that the declared razors cannot split. Then the survivors, the map and the walls are the report.
