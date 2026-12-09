---
id: task-lawdd-subset-gate
level: low
status: pending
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
