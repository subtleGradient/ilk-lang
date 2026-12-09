---
id: task-lawdd-ratify-tool
level: low
status: done
blocked_by: ["task-lawdd-ratify-sop"]
---

# `ilk ratify`: run the mechanical gates and record the verdict

Implement the gates of [RATIFY.md](../ilk/lean/RATIFY.md) that a machine can
run. That means provenance citations, executable and small-scope agreement,
the real-call precondition check, and mutant kills. Also check the
agent-run gates' artifacts (drafts, the equivalence proof, the
back-translation verdict, the red-team report): that each is present,
well-formed and hashed. Write the evidence hash and the status line. Have
`ilk prove` report UNRATIFIED for any law whose evidence is missing or
stale.

Done when `ilk ratify` refuses a law missing any artifact, records a
ratification in the ledger, and voids it when the law or an artifact
changes, with tests. Run it on tosh or cake, never heavy on gold.

## Evidence (2026-12-09)

Reached: `ilk ratify PKG --col C[,C2]` ([ilk/ratify.py](../ilk/ratify.py), dispatched from `ilk.py`, command list
updated). Labels (AGENTS ladder): the tool is `built` + `sampled` on a synthetic fixture on tosh; it has **not**
ratified any real law (bias is [task-lawdd-bias-ratify](task-lawdd-bias-ratify.md)), so no law carries
`ratified vN` from it yet.

- **Data, not code.** Gate ids, kinds (M/A) and artifact names come from the gate table of RATIFY.md; version, families
  and budgets from `ratify.toml`. One function per gate (`g1`..`g7`); a gate in the table with no function is refused
  ("amend ratify.py"). Conventions RATIFY.md does not fix (front matter `+++`, `anchors.toml [drafter]`, the formats of
  scope/pre/mutants/equiv/judge/redteam files, the `xcheck.py LAWFILE` contract, command templates) are written down
  in the `ratify.py` docstring; fold them into RATIFY.md when the red team's revision lands. RATIFY.md was unchanged
  on master (a5e3d79) when I finished, so no merge was needed.
- **Order.** Cheap checks first (artifact presence, front matter, family/session separation, G1); the gates that
  run Lean or commands (G3, G4, G5, then G2, G6, G7) only if those pass. Each verdict goes to the ledger record
  `<pkg>:<col>/law@ratify` (`status`, `inputs` hash always, `evidence` on a pass, per-gate status and notes). A pass
  writes `MANIFEST` and the status line; a refusal removes MANIFEST and resets the line.
- **Labels.** `ratify.law_label` (one small function over `ratify.LADDER`, for task-ilk-honest-labels to point at a data
  file) returns `ratified vN` / `cross-checked` (G3 passed for exactly the current inputs) / `draft`, with the missing
  gates or what changed. `ilk prove` prints it as `[law: <label>; note]`; `ilk ratify` ends with it.
- **Tests** (`ilk/test_ratify.py`, imported by `test_ilk.py`; 30 tests): refusal for each of the 11 artifact files
  missing, no front matter, a missing key, family not matching the model, stale brief, same family or session for
  A/B/back/judge/red team, hash mismatch, quote not verbatim, uncited clause, unknown anchor, assumption-only clause
  absent from its gate's artifact, tier anchor outside `pre_<T>`, anchor into `laws/`, no upstream without a second
  judge, unknown gate. With Lean: a full ratification of the fixture recorded in the ledger (MANIFEST verified
  `sha256sum`-style); voiding by a law change, a comment change, each of four artifacts, an anchor file, a new
  artifact, a missing MANIFEST or ledger record; an older procedure (`ratified v1 (current v2)`); a succeeding attack,
  an unproved survivor, a `contradicted` verdict, a scope missing c-1..c+1, a failing precondition witness.
- **Timings.** `python3 ilk/test_ilk.py`: 0.4 s on gold (20 Lean tests skipped, no Lean there), 23.9 s on tosh, OK
  (1 skip, pre-existing). A full fixture ratification is about 4 s of its run on tosh.

Not done, said plainly: (1) G2 `method = "proof"` is refused (no tactics admitted); only `scope` runs. (2) G5 mutants
cover `< ≤ > ≥ = ≠ ∧ ∨` and literal ±1; branch swaps and dropped conjuncts are not generated. (3) G3 checks that
rank 2's named ledger records are `pass`, not that they are at their current hash. (4) rank-1 `url` anchors are not
fetched (declared hash used, noted). (5) G2's "keep the stronger law" for differing `pre`/law props is agent work; the
tool only runs the definitions. (6) `redteam_minutes` is read as a floor on the minutes the red team recorded.
(7) the G3 literal-margin check covers decimal literals only. Each is a follow-up for the red-team revision or a later
task; none blocks ratifying bias with scope/xcheck written as `ratify.py`'s docstring says (bias_xcheck.py takes its
law path from argv there, not yet).
