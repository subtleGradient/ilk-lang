# Tombstones

On 2026-12-13 this branch dropped from 8,127 tracked files to about 240. Nothing
was rewritten. Everything below is still in Git history at commit **03bebdea**
(the lane/continuum tip at 13:08 EST that day), and the archive commit is its
child, so it stays reachable as long as this branch does.

```sh
git ls-tree -r --name-only 03bebdea -- PATH    # what was there
git show 03bebdea:PATH                         # read one file without restoring it
git log --oneline 03bebdea -- PATH             # how it got there
git checkout 03bebdea -- PATH                  # bring it back into the worktree (then commit it)
```

To find a file by name when you don’t know its folder:
`git ls-tree -r --name-only 03bebdea | grep NAME`.

## The slice

Sorted with Hyperslice Junior cuts: three yes/no razors, eight cells. The
canonical hyperslice skill wasn’t readable from where this was written, so the
layout follows the hyperslice logs in this repo’s history.

- **Hyperblob:** every tracked file on lane/continuum at 03bebdea.
- **Question:** does this help us see static charge come out of Binyamin’s continuum, by evolving tensor samples?
- **Unit of observation:** a folder or a family of files with one purpose.

| Razor | Yes | No |
|---|---|---|
| **Source?** | Binyamin wrote it | we wrote it about his work |
| **Runs?** | code or a check that executes | prose, notes, logs |
| **On path?** | feeds the next step (the lock-coupled two-pulse update) | finished, retired, or about something else |

| Cell | Source? | Runs? | On path? | What’s there | Kept? |
|---|---|---|---|---|---|
| 1 | yes | yes | yes | his Lean in `repos/asymmetric-tensor` | kept |
| 2 | yes | no | yes | his TeX in `repos/asymmetric-tensor` | kept |
| 3 | yes | either | no | nothing: all of his sources stay | — |
| 4 | no | yes | yes | tensor record, linear skew update (NumPy, C, CUDA), free overlap check, Tensor Grid page | kept |
| 5 | no | no | yes | [Tensor Grid guide](proto/amtflow/TENSOR-GRID.md), [free overlap test](proto/amtflow/report/cm-front3/FREE-OVERLAP.md), [GPU note](proto/amtflow/shatter/amt_gpu.md) | kept |
| 6 | no | yes | no | other solvers, checks, prototypes, nuclear code, agent tools | [archived](#cell-6-our-code-off-the-path) |
| 7 | no | no | no | notes, reports, reading companions, task graph, logs | [archived](#cell-7-our-writing-off-the-path) |
| 8 | — | — | — | the ILK tool, host tools, flake | kept as plumbing |

## Cell 6: our code, off the path

| Tombstone | Paths at 03bebdea | Files | Why you might read it |
|---|---|---:|---|
| Nuclear replays | `nuclear/`, `tools/nuclear-workers`, `tools/backup-nuclear-wip` | 3,666 | Hydrogen 1S–2S replay, nucleus cards, decay data, worker fleet. Lives on **lane/nuclear** too, which split off on Dec 8; continuum got one more nuclear commit after that. |
| ILK prototypes | `proto/mayaz.ilk`, `proto/dllm*`, `proto/golden`, `proto/common.ilk`, `proto/m04core.ilk`, `proto/m05core.ilk`, `proto/hatom.ilk`, `proto/hlike.ilk`, `proto/bench`, `proto/probes`, `proto/ane`, `proto/adapters`, `proto/systemone`, `proto/third_party`, `proto/ref`, `proto/refs`, `proto/mayaz_*.py`, `proto/ledger.json` | ~690 | The ILK format’s worked examples and their evidence. The master branch is their real home; read them there first. |
| Vortex-knot nuclei | `proto/clebsch`, `proto/clebsch.ilk` | 308 | Nucleons as steady vortex knots: trefoil zoo, wallchart, print scoring. Where `rΩ` (needed for the rotational part of the lock) was explored. Tom’s Tensor Grid app is **not** here; it lives on branch `claude/tensor-grid-app`. |
| Earlier flow packages | `proto/amtline*`, `proto/amtstream*`, `proto/amtflow.ilk` | 134 | One-dimensional and streaming versions of the flow solver, before the tensor-first rule. |
| Retired solvers | `proto/amtflow/{elastic,alt,cavity,bench,fast,loop,diagnose,film,data,ref}`, top-level `proto/amtflow/*.py` (`check.py`, `cores.py`, `solver.py`, `run.py`, …) | ~200 | Elastic, cavity and alternative solvers from before Dec 12. Several carry floors or caps that the zero-fudge rule now forbids, so treat their numbers as quarantined. |
| Other shatter checks | `proto/amtflow/shatter/` (all but the 27 kept files) | ~415 | Cold-ball, peak, reserve, Lie-rate, frame-chart, spin, inc, SC1, detect3 and meet checks. **13 of them** fail on the source pin for `Nuclear Geometry.tex` (Binyamin edited it on Dec 13); re-pin before trusting them. The others need SciPy, SymPy, Numba, CUDA, `OMP_NUM_THREADS` or arguments. |
| Report builders | `proto/amtflow/report/` (all but `cm-front3/FREE-OVERLAP.md`) | ~145 | The verdict and gap tables, the Dec 11 night run, and the other cm-front3 reports. `FRAME-CHARGE.md` is about the slip **margin**, not electric charge, despite the name. `RESERVE.md` and the `PEAK-*` reports are the nearest siblings of the overlap test. |
| Agent machinery | `tools/gan`, `.opencode/`, `.agents/` | 23 | The two-model planning debate and its agents, and two unrelated skills (assembly golf, coronagraph). |

## Cell 7: our writing, off the path

| Tombstone | Paths at 03bebdea | Files | Why you might read it |
|---|---|---:|---|
| Reading companions | `proto/amtflow/sources/` | 110 | **The first thing to restore** when a docs-first question gets hard. Chapter-by-chapter companions to Binyamin’s texts (`CM-*`, `M001-048.md` …, `PREPRINT.md`, `LEAN.md`), translations (`TRANSLATE-*`), 46 `TENSOR-*` derivation notes (`TENSOR-FREE-DIAGONALS.md` specifies the free overlap test), and `wiki/`, whose index page maps questions to passages in his sources and whose `tensor.md` is a guide to the tensor. These are our readings, so check them against his originals. |
| Project story and solution | `proto/amtflow/STORY.md`, `proto/amtflow/SOLUTION.md`, `proto/amtflow/RELATIVITY.md` | 3 | The history of what we tried and why, the last summary of findings, and the Dec 12 decision on what kind of medium we are testing. |
| Campaign notes | `proto/amtflow/*.md` (`AMT-*` 629, `AST-*` 113, `LAW-*` 26, `SC1-*` 17, `DETECT3-*`, `OPENING-*`, `SHATTER-*` and others) | ~930 | Day-by-day notes from the Dec 5–13 campaigns. Most of the motion and little of the progress lives here. |
| Receipts and hand-offs | `proto/amtflow/{receipts,updates,handoff}` | 22 | Frozen run receipts and session hand-off notes. |
| Task graph | `.tasks/` | 387 | Every work order, blocker and dated needs-attention list, including the Dec 13 restart gate (`task-source-release.md`, `task-source-reset.md`), relativistic admission (`task-shatter-relativity.md`) and the no-fudge audit (`task-amtflow-no-fudge.md`). |
| Logs | `log/`, `daily/` | 850 | Agent session logs and debate transcripts, including the hyperslice logs this layout follows. |
| ILK design notes | `proto/notes`, `proto/counsel` | 55 | ILK sharing design and the hello-world machine-code experiment. Also on master. |

## Where the cuts stop working

- **Reading companions are ours, but they point at his.** They sit in cell 7, yet they are the quickest way into cell 2. Restore `proto/amtflow/sources/` (or just `wiki/`) before a hard reading question rather than rereading the TeX from the top.
- **The overlap test’s siblings.** The free overlap test stayed; the reports it was compared with (`RESERVE`, `PEAK-*`, `FRAME-CHARGE`) left. When the lock-coupled update is written, read them to see which earlier results it changes.
- **Rules that came from archived files.** Tom’s standing rule, tensor-first, zero-fudge and relativity rules were copied into [AGENTS.md](AGENTS.md) word for word or nearly so. The agent-written procedures around them (stewardship, restart gate) were not.
- **Nuclear isn’t fully mirrored.** lane/nuclear has almost all of it, but not the last nuclear commit made on continuum. Use 03bebdea if the two disagree.

## Probes you can repeat

```sh
git diff --stat 03bebdea HEAD | tail -1            # how much left
git diff --name-only --diff-filter=D 03bebdea HEAD # every archived path
```
