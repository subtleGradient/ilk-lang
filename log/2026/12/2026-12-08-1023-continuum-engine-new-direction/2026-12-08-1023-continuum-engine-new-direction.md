Source: [[proto/clebsch/README|README]]

# The continuum engine: the new direction (2026-12-08)

Lane `lane/continuum`. The user's exact words are in [[log/2026/12/2026-12-08-1023-continuum-engine-new-direction/user-words|user-words]]. This note is the assistant's final read of them: what the project is, what was corrected along the way, the rules it runs by, and the open choices. The user will choose what to build first. Nothing here is ratified.

**Updated later on 2026-12-08** (user's messages 28–34). See [Refinement: the overprint and the podium](#refinement-the-overprint-and-the-podium) at the end. Where it differs from the sections above, the refinement wins, and the superseded rules are marked.

## The project

**Axiom (for this project).** The universe is one continuum medium. Nuclei, chemistry, electromagnetism and gravity are to be derived from its fluid dynamics: one field read through different lenses, not separate fields, and no imported quantum mechanics. Bair-Mosheh's asymmetric metric tensor is the current candidate. It stays until invalidated; if it falls, the continuum premise does not. Testing the premise itself is a separate project of the user's.

**Priority 1.** Continuum mechanics whose predictions match reality.

**Priority 2.** The method: building things fast by default and accurate by law. That means ILK's `\law`-driven development, not whack-a-mole unit tests.

**Admitted bias.** Iteration speed beats nearly everything else. The right word for the speed wanted is **responsiveness**: low-latency, interruptible, priority-scheduled work. That means micro-tasks with priorities, cancelling work whose result is no longer needed, and an honest pending state, never a cut corner. The model is direct manipulation in UI and financial data, where cheating is never allowed, not game engines.

**Done.** Reality is the judge, through available measured data. The near-term goal is the fastest objective answer to one question: how far is this proposed state or theory from reality?

## Corrections recorded (seek invalidation; correct early)

- **The theory failed its first test.** The AMT knot engine overbinds nuclei 10–300×. Energy scales as E ∝ A^0.75, so binding grows with A forever. No value of the paper's constants ζ or γ fixed it. This is structural.
- **The axiom can't be falsified inside this project.** So the loop must be guarded by what the judge enforces: held-out readings, and a stroke price on every added term and every lens. Otherwise "one more term" fits anything and proves nothing.
- **Speed's real enemy is a cheap proxy.** The fast loop always scores against real readings. Any shortcut in the judge must be calibrated against the slow judge before it is trusted.
- **Ensembles of reality-matching fields probably can't tell theories apart.** A few hundred readings barely constrain a 3D field, so almost any theory may come close to some field in that set. Reality is the readings. "What right looks like" is readings through lenses, not hand-built fields.
- **JEPA, diffusion, GANs and 120 fps are means, not goals.** Keep each one only if it wins a contest against the alternatives.
- **Navier–Stokes is not known to be solved.** The Clay Institute page, fetched 2026-12-08, lists it as an active Millennium Problem. Nothing here depends on it.
- **Calculators versus the simulator.** Per-channel black-box calculators may cheat internally and are useful scouts. But only the single-medium simulator answers the project's question, so **cross-channel consistency is itself a judged channel**.

## The rules the loop runs by

1. **Severe testing** (Mayo, after Popper). A test is worth running in proportion to how likely it is to expose a flaw that exists. Passing an easy test earns nothing.
2. **A champion and challengers per channel.** *Superseded by the podium below: everyone indistinguishable from the best shares the win.* Each channel always keeps its least-unfit method. A challenger takes over only by beating it by more than their combined error bars. Every method stays under attack: held-out readings, precisely measured channels, cross-channel consistency, finer resolution.
3. **Spend where the learning is.** Priority is the expected change in the leaderboard per compute-second. That favours channels where contestants disagree most (query by committee), where reality is measured precisely, and where the champion's gap is largest. Channels where everyone agrees, or where reality is vague, wait at idle priority.
4. **Breadth-first progressive refinement.** Compute the whole picture at once, coarse, then refine every pixel together, like progressive image loading, not one pixel at a time. Every value carries its stated resolution and error bar. A coarse result answers a different, stated question exactly; it is never passed off as the final answer. Refinement goes in layers ordered by information per unit of compute:
   - **1-bit**: bound or not, stable or not, charge kept or not.
   - **Order**: ranks and trends.
   - **Magnitude**: values in units of measurement uncertainty.
   - **Fine structure**: excited states, moments, reactions.
5. **Channels.** One image, many channels, refined unevenly by rule 3 rather than by where results look good.
6. **A baseline ladder.** Random noise, then a null model with no physics (constant binding, radius ∝ A^⅓), then the semi-empirical mass formula as a known-good bar. A contestant's result means something only once it beats the rung below.
7. **A log of the dead.** Every invalidation is recorded with the method, the attack that killed it, and the margin. That map of what doesn't work is a main output.
8. **Responsiveness.** Priority classes:
   - **Urgent**: judging the current proposal.
   - **High**: refining it.
   - **Normal**: its variants.
   - **Idle**: broad search and overnight runs.
   
   Cancel anything superseded. Islands across tosh, cake and gold back off on shared hosts.

## Vocabulary (proposed, from statistical mechanics)

| Term | Meaning |
|---|---|
| reading | A measured fact, with value, uncertainty and source. Free of any theory. |
| macrostate | A named situation (for example ⁴He at rest), defined by its readings |
| microstate (snapshot) | One configuration of the medium's field |
| lens | Maps a microstate to a reading. Each lens is a dictionary stroke. |
| ensemble | The microstates whose readings match a macrostate (maximum entropy) |
| atlas | The macrostates with their readings, lenses and ensembles |
| judge | Scores anything against the atlas |
| calculator | A black box that produces readings |
| simulator | A white box that produces microstates from one medium |

The atlas keeps two layers apart:
- **Readings.** Theory-free and permanent. Copied by script from fetched sources and checked against a quote.
- **Representation.** Lenses and ensembles. Theory-laden and versioned.

## What exists now (lane/continuum)

- [`proto/clebsch.ilk`](../../../../proto/clebsch.ilk/spec.ilk): the AMT Clebsch-fluid relaxer, in a c99 tier on all cores and a Vulkan tier. All 14 cells pass against the float64 law on tosh (GTX 1080). gold's and cake's GPUs are not yet checked.
- [`proto/clebsch/loop.py`](../../../../proto/clebsch/loop.py): batched relaxation, scored against AME2020 and IAEA data, with strokes and a GPU code-size count. It relaxed 128 knots in 199 s on a GPU shared with another lane.
- Findings:
  - The paper's cavitation term is what keeps knots from unwinding on a lattice.
  - No ζ or γ closes the binding gap.
  - E(A) ∝ A^0.75.
- Known defects:
  - The "several separate knots" initial rule gives NaN on the GPU (its fields probably start past cavitation).
  - A = 7–8 start configurations fail.
  - `tools/animate.py` is written but has not been run.

## Candidate first work (for the user to choose)

| Candidate | Why |
|---|---|
| **The invalidation test.** Can any energy built from Û invariants, including the paper's T₀₀, give near-linear E(A), that is ~1% binding? | Largest gap, precise data, two contestants that disagree. It could change what is worth building. It runs on the current engine. |
| **The readings layer and the whole-picture judge.** Bit, order and magnitude layers; the baseline ladder; a held-out split. | The foundation every later contestant is judged by. It is theory-free and permanent. |
| **The binding-curve picture, A = 1–56,** 1-bit and order layers first | The first "whole image". It shows global trends at once. |
| **A responsiveness core.** Fused kernel, resident GPU state, a priority/cancel scheduler, warm starts. | Brings the loop from 33 s per batch toward about 1 s per iteration. |
| **Electric lens (v⊥).** | The chart of nuclides is 2D (Z, N), but the model has only A. This is the gate to chemistry. |

The assistant's recommendation is the invalidation test together with the readings layer and judge: the first is cheap and decisive, and the second is permanent.

## Refinement: the overprint and the podium

### The picture is society's overprint, and we add plates

The picture already exists. A century of measurement has printed it, and its flaws (misregistration, gaps, disagreement between sources) are as good as society has resolved so far. It is taken as it is. Our methods add **plates** to it and read the misregistration.

| Plate family | Examples | Role |
|---|---|---|
| Measured, per source and per measurement process | AME2020 masses; NUBASE half-lives; charge radii by extraction technique; ENSDF levels; NIST ASD; post-2020 papers | The picture |
| Conventional systematics | AME/NUBASE `#` estimates; ASD semi-empirical values | Established guesses, printed separately |
| Conventional models | FRDM, HFB, BSkG3 (`nuclear/cards/data/models`) | Other theories' plates. Outside the axiom, but show what a mature calculation's misregistration looks like. |
| Contestant plates | Our continuum methods and theory tweaks | What we add |
| Mask | Cells with no measurement | Where new detail could appear |

The measured layer is lane/nuclear's `nuclear/cards` (about 200k labelled readings), now on master after the squash merge. It is reused, not rebuilt.

Reading the overprint:
- **Disagreement between measured plates is the picture's own noise.** That spread is part of the error bar, and a contestant is not penalized inside it.
- **Blur, then subtract.** The reference is blurred, and projected where needed, to the contestant's resolution. The residual is read as a pyramid:
  - Large-scale residuals point at theory structure.
  - Fine scales the level cannot resolve are reported as not yet visible, never as passed.
- **The blur kernel and projection are preregistered** per resolution level. A blur chosen after seeing the plate could hide anything.
- **Shared lineage counts once.** AME combines many experiments, and models are fit to AME (the cards flag this as `exp_in_fit_base`), so plates that share a source are not independent confirmation.
- **Differential diagnosis.** Four patterns:
  - The residual moves with grid or solver refinement: a method error.
  - Two methods for the same theory disagree: a method bug.
  - Independent, converged methods agree with each other but miss reality: **a theory error, the quarry.**
  - The residual tracks one measured plate's process: a measurement or lens issue.

### The goal: derive the process that prints the ink

The goal is not to repaint society's pixels. It is a process that deposits the ink, so the print can be extended into gaps and to finer and larger scales in one picture: inside nucleons, through atoms and chemistry, out to galactic scales. Start with one overprint, the nuclear chart, to work out the bugs, then push.

- **North-star score: description length.** It is the theory's strokes plus code, plus the bits needed to encode its residuals in σ units, compared with the raw overprint.
  - A ratio well below 1 means the process was captured.
  - A ratio near 1 means a lookup table.
  - Per-ink gaps are the breakdown under that score.
- **New resolution must be earned.** A value in a masked cell counts as a prediction only when it is:
  - converged across resolution levels;
  - reproduced by an independent method;
  - calibrated on neighbouring measured cells;
  - and, where possible, confirmed by data that arrived later (the post-2020 plate).

  The honest metric is **trusted new cells**, not grid resolution. "A thousandfold" is the aim, not a deliverable.
- **Scales: one theory, a zoom stack of tiles.** This works like map software:
  - Each level's constants are measured from the level below.
  - Neighbouring levels must register where they overlap.
  - From nucleus to supercluster is about 39 orders of magnitude, which no single grid spans.

### Memorization is the antithesis of the project: the pike

The project wants an evolutionary explosion of methods, but anything that approaches memorizing is unfit, killed at once, and tombstoned in public. Memorizing brings lies into the record: it is not an alternative technique but the opposite of this project. Every contestant faces these automatically:

| Test | Catches |
|---|---|
| Growth test (fit on 10% → 80% of cells; strokes and constants must stay flat) | Model size that grows with the data |
| Random-label test (shuffled readings must not fit nearly as well) | Capacity to memorize |
| Train vs held-out gap | Overfitting |
| Leak canary (perturb held-out readings; predictions must not move) | Reading answers |
| Sandbox (measured plates unreadable except a declared calibration subset) | Direct access to answers |
| Identity lint (no branching on Z, N or card ID; no per-cell constants) | Special cases |

Legitimate calibration means a few global constants, each priced as a stroke and fitted on the training split only. A per-cell constant, or a constant count that grows with the data, is memorization by definition.

**The pike** is a `kills/` registry. It is permanent and never deleted. Each record holds:
- the contestant and its code hash;
- the killing test, with its evidence;
- the rule broken and the date;
- a behaviour signature, so a resurrected copy is flagged on arrival.

The registry judges behaviour, not intent. An accidental leak is tombstoned like a deliberate one, and the record says what happened.

### Selection bias is not memorization (corrected after the user's challenge)

The assistant first claimed that "the population memorizes" and that the winner fits "by luck". The user objected: every way of searching the space of solutions is equally valid, and "luck" smuggles in a bias about search methods. Both phrasings are retracted. The real effect is **selection bias**, the winner's curse:
- A best-of-many score on the same noisy data overstates the winner, whatever search produced the candidates. Example: of 1,000 equally good candidates, the best observed score sits about 3σ above its true quality.
- It is a property of the measurement, not a defect in any candidate, so it earns no tombstone.

The fix is method-neutral: **re-score on a lockbox that selection never saw** (plus the post-2020 plate), and log every lockbox look. The proposed "selection costs log₂ V bits" penalty is **dropped**. How large the effect is on our data is an empirical question: run 1,000 random variants and compare the top scorer's training gap with its lockbox gap.

### The podium replaces the champion

The model confidence set (Hansen, Lunde and Nason 2011; Breiman's Rashomon effect) is the method: everyone not reliably worse than the best shares the podium. It is a marathon, not a winner-take-all race.

| Outcome | Rule |
|---|---|
| **Finish: on the podium** | Indistinguishable from the best on held-out data, within a band computed in advance from the error bars (measurement σ, spread between measured plates, resolution level). No ranking by accuracy inside it. |
| **Wrong destination: loses** | Worse than the podium beyond the error bars. Invalidated and logged, not shamed. |
| **Cheating: the pike** | Memorization, leaks, special cases |

Inside the podium, speed and elegance **steer effort, they do not crown a truth**:
- **Speed** gets the larger share of refinement compute.
- **Elegance** (strokes, description length) serves as the Occam prior: a better bet, not proven.
- **Disagreement** is the most valuable output. These are the unmeasured cells where podium members split, ranked by how cheaply new inks or measurements would separate them.

The podium narrows only honestly: through more inks (cross-channel registration is the strongest tie-breaker), better precision, and new data. Podium members with the same behaviour signature are grouped under one representative, and anything that behaves differently is kept.

### Multiple methods for the same job, on purpose

Doing the same thing twice in two ways is deliberate:
- Side-by-side pictures are faster to judge.
- Disagreement between independent implementations is differential testing, the same reason ILK checks c99 against Vulkan.
- A method 10× faster but slightly less accurate stays alive. Both get challengers: an accuracy attempt on the fast one and a speed attempt on the accurate one. The golf dimensions are gap, speed, complexity, coverage and registration.

### The inks (spot channels) on the card grid

The canvas holds:
- the chart of nuclides, with excited states;
- atoms and ions;
- molecules, later;
- law panels and cosmology panels.

Each ink refines through the bit, order, magnitude and fine layers.

| Family | Inks |
|---|---|
| Nuclear | N1 existence, N2 binding, N3 separation energies, N4 reaction Q-values, N5 charge radius, N6 J^π, N7 moments, N8 lifetimes and branches, N9 excitations, N10 mirror splitting |
| Particles | P1 particle mass ratios, radii, moments, lifetimes |
| Atomic | A1 ionization, A2 spectra, A3 configurations, A4 isotope shifts and hyperfine |
| Chemistry | C1 molecular geometry, C2 thermochemistry |
| Laws | L1 electric law, L2 gravity law, L3 light |
| Cosmology | K1 cosmology |
| Overprint | X1 registration: every ink from the same microstates (simulator only) |

The current engine prints only N1 and N2, for A ≤ 6, on an A axis. Everything else is honestly blank, and coverage counts.

### v0, the first print run

Scope: the nuclear-chart overprint with inks N1–N3, every measured plate separated by source, the model plates as reference, and today's AMT engine plus the T₀₀ variant as the first contestant plates.

Done for v0 means **the pattern works end to end**, not that the theory is right:
1. The reference overprint renders with plates, tension map, lineage and mask.
2. Contestant plates register onto it through the preregistered blur and projection.
3. The residual pyramid and differential diagnosis label each discrepancy as theory, method or measurement.
4. Description length and trusted new cells are computed per contestant.
5. Adding or swapping a contestant needs no change to the picture code.

The anti-memorization gate and the podium judge must exist before anything scores on the leaderboard. The picture can render before they do.

### Draft blocker graph (not yet written to `.tasks/`)

**High tasks.** Each waits on the tasks listed after its colon.
- `task-continuum-picture`: `-reference-plates`, `-tension-map`, `-blur-pyramid`, `-residual-diagnosis`, `-prediction-trust`
- `task-continuum-loop`: `-picture`, `-anti-memorization`, `-judge`, `-contestants`, `-scheduler`
- `task-continuum-amt-binding`: its first low, `-linear-ea-test`, is ready now on the current engine
- `task-continuum-method` (priority 2: fast by default, accurate by law): `-responsive-core`, `-hotspot-tiers`

**Medium tasks and their lows:**
- `task-continuum-anti-memorization`: `-growth-test`, `-random-label-test`, `-leak-canary`, `-sandbox`, `-identity-lint`, `-lockbox`, `-tombstones`
- `task-continuum-judge`: `-layer-scoring`, `-baseline-ladder`, `-podium-set`, `-disagreement-map`, `-description-length`, `-selection-bias-measure`
- `task-continuum-inks`: `-ink-registry`, `-heldout-split`, `-cards-adapter`
- `task-continuum-contestants`: `-adapter-clebsch`, `-t00-energy`, `-ui-grammar`
- `task-continuum-scheduler`: `-micro-tasks` (priority classes, cancellation), `-islands`

### Once there are winners: black boxes, hyperslicing, novelty (user's message 35)

**One contract for every contestant**, regardless of theory, process or method:
- **Inputs:** the requested cells, inks and resolution level; the training readings; a compute budget.
- **Outputs:** values with error bars, the compute actually spent, and optionally microstates.

Training data must be an **input** to the contract, never baked into the contestant. The black-box memorization tests all work by varying the inputs and watching the outputs: the growth test, shuffled labels and the leak canary. A contestant that can't be fed its training set can't be tested, so it can't enter.

**Hyperslicing the podium.** Slice the winners along dimensions they were not selected on:
- method family;
- speed;
- strokes;
- extrapolation behaviour;
- the unmeasured cells they disagree on.

The `hyperslice` skill does this. Empty cells of that grid are where a third, different winner could come from.

**Novelty: keep the race open.** Quality-diversity search (Lehman and Stanley's novelty search; MAP-Elites) and the `coronagraph` skill handle generating ideas. Explorers get a **fixed share of compute that the leaders cannot take**, so the race cannot quietly close. Novelty is measured by **behaviour**, not code: different predictions on unmeasured cells, or a different mechanism visible in the outputs. A renamed winner is not *scientifically* novel, but it can be novel as an implementation; see "Two kinds of novelty" below. A newcomer still has to finish the race to be a winner; being new earns compute, not a podium place.

**Decision (asked 2026-12-08; resolved by message 36, see "A fair fight" below).** Black-box judging cannot tell whether a contestant uses the continuum. A conventional table, or a curve fit that passes every memorization test, could reach a per-ink podium. Proposed resolution:
- **Per-ink podiums stay method-blind**, so black boxes compete openly as scouts and targets.
- ~~**The project's podium also requires X1 registration**: every ink printed from the same microstates of one medium, which only a continuum simulator can do.~~ **Withdrawn as a rigged rule.** Only a continuum simulator could meet it.

### A fair fight (user's message 36)

Other theories are real contestants on the same podium: status-quo quantum mechanics (nuclear density functionals, chiral effective field theory, ab initio methods), string-inspired models, and empirical formulas. The user prefers the continuum and wants it to win, which is exactly why the game must not be rigged. A rigged win loses by default. **An honest defeat is educational. A dishonest win is worse than useless; it is harmful to society.** Everything is done in public.

Rules:
1. **One podium per ink, method-blind.** All contestants face the same contract and the same tests.
2. **A method-neutral consistency rule replaces X1.** A contestant is one frozen configuration (one set of constants, one codebase) answering every ink it claims. A different model per ink is allowed, but description length is charged for every component, so a patchwork pays for its seams. No theory family is named in the rule. The X1 ink stays as a diagnostic, not as an entry requirement.
3. **Precomputed tables compete fairly.** FRDM, BSkG3 and the like were fitted to AME and cannot take training data as input. They are scored only on measurements published after their fit (the post-2020 plate and the lockbox), and their fitted parameters are priced as strokes.
4. **The judge is frozen before the favourite plays.** Blur kernels, the podium band, the lockbox and scoring are preregistered and versioned. Any change to the judge is re-run for every contestant.
5. **Every attempt is public**, the favourite's failures included: the log, the graveyard. Favouritism usually shows up as invisible retries.
6. **Equal scrutiny.** Bugs are fixed and checks run for every contestant, not only one family.
7. **Defeat is defined before the game.** Open, for the user to set. A proposed shape:
   - progress is compared per unit of effort (compute, strokes, calendar time), because the established theories have decades of head start;
   - **bronze is a real result**: continuum on the podium for at least one ink, on the lockbox, counts as a serious contender;
   - **explicit defeat**: if, after a budget the user sets, continuum's best description length on the lockbox is still worse than a stated conventional baseline, that is declared and published as an honest defeat of the current formulation, and the continuum premise goes back to theory work.

### Two kinds of novelty (user's message 37)

The assistant had said that a renamed copy of a winner is not novel. The user corrected this: implementation variants are valid and important novelty along their own hyperslice dimensions. Novelty comes in two kinds, kept on separate axes of the archive.

| Axis | Novelty means | Lives there |
|---|---|---|
| **What it predicts** (science) | A different mechanism, or different predictions on unmeasured cells | Podium membership, disagreement maps. Implementations of one theory agreeing count as **one** vote (lineage rule). |
| **How it computes** (implementation) | The same behaviour by a different route: Rust, C++, Zig, assembly, GPU, NPU, a different algorithm | A Pareto front over speed, cost, energy, code size, hardware reach and ease of change |

This is ILK's own model. A contestant's science is a **column** with one `\law`; its implementations are **tiers**, each checked against that law and judged on its budget. Implementation variety therefore gives two things for free:
- **Differential testing:** implementations must agree, and any disagreement is a bug.
- **A speed race** inside a winner that never changes its podium status.
