---
id: task-lawdd-subset-sop
level: low
status: pending
blocked_by: []
---

# Write the subset charter and the admission SOP

Context: [task-lawdd](task-lawdd.md). The user wants a strict subset of Lean
that starts with the absolute minimum the code we've written needs, and an SOP
for when and how more gets in, carrying the "burden of pain and fear" needed to
earn added complexity.

Write `ilk/lean/SUBSET.md` (the charter) and `ilk/lean/ADMISSIONS.md` (an
append-only ledger). The charter covers:

- **What the subset governs.** Package `.ilk.lean` files (laws and proofs)
  and ILK's own Lean library under `ilk/lean/` (ISA semantics, decoder, shared
  lemmas). Say whether the two get different allowances, and why.
- **The starting minimum.** Lean core only: no Mathlib, Batteries or other
  dependency. Allowed axioms are those `#print axioms` may report for any law
  theorem. Start with `propext` and `Quot.sound`, and give a reason before
  allowing `Classical.choice`. Forbidden by default: `sorry`, `axiom`,
  `unsafe`, `partial`, `opaque`, `implemented_by`, `extern`, `native_decide`,
  `Lean.ofReduceBool` (note that `bv_decide` depends on it and so trusts the
  compiler), custom syntax, macros, elaborators, `set_option` (except
  allowlisted options), and `#eval` in proof files. Start with an empty
  tactic list. The first proofs admit tactics one at a time through the SOP.
  Correct the defaults if Lean 4's actual behaviour differs, and record where.
- **The admission SOP.** It covers a Lean feature, tactic, import, axiom,
  ISA instruction, law helper or verdict kind. An addition is admitted only
  with a dated entry giving:
  1. **Need:** the real cell or law that is blocked. Hypothetical cells don't
     count.
  2. **Pain:** a measured cost of doing without it, such as proof lines, check
     seconds, or a proof that can't be done.
  3. **Fear:** what it adds to the trusted base and how it could let a false
     proof pass.
  4. **Cheaper alternative tried:** what was tried, with the result.
  5. **Removal trigger:** the condition under which it should come back out.

  Also say who may admit what. The AI may admit tactics. Axioms, imports and
  trusted-base changes need the intent holder, through
  `.tasks/blocked-by-user/`.
- **The trusted base**, listed explicitly: the Lean kernel, the ISA semantics
  (diff-tested), the decoder, the code that extracts the cell's bytes from the
  object, and anything else.

Keep both files short (the charter fits on one screen). Done when both files
exist, the forbidden list is checkable by machine (it feeds the
[subset gate](task-lawdd-subset-gate.md)), and the charter is linked from
[ilk/ilk.py's docstring](../ilk/ilk.py) or the [repo README](../README.md).
