# Admissions to the ILK Lean subset

Append-only. Rules in [SUBSET.md](SUBSET.md); the lists themselves are in [subset.toml](subset.toml).
Never edit or delete an entry: correct, narrow or remove with a new entry that names the old one in
**Supersedes**. Each entry lands in the same commit as its `subset.toml` change, and that line carries the
entry id in a comment (`allowed = ["decide"]  # A-0001`). Ids are sequential: `A-0001`, `A-0002`, ...

## Entry format

```markdown
## A-NNNN YYYY-MM-DD admit|remove <kind> `<item>` (<scope: pkg|lib|both>)

- **Signed:** AI (<session or lane>) | intent holder (<link to the blocked-by-user item>)
- **Need:** the real cell and law that is blocked, e.g. `mayaz:bias/aarch64`, law `bias_exact`.
- **Pain:** measured cost of doing without: proof lines, check seconds, or "cannot be proved" and why.
- **Fear:** what it adds to the trusted base; how it could let a false proof pass (or "none: kernel-checked").
- **Cheaper alternative tried:** what was tried, with the result.
- **Removal trigger:** the condition under which this comes back out.
- **Axioms reported:** what `#print axioms` shows for the first proof that uses it (tactics and imports).
- **Supersedes:** A-NNNN, or none.
```

`<kind>` is one of the `[authority]` kinds in `subset.toml`: tactic, option, command, isa, axiom,
import, unforbid, law_helper, verdict, trusted_base. A kind under `intent_holder` is not admitted until the
intent holder signs it; the AI may draft the entry and file the request.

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
