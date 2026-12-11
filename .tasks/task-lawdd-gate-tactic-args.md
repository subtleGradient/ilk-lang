---
id: task-lawdd-gate-tactic-args
level: low
status: pending
blocked_by: []
---

# Subset gate: read `simp`'s arguments, and stop reading `fun x => e` as a tactic

Found by [task-lawdd-bias-footprint](task-lawdd-bias-footprint.md), 2026-12-10. Three small things in
[ilk/subset_gate.py](../ilk/subset_gate.py) and [ilk/prove.py](../ilk/prove.py):

1. **`simp` versus `simp only`.** The static pass checks a tactic's head word. `simp` is admitted
   ([A-0002](../ilk/lean/ADMISSIONS.md)) for `simp only [...]` with every lemma named; a bare `simp` passes the gate
   too, and its lemma set changes between Lean versions. Make the allowlist able to say `simp only` (a head plus a
   required next word), and narrow A-0002 to it with a new entry.
2. **`=>` in a lambda.** Inside a tactic block that has alternatives (`| zero => …`), every later `fun x => e` is
   read as the start of an alternative and `e` is reported as an unadmitted tactic. The `bias` proof and the library
   write `fun x ↦ e` to avoid it. Track whether the `=>` closes a `fun`, and add the case to the gate's tests.
3. **Linter noise on failure.** A failing proof prints Lean's output, and `simp only` with a shared rule list
   produces hundreds of `linter.unusedSimpArgs` warnings around the one error. Pass
   `-D linter.unusedSimpArgs=false` to Lean in `ilk prove` (a linter option; it cannot change what is accepted), or
   print errors first.

Done when a bare `simp` in a fixture is rejected, `fun x => e` inside an alternative is accepted with `e` not
admitted as a tactic, both with tests, and a failing `bias` proof prints its error within the first screen.
