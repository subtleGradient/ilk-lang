---
id: task-nuclear-working-rule
level: low
status: done
blocked_by: []
---

# Make a provisional rule usable without treating ratification as done

Done when the working rule is recorded, the intent holder can ratify or amend it,
and synthetic examples exercise the evidence distinctions. This is the provisional
prerequisite only; calibration still requires `task-nuclear-define-solved`.

## Evidence

On gold, `python3 -B -m unittest discover -s nuclear/policy -v`: 8 tests passed
in 0.001 s. `57f5860` records the UNRATIFIED decisions and disagreements after
the interrupted debates; `9b3f81c` adds the scorer. The December 6 checklist
has the ratification item. Tests cover exact-set ambiguity, crossed uncertainty
bounds, post-hoc thresholds, missing data and shared groups. These are synthetic
checks of policy, not evidence for a predictive physics result.
