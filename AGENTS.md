# Working on the continuum lane

This branch has one job: see where static charge comes from, using only
Binyamin’s continuum mechanics, by evolving asymmetric tensor samples. Start
with the [README](README.md). Everything that used to live here and doesn’t
serve that job is listed in the [tombstones](TOMBSTONES.md), with the command
that brings it back.

## Continuum: direction of derivation — Tom’s standing rule

**Binyamin’s continuum mechanics → evolution of asymmetric tensor samples → all physical fields, cavitation, particles and interactions → predictions → comparison with reality. Never reverse these arrows.**

- The tensor samples in space and time are the **only medium state**. Record only independent tensor coordinates and the minimum metadata needed to interpret the sampling. Keep run provenance and externally applied disturbances separate. No independently evolved velocity, pressure, potentials, cavity geometry, particle labels or hidden history. Derive them from the tensor where supported; leave an unresolved quantity unknown.
- Do not build familiar physics into the simulator to get familiar results. Do not infer the tensor from a conventional field solver, prescribe cavities or particles, fit particle properties, or feed expected observations into the update. Mathematical fixtures and other solvers are isolated controls, never discovery evidence.
- Reality tests the predictions. Freeze the source-based configuration and predictions before comparison. Preserve mismatches, revisit the source and implementation, revise the continuum configuration, and test again on independent observations. A match by construction is not a discovery.
- **Before work or delegation**, state what is given, what must be derived from which tensor samples, and what is reserved for comparison. If an observable becomes an input, stop and correct the design. Apply this to every restart, agent and subagent, even if older notes disagree.

## Tom’s other rules

- **Tensor-first (Tom).** Only tensor samples are medium state. Keep the recipe and boundary inputs in a separate run record. Derive all physical fields and cavity geometry from tensor samples, including spatial neighbors or time history where required. If recovery is unresolved, stop at that observable; do not add a hidden field.
- **Zero fudge factors to avoid infinities (Tom, 2026-12-12).** Never change the state or law to get past a singularity: no artificial floors, denominator offsets, caps, invented dissipation, nonfinite substitution or silent clipping. If continuation is undefined, stop, keep the last valid state and record the offending quantity, location, time, step, resolution and recipe. Report it as unresolved, never as a physical result. Resource guards may stop a run, never repair it.
- **Relativity (Tom, 2026-12-12).** For every physical claim, require explicit relativistic treatment or a derived controlled limit with a quantitative error bound for the observable.
- **Ask the documents first (Tom, 2026-12-13).** Answer questions about Binyamin’s model from what he has already written. If it’s unclear and we are about 80% sure which reading he means, draft a proposed clarification for him. Ask him directly only about a genuine ambiguity his writing can’t resolve.

## Reading Binyamin

His sources live in [repos/asymmetric-tensor](repos/asymmetric-tensor/README.md), pulled in with `tools/subtree-pull`. They are the authority on what he means; our notes are not. Before building on his work, restate the relevant argument in your own words and link the exact `.tex` lines or Lean declaration it rests on, including the premises. Give a subagent at least one such link with its task. Treat a discrepancy first as a missed definition or regime in our reading.

Two passages carry most of the current work: the lock between the diagonal and off-diagonal entries ([Preprint §3.3](repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L211-L217)) and the defect-free weak-load wave limit ([Preprint §13.1](repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873)).

## Git workflow

- Own the local Git workflow. Review, stage, and commit the changes for your task. Keep unrelated work out of the commit.
- Leave pushing to the user. Finish with local commits and report what you committed.
- Keep this branch light. Put scratch output outside Git. When something stops helping, remove it in a new commit and add a line to the [tombstones](TOMBSTONES.md). Never rewrite history.

## Markdown navigation

- When a Markdown document refers to another repo document, make the reference a Markdown link relative to the source document.
- Run `tools/markdown-links` to fix bare document paths, or `tools/markdown-links --check` to preview. See [tool usage and hook setup](tools/README.md#markdown-navigation).

## Honest labels

Never claim more than the evidence shows. Say which checks ran, on which host, and which could not run. A numerical check of our update is not a physical result.

## Where to run heavy work

**Do not run heavy work on `gold`**, the M1 Air Tom works at. Run simulations, sweeps and GPU checks on `tosh` or `cake` with `tools/ilk-remote --no-merge HOST -- CMD`. Anything heavy that must run on gold goes through `tools/gold-slot`. See the [host SOP](tools/README.md).

## Validation

From the repository root (NumPy needed; the GPU checks also need CUDA, so run them on `tosh`):

```sh
cd proto/amtflow/shatter
python3 amt_record_check.py && python3 amt_sample_check.py && python3 amt_frame_load_check.py
python3 amt_transverse_check.py && python3 amt_skew_cpu_check.py && python3 amt_random_check.py 1 2
python3 amt_free_overlap_check.py      # prints STOP at site 8, step 4: the expected result
python3 amt_gpu_check.py               # tosh only
```
