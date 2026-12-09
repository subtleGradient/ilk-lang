---
id: task-ilk-multifile-migration
level: low
status: pending
blocked_by: ["task-ilk-multifile-design"]
---

# Implement the multi-file layout and migrate every package

Implement the reader, converter and `align` rules that
[the design](../proto/notes/ilk-multifile-design.md) specifies. Convert every
package under `proto/`, remove the `spec.ilk` reader once nothing needs it,
and update AGENTS.md's package conventions and the docstring in `ilk/ilk.py`.

Done when `ilk align` passes on every package, `python3 ilk/test_ilk.py`
passes, the converted packages produce identical cell hashes (or a stated,
deliberate one-time re-key) and identical `check` verdicts on tosh for one
focused column per package, and the design note's open questions are
answered in it.
