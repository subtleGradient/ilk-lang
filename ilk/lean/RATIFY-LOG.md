# Ratification procedure log

Append-only history of [RATIFY.md](RATIFY.md): each version, why it changed, and the postmortem of every ratified law
that later proved wrong. Entry format: `## vN YYYY-MM-DD` with **Change**, **Why** (the postmortem or red-team finding
that forced it), **Retroactive** (which older laws must re-run which gate, and the task that does it).

## v1 2026-12-09

- **Change:** first version. Anchors ranked 1–4 with clause citations; gates G1–G7; status line with procedure version
  and evidence hash; change, escalation and learning rules. Replaces the person-signed status line
  (`RATIFIED <date> sha256:…`) of the multi-file design.
- **Why:** the user does not sign laws. Trust comes from the procedure and its evidence
  ([task-lawdd-ratify](../../.tasks/task-lawdd-ratify.md)).
- **Retroactive:** none. No law was ratified before v1.
