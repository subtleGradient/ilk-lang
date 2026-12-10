---
id: task-amtflow-fallback-report
level: low
status: done
blocked_by: ["task-amtflow-plan", "task-amtflow-stream"]
---

# The final report, filled with SYNTHETIC data first

Generate every data product in REPORT-SHAPE.md from random data, through the stream package, each record labelled SYNTHETIC. The gap tracker lists, per product, what is synthetic, what is real, and the distance to reality and to the ideal.

Done when the fallback report is complete in shape and the gap tracker runs.

## Evidence (2026-12-10, sonnet-5.5 subagent)

- [proto/amtflow/report/](../proto/amtflow/report/README.md):
  - `schema.py` is the shape and PREREG as data.
  - `verdicts.py` holds the PREREG rules as pure functions.
  - `fallback.py` writes every product of REPORT-SHAPE as SYNTHETIC.
  - `build.py` summarizes runs on each host and assembles REAL rows over the fallback, row by row.
  - `gaps.py` is the tracker, with `next_runs` ranked for the loop.
- `test_verdicts.py`: 20/20 pass (13.5 s on gold). The planted cases come out as follows:
  - no difference: H0 supported (grade B), H1a rejected;
  - real difference (×3): H0 rejected, H1a supported;
  - a ×1.2 difference: H0 rejected, H1a rejected;
  - chaos-only: H0 undecided `inside_floor` (H1a rejected: the ratio is about 1 with its interval below 2, which is
    what PREREG prescribes);
  - under-resolved, shrinking with N: H0 and H1a undecided `not_converged`.

  Also tested: a failed negative control, incomplete controls, fewer than 8 seeds, a synthetic input (no verdict),
  an effect on D_sh only, opposite-sign H, Richardson, events, classes, causes, H1b, H1c, overall and the PREREG hash.
- `test_build.py`: 2/2 pass (5.4 s). Synthetic-only input gives an all-synthetic report. A planted REAL stratum gets
  real rows and verdicts (H0 rejected, H1a supported, H1c undecided `censored`). The rest stays SYNTHETIC. A run
  with one synthetic record, or a missing `diag` key, is refused and listed.
- Synthetic streams were written on tosh: `~/amtflow-data/streams-synthetic/` (3 runs, 41 MB, `amtstream verify`
  OK). Summaries are in `~/amtflow-data/summaries-synthetic/`. The committed report (`index.json`, `tables/`,
  `figdata/`, `verdicts.*`, `gaps.*`) is assembled from them: 28 products, all SYNTHETIC; 3322 planned runs in the
  queue, top `p.M0r2000.R1.A1.N144.s0`.
- Ambiguities and the readings taken: `schema.AMBIGUITIES` (A1–A29), also printed at the end of `gaps.md`.
