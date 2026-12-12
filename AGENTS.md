# Working on ILK

The tool lives in `ilk/` (`ilk/ilk.py` is the CLI and documents the format; `flake.nix` packages it). The packages live under `proto/`. `proto/mayaz.ilk/spec.ilk` is the Mayaz contract. `proto/common.ilk` holds the columns and tier code that more than one package uses. Read the relevant README under `proto/mayaz.ilk/impl/` before changing a native tier.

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
- `proto/hello.ilk`, `proto/tick.ilk` and `proto/flight.ilk` are experiments, exempt from the C99 and `spec.ilk` rules (Tom says it's okay): Lean laws, machine-code listings and binaries only, plus, for tick and flight, their Python reference and conformance test in `ref/` (flight's also holds the Node harness around React's own encoder and client). See [the hello experiment](proto/notes/ilk-mc-hello.md), [tick](proto/tick.ilk/README.md) and [flight](proto/flight.ilk/README.md).
- Treat `proto/ledger.json` as checker output. Records are keyed `<package>:<col>/<tier>@<platform>`. A passing result applies to the implementation, the build identity and the version of each check that produced it; versions are derived from the code, and `ilk checks` prints them (rule: "Checks" in the `ilk/ilk.py` docstring). Regenerate evidence with `check`; publish platform binaries with `build`. Before claiming that an edit to `ilk/` voids nothing, run `ilk checks` on master and on your tree and compare. Any shared type or helper the checks use (the `Program` dataclass, for one) is inside every version.

## Scope

ILK is for writing new programs. Decompiling, lifting or editing existing binaries, programs or other projects' code is a non-goal. Anything we want from elsewhere is rebuilt from scratch in the ILK way.

## Convention, made explicit; decide it yourself

- Prefer convention over configuration. Layouts, names and extensions are fixed rules, not settings: a `.ilk` folder has one structure, and there is no option to change it.
- Make every convention explicit. Write the rule down once, in the place a reader will look: the docstring in `ilk/ilk.py`, a design note, or a data file such as `ilk/lean/subset.toml` that the code reads. Then point code at that rule rather than hard-coding a special case. Nothing implicit, nothing hidden.
- Make the routine choices yourself. Pick the conventional, least surprising option, write it down with a one-line reason, and move on. Don't end a note with a list of questions you could have answered.
- Trust the process and its evidence, not a person, the user included (E-Myth style). Agents write the laws. A law becomes RATIFIED only when it passes the [law ratification procedure](ilk/lean/RATIFY.md), never because someone signed it. When a wrong law gets through, fix the procedure so it would have been caught. Escalate to the user through `.tasks/blocked-by-user/` only for access, money, things hard to undo, or a real conflict of intent that no source or evidence can settle. Report trusted-base changes in your summary; don't wait for a signature.

## Progressive refinement, honest labels

- Start with whatever is available now, even a rough draft or random noise of the right shape, and refine it step by step toward a better fit. Accept today's state and keep improving it. Don't hold work back for perfection, and don't make a task all or nothing.
- Never claim more than the evidence shows. Every claim uses a label from the ladder, and each label has a minimum standard. Use the highest label actually earned, never round up, and say which labels are missing. Tool output prints the label and what is missing, never a bare PASS or "done" that a reader could take as more.
- The ladder is the data file [ilk/labels.toml](ilk/labels.toml): every rung, its minimum standard and its evidence kind. The tools read it; `ilk status PKG` prints each cell's, proof's and law's label without running anything. In one line: cells go `built` → `sampled` → `swept` → `golden` → `bounded` → `footprint-proved` → `proved` (`proved (draft law)` against an unratified law); laws go `draft` → `cross-checked` → `ratified vN` (the [ratification procedure](ilk/lean/RATIFY.md)); a task is `done` only when its done-criteria are met, otherwise record what was reached in Evidence and split the rest into its own task.

## When references disagree

Upstream READMEs, reference code, papers, and earlier task text are evidence, not law. When they conflict with each other or with what actually works, do whatever works and is least dumb and wrong, without waiting for the intent holder. Leave a short note in context, where the next reader will see it (a comment at the code, a line in the README or `spec.ilk`, the task's Evidence), saying where it differs, from which source and revision, and why. Keep the rejected behavior reachable only if it is cheap and useful for comparison.

## Where to run heavy work

**Do not use `gold` for heavy work.** It is the M1 Air the user is working on, and load there lags their desktop. Run builds, checks, sweeps, Lean proofs, model runs and anything else CPU- or GPU-heavy on `tosh` and/or `cake` instead. Gold is only for light local steps, such as editing, git, running `as`/`objdump` on one cell, and stdlib tests, and for the final work that has to happen there. Develop, build, and run heavy checks on `tosh` or `cake` with `tools/ilk-remote HOST -- CMD`. It syncs the worktree, runs the command, and brings the ledger back with `ilk merge`. Come to gold only for gold-specific evidence, builds, and demos that no other host can produce. Even then, run every model process or CPU/GPU-heavy job on gold through `tools/gold-slot`. It allows at most 2 heavy jobs and 1 GPU job, runs them at low priority, and shows the user a desktop notice while one runs. See the SOP: [tools/README.md](tools/README.md).

## Validation

From the repository root, check package structure first:

```sh
python3 ilk/ilk.py align proto/mayaz.ilk      # or: nix run .#ilk -- align proto/mayaz.ilk
python3 ilk/ilk.py align proto/common.ilk     # a change to shared code: check its consumers too
```

For native changes, run `check` in the NumPy environment (`proto/.venv-ref`, or `nix run .#ilk --`) on the relevant platform. Use `--col NAME` for a focused check and `cap` for CPU assembly capability checks. Run a full `check` before `build` when publishing binaries. State which tiers you verified and which you could not run on your hardware. Demo output is useful for inspection; the checker records the evidence used by `build`.
