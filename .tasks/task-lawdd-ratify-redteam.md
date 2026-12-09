---
id: task-lawdd-ratify-redteam
level: low
status: pending
blocked_by: ["task-lawdd-ratify-sop"]
---

# Red-team the ratification procedure with a different model family

An agent from a different model family than the one that wrote
[RATIFY.md](../ilk/lean/RATIFY.md) tries to get a **wrong** law ratified
under it. It looks for gate gaps, for shared blind spots between drafters,
for anchors that are themselves wrong, and for gates an agent could satisfy
cheaply or by collusion. It reports concrete attack scenarios with the gate
each one defeats, and proposes the smallest amendments. The procedure's
owner then applies them, or rejects each with a reason, and bumps the
version.

Done when the attack list and the dispositions are in Evidence and
`RATIFY.md` is updated.
