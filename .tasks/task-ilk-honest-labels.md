---
id: task-ilk-honest-labels
level: low
status: pending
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

## Evidence (2026-12-09, from task-lawdd-bias-bounded)

`bias/aarch64` has `bounded` evidence on darwin-arm64 in the committed artifact
[bias_bounded.result.json](../proto/mayaz.ilk/laws/bias_bounded.result.json) (domain, 513,080,343 cases, cell hash
`ade5b4c46ffb9b9e`). The ledger has no `bounded` kind yet; define one that takes these fields, and make
`ilk status` show `bounded` for this cell while its hash matches. See
[task-lawdd-bias-bounded](task-lawdd-bias-bounded.md).
