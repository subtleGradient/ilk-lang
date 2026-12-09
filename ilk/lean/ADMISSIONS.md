# Admissions to the ILK Lean subset

Append-only. Rules in [SUBSET.md](SUBSET.md); the lists themselves are in [subset.toml](subset.toml).
Never edit or delete an entry: correct, narrow or remove with a new entry that names the old one in
**Supersedes**. Each entry lands in the same commit as its `subset.toml` change, and that line carries the
entry id in a comment (`allowed = ["decide"]  # A-0001`). Ids are sequential: `A-0001`, `A-0002`, ...

## Entry format

```markdown
## A-NNNN YYYY-MM-DD admit|confirm|remove <kind> `<item>` (<scope: pkg|lib|both>)

- **Tier:** single | cross_review | cross_review_attack, and the admitting agent (model, session or lane).
- **Review:** for cross_review tiers, a link to `ilk/lean/admissions/A-NNNN/review.md` (and `attack.ilk.lean`); else none.
- **Need:** the real cell and law that is blocked, e.g. `mayaz:bias/aarch64`, law `bias_exact`.
- **Pain:** measured cost of doing without: proof lines, check seconds, or "cannot be proved" and why.
- **Fear:** what it adds to the trusted base; how it could let a false proof pass (or "none: kernel-checked").
- **Cheaper alternative tried:** what was tried, with the result.
- **Removal trigger:** the condition under which this comes back out.
- **Axioms reported:** what `#print axioms` shows for the first proof that uses it (tactics and imports).
- **Supersedes:** A-NNNN, or none.
```

`<kind>` is one of the `[authority]` kinds in `subset.toml`: tactic, option, command, isa, axiom,
import, unforbid, law_helper, verdict, trusted_base. The tier it sits under there says which procedure admits it. No
person signs an admission, the user included; the tiers are trusted, and a bad admission is fixed by strengthening them.

- **single** (tactic, option, command, isa): one agent writes the entry and its `subset.toml` change, and the gate
  tests (`python3 ilk/test_ilk.py`) pass. An isa entry also needs a passing diff test against hardware.
- **cross_review** (import, law_helper, verdict): single, plus a reviewer from another model family (families:
  [ratify.toml](ratify.toml)). The reviewer sees only the entry and the diff, and writes `ilk/lean/admissions/A-NNNN/review.md`
  (front matter: `model`, `family`, `session`, `date`; body: each Need/Pain/Fear claim checked or refuted). Any refuted
  claim blocks. A **retro check** follows: the next lawdd retro either confirms Need and Pain with measured data in a
  `confirm` entry or files a `remove` entry.
- **cross_review_attack** (axiom, unforbid, trusted_base): cross_review, plus `attack.ilk.lean` in the same folder.
  That is the reviewer's budgeted attempt, replayable by `ilk prove`, to prove `False` or a known-false law with the
  addition. A successful attack blocks. Trusted-base changes are also named in the admitting agent's summary.

Entries before A-0001 used the earlier **Signed** field; they stand as written (append-only).

## A-0000 2026-12-09 baseline (both)

- **Signed:** AI (lane/lawdd-sop), from the starting minimum the user set in [task-lawdd](../../.tasks/task-lawdd.md).
- **Need:** a floor to admit against. Axioms `propext` and `Quot.sound`: core `funext`, `simp`, `omega`,
  `split` and `decide` over `BitVec` report them, so without them no practical proof passes.
- **Pain:** not measured; this is the floor, not an addition.
- **Fear:** `propext` and `Quot.sound` are Lean's standard, consistent axioms and add no compiler trust.
- **Cheaper alternative tried:** an axiom-free subset. `rfl`, `cases`, `induction` and `rw` stay axiom-free,
  but anything that touches `BitVec` decidability or `funext` reports `Quot.sound` (tosh, Lean v4.34.0).
- **Removal trigger:** none.
- **Axioms reported:** see the measurements in [SUBSET.md](SUBSET.md).
- **Supersedes:** none.
