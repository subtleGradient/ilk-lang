---
id: task-ilk-honest-labels
level: low
status: done
blocked_by: ["task-lawdd-ratify-tool"]
---

# Make every ilk command print its claim on the label ladder

AGENTS.md ("Progressive refinement, honest labels", 2026-12-09) defines one
ladder of labels for cells and laws, each with a minimum standard. Today the
tools print bare PASS/FAIL. For example, `ilk prove` prints
`PASS bias/aarch64` while the proof file is a placeholder that proves
nothing about the cell. That reads as a claim the evidence doesn't support.

- Put the ladder in one data file the tools read, for example
  `ilk/labels.toml`, holding each label, its minimum standard and its
  evidence kinds. AGENTS.md links to it rather than duplicating it once it
  exists.
- `ilk check`, `ilk prove`, `ilk ratify` and `lawfast quick` print, per
  cell, the highest label earned and the labels still missing. For a law,
  they print its label. A proof whose law statements don't mention the
  cell's words (a placeholder) earns nothing above what the cell already
  had.
- Add an `ilk status PKG` view: one line per column/tier/platform with its
  label, read only from the ledger and the files, with nothing run.

Done when `ilk prove proto/mayaz.ilk --col bias` no longer prints anything
that reads as "bias is proved", `ilk status proto/mayaz.ilk` shows today's
labels honestly, and tests cover a placeholder proof earning nothing.

## Evidence (2026-12-09)

Reached: everything in the task's done-criteria, except that `ilk prove --col bias` cannot reach Lean today (see below).

- [ilk/labels.toml](../ilk/labels.toml) is the one data source: cell rungs `built, sampled, swept, golden, bounded,
  footprint-proved, proved`, law rungs `draft, cross-checked, ratified`, each with its minimum standard and evidence
  kind. [AGENTS.md](../AGENTS.md) keeps a one-line summary and links to it. `ratify.LADDER` now reads it.
- [ilk/labels.py](../ilk/labels.py) turns ledger records and files into a label. Rules (written in its docstring):
  a record earns its rungs only at the cell's current hash (staleness is recomputed under the record's own toolchain
  pin, so nothing is probed or run); another platform's record is shown as recorded and marked `unverified here`.
- `ilk check` prints `<label> <key> ... missing: ...` instead of `PASS`. `ilk prove` prints `lean-ok` plus
  `earns: ...`; for a placeholder it says `earns: nothing (a proof that proves nothing about the cell ...)`. `ilk ratify`
  prints the law label and the rungs still missing. `lawfast quick` prints the ledger label for reused cells and
  `earns nothing: partial` on partial lines.
- Proofs: `ilk prove` records `<pkg>:<col>/<tier>@proof` in the ledger when one sits beside the package (as ratify does).
  Only laws named `footprint` / `functional` whose statement (or generated pin line) mentions the cell's words
  (its Lean cell name, `words`, `Holds`; comments stripped) earn `footprint-proved` / `proved`; `proved` against a
  law that is not ratified prints `proved (draft law)`.
- `ilk status PKG` reads only the ledger and the files (a test fails if it starts a subprocess). On linux-aarch64 today
  (`ilk status proto/mayaz.ilk`): `bias/aarch64` is `sampled`, its proof "earns nothing (no proof run)", its law
  `draft`; `expneg` and `gelu` are `swept`; `decide*` are `golden`; the rest `sampled`. Lines are one per
  column/tier/platform, so the output is long.
- **`bounded` evidence kind, for [task-lawdd-bias-bounded](task-lawdd-bias-bounded.md):** a `bounded` entry
  `{status, hash, domain, count, artifact, artifact_sha256, checked}` inside the cell's ledger record. It counts only while
  its `hash` equals the record's current hash. Write it with
  `ilk bounded PKG --col bias --tier aarch64 --domain "<exact domain>" --count N --artifact PATH` on the host that
  holds a passing `ilk check` record of the current files (run `check` first). `ilk check` carries the entry over
  when it rewrites the record. Nothing from that lane has been merged here.
- Tests: `python3 ilk/test_labels.py` (18, stdlib, incl. placeholder proof earns nothing, a law that ignores the
  cell earns nothing, comment mentions do not count, a proof record for other files earns nothing, status runs no
  subprocess, AGENTS.md names every rung) and the same in `python3 ilk/test_ilk.py`: 89 tests OK locally and on tosh
  (one earlier tosh run showed 10 failures while tosh was at load 13 with other lanes building Lean; two reruns passed,
  not investigated further).
- Observed, not mine (fixed on master by the orchestrator: only `#<name>` is a command): on tosh `ilk prove proto/mayaz.ilk --col bias` stopped at the subset gate (`laws/bias.ilk.lean:34:37`
  and `:35:39`, `#32` literals are forbidden), so Lean never runs on bias. It prints no proof claim at all.
- Not done: rungs that a column's spec has no evidence line for (e.g. `decide` has no `rand` line) are listed as missing
  rather than not applicable; `cap` still prints `PASS cap` (static lint, not a rung).

## Evidence (2026-12-09, from task-lawdd-bias-bounded)

`bias/aarch64` has `bounded` evidence on darwin-arm64 in the committed artifact
[bias_bounded.result.json](../proto/mayaz.ilk/laws/bias_bounded.result.json) (domain, 513,080,343 cases, cell hash
`ade5b4c46ffb9b9e`). The `bounded` kind above takes these fields; recording it in the ledger is a one-line `ilk bounded` on cake (orchestrator, 2026-12-09). See
[task-lawdd-bias-bounded](task-lawdd-bias-bounded.md).
