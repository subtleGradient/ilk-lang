---
id: task-lawdd-subset-gate
level: low
status: done
blocked_by: ["task-lawdd-subset-sop", "task-lawdd-lean-toolchain"]
---

# Gate `.ilk.lean` files on the admitted subset

Make `ilk prove` refuse any file that steps outside
[ilk/lean/SUBSET.md](../ilk/lean/SUBSET.md) as amended by `ADMISSIONS.md`:

- A static pass that rejects forbidden keywords, imports, options and
  unadmitted tactics, reporting file:line.
- An axiom audit: for every law theorem, `#print axioms` (or the
  `Lean.collectAxioms` API) must report only admitted axioms.
- The allowlist is read from the admissions data, not hard-coded in two
  places.

Done when fixtures show each forbidden item rejected with its location (at
least `sorry`, `axiom`, `native_decide`, an unadmitted tactic and a
non-allowlisted import), an admitted feature passes, and the gate adds less
than 0.5 s to a warm `ilk prove`.

## Evidence (2026-12-09)

Lane `lane/lawdd-gate`. New `ilk/subset_gate.py`; `ilk/prove.py` calls it.

- **Lists:** read from `ilk/lean/subset.toml` with `tomllib`. The code holds only Lean grammar (which words start a
  command, which tactics are combinators), not policy. No admission was made: `[tactics].allowed` is still empty, so
  `prove-good` (already term-mode) needed no change. `prove-bad` used `by intro a b; rfl`, which the gate now refuses
  for its tactics, so it was rewritten as the term `fun a b => rfl` (still fails in Lean, for the right reason).
- **Static pass** (`check_source`, scopes `pkg` and `lib`): comments, strings and char literals are blanked first. It
  reports forbidden tokens (also inside dotted names, e.g. `Classical.em`), `#` commands, other forbidden or
  unlisted commands (also when indented), attributes, `set_option` (allowlist plus `never`), imports (`ilk-lib`),
  and unadmitted tactics, each as `file:line:col`. `ilk prove` checks the library (`lean/*.lean`, scope `lib`) once
  and each proof's laws, lemma files and proof (scope `pkg`) before running Lean.
- **Axiom audit:** the driver appends `#print axioms` for each `ns.LAW` and `LAW_proof` to the generated file and
  judges the output against `[axioms]`: exact allowlist, so `*._native.*` fails with its reason. I used `#print axioms`
  rather than `Lean.collectAxioms` because it is the same traversal, and it needs no `import Lean` in the generated
  file. Proof files can't contain `#`, so they can't forge the report. A missing report is a failure.
- **Judgement calls to know about:** (1) in scope `lib`, imports of `IlkLean`/`IlkLean.*` are implicitly allowed, since
  `[imports].lib = []` would otherwise reject the root `IlkLean.lean`; everything else still follows the list.
  (2) With no tactic admitted, `by` itself is the finding. With tactics admitted, the heads are found by a lexical
  heuristic (limits in the `subset_gate.py` docstring); the audit and kernel back it. (3) `ilk prove` has no
  `--subset` flag: `prove.run(..., subset_path)` takes one only so tests can amend the lists, e.g. to show an
  admitted tactic passes.
- **Fixtures:** `ilk/fixtures/subset/*.ilk.lean` (sorry, axiom, native_decide, `set_option debug.skipKernelTC`, `#exit`,
  tactic, `import Std...`, attribute, macro, opaque, Classical, `#eval`, indented `instance`, a clean file full of
  forbidden words in comments and strings) and packages `prove-sorry`, `prove-native`, `prove-tactic` (rejected by the real
  subset; `prove-tactic` passes under an amended one), `prove-classical` and `prove-native` (pass the static pass
  under an amended subset and fail the axiom audit on `Classical.choice` and `*._native.*`).
- **Timing (tosh, warm):** subset gate 0.001-0.002 s per `ilk prove` (static pass plus audit judgement), against 0.43-0.46 s
  total; the extra `#print axioms` lines are not measurable in Lean's 0.27-0.31 s per proof. Limit was 0.5 s.
- **Tests:** `python3 ilk/test_ilk.py` passes locally (42 tests, 7 skipped without Lean) and on tosh (42 tests, 1 skipped).
