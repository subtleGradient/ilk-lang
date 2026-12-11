---
id: task-lawdd-retro-3
level: low
status: pending
blocked_by: ["task-lawdd-colscale-proof"]
---

# Retro 3: apply the stop rule

Put `colscale`'s numbers beside the prediction in [retro 2](../proto/notes/lawdd-retro-2.md), changing nothing in that table. Then apply the rule
written there, whichever way it falls:

- **No blind mutant was caught by the proof alone:** stop proving cells for assurance. Keep the proofs we have, close the open proof tasks as
  `stale`, and put the time into wider tests.
- **At least one was, and no limit was crossed:** go on to `rope`, and predict its cost first. Its law has a tolerance, so it is the real
  test of floats.
- **A limit was crossed:** say which, and whether it was the model, the proof or the law.

Weak rejections don't count as caught.

Done when `proto/notes/lawdd-retro-3.md` has the table and the decision, and the tasks match it.
