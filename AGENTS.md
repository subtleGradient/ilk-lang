# Working on ILK

## Continuum: direction of derivation — Tom’s standing rule

**Binyamin’s continuum mechanics → evolution of asymmetric tensor samples → all physical fields, cavitation, particles and interactions → predictions → comparison with reality. Never reverse these arrows.**

- The tensor samples in space and time are the **only medium state**. Record only independent tensor coordinates and the minimum metadata needed to interpret the sampling. Keep run provenance and externally applied disturbances separate. No independently evolved velocity, pressure, potentials, cavity geometry, particle labels or hidden history. Derive them from the tensor where supported; leave an unresolved quantity unknown.
- Do not build familiar physics into the simulator to get familiar results. Do not infer the tensor from a conventional field solver, prescribe cavities or particles, fit particle properties, or feed expected observations into the update. Mathematical fixtures and other solvers are isolated controls, never discovery evidence.
- Reality tests the predictions. Freeze the source-based configuration and predictions before comparison. Preserve mismatches, revisit the source and implementation, revise the continuum configuration, and test again on independent observations. A match by construction is not a discovery.
- **Before work or delegation**, state what is given, what must be derived from which tensor samples, and what is reserved for comparison. If an observable becomes an input, stop and correct the design. Apply this to every restart, agent and subagent, even if older notes disagree. [Stewardship](proto/amtflow/sources/wiki/STEWARDSHIP.md).

## ILK tooling

The tool lives in `ilk/` (`ilk/ilk.py` is the CLI and documents the format; `flake.nix` packages it). The packages live under `proto/`. `proto/mayaz.ilk/spec.ilk` is the Mayaz contract. `proto/common.ilk` holds the columns and tier code that more than one package uses. Read the relevant README under `proto/mayaz.ilk/impl/` before changing a native tier.

## Continuum research

**Accelerator stewardship.** When Tom asks you to take over, follow the
[single restart entrypoint](proto/amtflow/sources/wiki/STEWARDSHIP.md).
His [December 13 restart](.tasks/task-source-release.md) authorizes
source-based accelerator engineering and diagnostics alongside reconciliation.
Earlier research lines remain paused. Start with the [source gate](.tasks/task-source-reset.md)
and [Cavitation Mechanics](repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex).
Presume an apparent failure is our misreading. Search the full
source family before drawing conclusions. Do not restart the hourly
fallback, launch physics or send upstream follow-ups on an old order.

### Restate Binyamin’s argument before building on it

For **every individual task** involving Binyamin’s work, every agent
and subagent starts with its own brief, visible restatement. This applies
to reading, planning, implementation and review, including resumed work.
Use the [question index and wiki](proto/amtflow/sources/wiki/README.md)
to find and read the relevant original passages first. Binyamin’s texts and direct clarifications are the authority
on what he means; our summaries, models and prior verdicts are not.

1. **Explain in your own words.** What does he start with? Under what
   conditions? What happens, why, and what does he conclude? State the
   distinction that matters for this task and where our interpretation
   begins. Link the exact passage, including its premises.
2. **Check against the original.** Could a reader recover his argument
   without silently changing the object, frame, scale, notation or causal
   order? Name a concrete way we could misread it and how the source
   resolves it. A quotation, formula list or inherited summary cannot pass.
3. **If you cannot do this, keep reading.** Record the precise uncertainty.
   Follow definitions, examples, proofs, other editions, Lean hypotheses
   and direct clarifications. Exhaust the relevant sources and log where
   you looked before calling anything missing. Leave unresolved points
   open; do not fill them with our own mechanism.

Put the restatement first in the task’s evidence or opening update, before
dependent work. Repeat when the premise changes. Correct
drift at the premise and revisit dependent work. This rule survives the
source hold; satisfying it neither lifts the hold nor verifies a physical claim.

### Concrete sources required for every subagent

Before delegating any Binyamin-related task, including a follow-up or
nested assignment, give the subagent this rule and at least one directly
relevant reference to Binyamin’s own LaTeX or Lean, or both:

- **LaTeX:** link the `.tex` file at the exact line range and identify the
  passage or equation, e.g. [Lecture 5, compression and wake shedding](repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L571-L576).
- **Lean:** link the `.lean` file at the declaration, name it, and identify
  the version or module. Read its hypotheses as well as its conclusion.

Say which premise each reference supports. A document title, directory,
PDF, reading companion or parent summary alone does not qualify. If no
relevant passage is in hand, locate one before delegating.

The subagent must read the cited sources, cite them in its opening
restatement and link each substantive attribution in its result to the
supporting passage or declaration. If the references do not support the
assigned premise, report the mismatch and pause dependent work. The
parent must check the citations against the originals before using the
result. Return unsupported work for a fresh reading.

Include the nearest wiki page alongside the original when one exists.
When a search reveals a missing connection, misleading cue or recurring
ambiguity, [extend the wiki](proto/amtflow/sources/wiki/CONTRIBUTING.md)
with the verified source link and why it matters. Agents and subagents
may do this within their assigned scope; if edits would overlap or the
assignment is read-only, return the proposed addition to the parent.

For project history consult the [project story](proto/amtflow/STORY.md), [living solution](proto/amtflow/SOLUTION.md) and [task graph](.tasks/task-shatter.md). Keep the story current when the objective, assumptions or direction change. Update the living solution when evidence changes what we can claim; link the detailed record.

## Git workflow

- Own the local Git workflow. Review, stage, and commit the changes for your task. Keep unrelated work out of the commit, and handle routine Git cleanup yourself.
- Leave pushing to the user. Finish with local commits and report what you committed.

## Markdown navigation

- When a Markdown document refers readers to another repo document (including task notes), make the reference a Markdown link with a destination relative to the source document. Use the doc title or path as the link text.
- Run `tools/markdown-links` to fix bare document paths, or `tools/markdown-links --check` to preview. See [tool usage and hook setup](tools/README.md#markdown-navigation).

## Package conventions

- Keep hardware-neutral signatures, laws, evidence, budgets, and capability limits in `spec.ilk`. Tier markers occupy an eight-character field; continuation lines start with eight spaces.
- Name each native implementation after its column. Use an underscore prefix for shared tier code. Keep the C99 tier complete so an absent CPU override can fall back to it.
- Share code by importing it, not by copying it. A package declares what it takes from the shared home with one header in its `spec.ilk`: `@uses common.ilk gemm softmax ...`. To tighten an imported column, add a signature-less `-- col <name>` block. That block may only add `\ev` lines and replace `\bud`. Put shared code in `common.ilk` only when it names no model, and write its sizes as arguments. A package's own data (its executable spec, golden data, binding and weights resolver) is reached only through `NAME.ilk/hooks.py`. The mechanism is UNRATIFIED; see the [ILK sharing design](proto/notes/ilk-sharing-design.md).
- Treat `proto/ledger.json` as checker output. Records are keyed `<package>:<col>/<tier>@<platform>`. A passing result applies to the implementation and build identity that produced it. Regenerate evidence with `check`; publish platform binaries with `build`.

## When references disagree

Upstream READMEs, reference code, papers, and earlier task text are evidence, not law. When they conflict with each other or with what actually works, do whatever works and is least dumb and wrong, without waiting for the intent holder. Leave a short note in context, where the next reader will see it (a comment at the code, a line in the README or `spec.ilk`, the task's Evidence), saying where it differs, from which source and revision, and why. Keep the rejected behavior reachable only if it is cheap and useful for comparison.

## Where to run heavy work

**Do not run heavy work on `gold`.** Gold is the M1 Air the user works at. Run every heavy job on `tosh` and/or `cake`: physics and simulations, torch/numpy batches, searches, relaxations, model processes, builds, `check` runs, benchmarks, headless-browser test suites and video renders. This includes "quick" experiments and scratch scripts. Use `tools/ilk-remote HOST -- CMD`, which syncs the worktree, runs the command, and brings the ledger back with `ilk merge`, or ssh from a detached worktree. Split work across both hosts when it parallelizes, and nice it, since other lanes share them.

Gold is only for light work: editing, git, small reads, and light drivers that dispatch remote jobs (with a memory cap). Run heavy work on gold only when it needs gold itself (gold-specific evidence, builds or demos, or capturing on gold's own GPU or browser), and then only through `tools/gold-slot`. It allows at most 2 heavy jobs and 1 GPU job, runs them at low priority, and shows the user a desktop notice while one runs. Close any browsers, servers and background jobs you start on gold as soon as you're done with them, killing them by pid, not with a broad `pkill`. See the SOP: [tools/README.md](tools/README.md).

## Validation

From the repository root, check package structure first:

```sh
python3 ilk/ilk.py align proto/mayaz.ilk      # or: nix run .#ilk -- align proto/mayaz.ilk
python3 ilk/ilk.py align proto/common.ilk     # a change to shared code: check its consumers too
```

For native changes, run `check` in the NumPy environment (`proto/.venv-ref`, or `nix run .#ilk --`) on the relevant platform. Use `--col NAME` for a focused check and `cap` for CPU assembly capability checks. Run a full `check` before `build` when publishing binaries. State which tiers you verified and which you could not run on your hardware. Demo output is useful for inspection; the checker records the evidence used by `build`.
