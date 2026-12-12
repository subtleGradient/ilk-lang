---
id: task-tick-nonreturning-admission
level: low
status: pending
blocked_by: ["task-tick-nonreturning-gate"]
---

# Admit a nonreturning verdict before assigning a whole-server label

Use the [admissions procedure](../ilk/lean/ADMISSIONS.md) for a **verdict**
(`cross_review`, including another model family and the retro check).
The [checked profile](../ilk/labels.toml) currently records the existing Lean
pass only. No reviewer result is on file. No person can waive the procedure.

Proposed scope for the admission entry:

- **Need:** [tick:loop/aarch64](../proto/tick.ilk/README.md#whole-program-gate-ticklinuxa64v1),
  `TickLinuxA64V1`. Give the exact shipped Linux server a separate `proved
  (draft law)` label under the recorded assumptions, never a returning-cell rung.
- **Pain:** the returning criterion requires a first return. Even the complete
  service theorem earns no cell credit; a return would contradict the service
  specification after successful setup.
- **Fear:** mismatched word lists or assumptions, weakening the statement under
  stable names, trusting ledger metadata, empty execution/reply relations,
  silent spin and confusing modeled progress with Linux time. Review the
  [negative controls](../ilk/test_labels.py) and [machine mutants](../proto/tick.ilk/laws/loop_mutant.py).
- **Cheaper alternative tried:** keep the ordinary Lean pass and document the
  theorem. This establishes the checked type but gives no whole-program label.
- **Removal trigger:** loss of the last consumer or a counterexample to the
  gate, including any stale, partial or vacuous positive.

Done when the independent review and admission artifacts exist, the new label
is checked by prove/reuse/status/merge only at that scope, and the complete
proof, affected records, Flight receipt and negative controls have been
replayed. Keep law ratification separate. Revisit the parent task then.
