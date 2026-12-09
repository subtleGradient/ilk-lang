---
id: task-lawdd-subset-sop
level: low
status: done
blocked_by: []
---

# Write the subset charter and the admission SOP

Context: [task-lawdd](task-lawdd.md). The user wants a strict subset of Lean
that starts with the absolute minimum the code we've written needs, and an SOP
for when and how more gets in, carrying the "burden of pain and fear" needed to
earn added complexity.

Write [`ilk/lean/SUBSET.md`](../ilk/lean/SUBSET.md) (the charter) and [`ilk/lean/ADMISSIONS.md`](../ilk/lean/ADMISSIONS.md) (an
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

## Evidence (2026-12-09)

Wrote [ilk/lean/SUBSET.md](../ilk/lean/SUBSET.md) (charter), ilk/lean/subset.toml (the lists, one copy,
parsed by Python's `tomllib`; the gate reads only this) and
[ilk/lean/ADMISSIONS.md](../ilk/lean/ADMISSIONS.md) (entry format plus the `A-0000` baseline). The README's
Layout section links the charter and the ledger.

Lean behaviour, measured with `~/.elan/bin/lean` v4.34.0 (commit 293d5d0c) on
tosh, scratch files in `~/scratch/lawdd-sop/` (A–F.lean), `#print axioms` on each:

| Proof | Axioms reported |
| --- | --- |
| `rfl`, `decide` on a closed Nat, `cases`, `induction`, `rw`, `exact`, term proofs, `decide` on `∀ i : Fin 16` | none |
| `simp`, `simp only [Nat.add_zero]`, `simp` on `UInt64`, `BitVec.add_zero`, `by_cases` with a `Decidable` instance | `propext` |
| `funext` | `Quot.sound` |
| `omega` (Nat and `BitVec.toNat`), `bv_omega`, `split`, `decide` on `∀ x : BitVec 4/8/10`, `BitVec.eq_of_getElem_eq` | `propext`, `Quot.sound` |
| `by_cases` with no `Decidable` instance, `classical`, `Classical.em` | `propext`, `Classical.choice`, `Quot.sound` |
| `bv_decide` closed by preprocessing (`x + y = y + x`, 64-bit) | `propext`, `Classical.choice`, `Quot.sound` |
| `bv_decide` that reaches the SAT solver (shift and mask, 64-bit) | the above + `t._native.bv_decide.ax_1_5` |
| `native_decide` | `t._native.native_decide.ax_1_1` (only) |
| `sorry` / user `axiom my_ax` | `sorryAx` / `my_ax` |
| `noncomputable def` via `Classical.choice` | `Classical.choice` |
| `opaque secret : Nat`, then `secret = secret := rfl` | none |
| `set_option debug.skipKernelTC true`, then a theorem | none (the skip is invisible) |

Further findings:

- `Lean.ofReduceBool` is deprecated in 4.34 ("in-kernel native reduction is
  deprecated; assert native evaluations with axioms instead") and itself depends
  on `[Lean.ofReduceBool, Lean.trustCompiler]`. `native_decide` and `bv_decide`
  no longer use it: each proof adds a fresh axiom, e.g.
  `axiom t._native.native_decide.ax_1_1 : decide (12 * 13 % 7 = 2) = true` and
  `axiom t._native.bv_decide.ax_1_5 : verifyBVExpr t._expr_def_1_1 t._cert_def_1_1 = true`.
  The task's default ("forbid `Lean.ofReduceBool`") would miss these, so the
  gate rejects any axiom not on an exact-name allowlist, and subset.toml names
  the pattern `*._native.*` for error messages.
- `bv_decide` needs `import Std.Tactic.BVDecide`; without it, it fails with a
  hint to import. Admitting it costs an import, `Classical.choice`, and
  compiler trust.
- `#exit` stops elaboration with a warning and exit 0, so a `sorry` after it is
  never seen. Forbidden with every `#` command.
- `Lean.collectAxioms n` works from `CommandElabM` via `liftCoreM` and returns
  the same list as `#print axioms`, but it needs `import Lean`. It belongs in
  the gate's driver, never in a `.ilk.lean` file.
- Checking speed: each scratch file took 0.4–0.7 s; `decide` over all of
  `BitVec 10` took 1.1 s, so exhaustive `decide` won't reach 64-bit words.
- `leanchecker` ships in `~/.elan/bin` but printed nothing for `--help` within
  5 s. Not tested further. It could re-check the kernel against
  `debug.skipKernelTC`-style holes; that is left to the toolchain lane.

Decisions for the intent holder:

1. `Classical.choice` stays forbidden. Bias proofs are about `BitVec`, which is
   decidable, so we don't expect to need it. But admitting `bv_decide` also
   means admitting `Classical.choice`.
2. `bv_decide`/`native_decide` stay forbidden. A proof that uses them trusts
   Lean's compiler and the `Std` LRAT checker through an axiom made for that
   proof. If the intent holder wants a 64-bit bit-blasting path, it needs three
   signatures: an import, `Classical.choice`, and the `*._native.*` axioms (or
   a separate verdict kind such as "L4-native", so they are never mixed with
   kernel-only proofs).
3. The AI may admit ISA instructions as long as each has a passing diff test
   against hardware. They extend the trusted semantics, so the intent holder
   may prefer to sign them; the `[authority]` table in subset.toml is where to
   change that.
4. Verdict kinds, ISA mnemonics and law helpers start empty. The bias lanes
   admit L0/L1/L4 and the bias.s mnemonics through entries, as the parent task
   plans.
