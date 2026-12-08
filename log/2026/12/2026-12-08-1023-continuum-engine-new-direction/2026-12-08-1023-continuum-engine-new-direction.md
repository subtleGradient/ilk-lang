Source: [[proto/clebsch/README|README]]

# The continuum engine: the new direction (2026-12-08)

Lane `lane/continuum`. The user's exact words are in [[log/2026/12/2026-12-08-1023-continuum-engine-new-direction/user-words|user-words]]. This note is the assistant's final read of them: what the project is, what was corrected along the way, the rules it runs by, and the open choices. The user will choose what to build first. Nothing here is ratified.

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
2. **A champion and challengers per channel.** Each channel always keeps its least-unfit method. A challenger takes over only by beating it by more than their combined error bars. Every method stays under attack: held-out readings, precisely measured channels, cross-channel consistency, finer resolution.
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
