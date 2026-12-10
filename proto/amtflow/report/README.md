# amtflow report: data products, fallback, verdicts and gaps

This folder holds the code that builds the final report's data products in [REPORT-SHAPE.md](../REPORT-SHAPE.md).
It also holds the verdict rules of [PREREG.md](../PREREG.md), which is frozen (sha256 `94ca1d6c…`). Nothing here
draws figures.

| file | what |
|---|---|
| `schema.py` | the shape and the PREREG numbers as data: run ids, `run.json` keys, stream records, tables, figure ids, thresholds, and the list of ambiguities with the reading taken (`AMBIGUITIES`, also printed in [`gaps.md`](gaps.md)) |
| `verdicts.py` | the PREREG rules as pure functions: events and lifetimes, lifetime classes, causes, floors, SCR, windows, Richardson and GCI, H0, H1a, H1b, H1c, grades, attribution, overall |
| `fallback.py` | the SYNTHETIC report. `products` writes `fallback/` (in git). `streams` writes three amtstream runs on the 32³ grid that hold every §3 record, into `~/amtflow-data/streams-synthetic/` on the host that runs it |
| `build.py` | `summarize ROOT --out DIR` runs on each data host. `assemble DIR...` runs anywhere and writes `index.json`, `tables/`, `figdata/`, `verdicts.json`/`.md` and `build.json` (what came from where) |
| `gaps.py` | writes `gaps.json` and [`gaps.md`](gaps.md): each product's status, missing runs, confidence, and distance to reality and to the ideal, plus `next_runs` ranked for the loop |
| `planted.py`, `test_verdicts.py`, `test_build.py` | the planted-input tests. They are light enough for gold |

## Rules

- A row, figure array or verdict computed from any synthetic input is flagged `synthetic`.
- Verdicts computed from synthetic inputs read `SYNTHETIC, no verdict`. The rule's output on those numbers is kept
  under `rule_output_on_synthetic`, for pipeline tests only.
- Real rows replace fallback rows key by key (`schema.TABLE_KEYS`). Every product states its `synthetic_fraction`
  and the run ids it came from.
- A run is used only if all of these hold:
  - it has no synthetic record;
  - its `run.json` has every key of REPORT-SHAPE §2, including the frozen `prereg_sha256`;
  - its id parses;
  - it has every record of its tier;
  - it has every `diag` key;
  - it was not excluded by a failed tripwire.

  `index.json` lists the reasons a run was not used.

## Loop

```sh
# on tosh and on cake (light):
ilk-python proto/amtflow/report/build.py summarize ~/amtflow-data/streams --out ~/amtflow-data/summaries
# on gold:
rsync -a tosh:amtflow-data/summaries/ /tmp/sum-tosh/ ; rsync -a cake:amtflow-data/summaries/ /tmp/sum-cake/
python3 proto/amtflow/report/build.py assemble /tmp/sum-tosh /tmp/sum-cake
python3 proto/amtflow/report/gaps.py            # gaps.json next_runs: the queue, best first
```

`build.py assemble` with no summary folders gives the fully synthetic report that is committed now. Tests:

```sh
python3 proto/amtflow/report/test_verdicts.py
python3 proto/amtflow/report/test_build.py
```

Both need numpy and run on gold.
