# DotOK tasks

**Continuum work orders must follow [Tom’s standing rule](../AGENTS.md#continuum-direction-of-derivation--toms-standing-rule): Binyamin’s continuum mechanics → tensor samples → physics → comparison with reality.** Require each assignment to name given inputs, tensor-derived outputs and independent tests. Reject tasks that seed an expected result, evolve another medium state or infer the tensor from assumed physics. Keep failed predictions and iterate from the source.

**Accelerator restart:** Follow the [stewardship entrypoint](../proto/amtflow/sources/wiki/STEWARDSHIP.md).
Source-based accelerator engineering and diagnostics proceed alongside
[reconciliation](task-source-reset.md). Earlier `done` is historical evidence,
not source clearance. The [restart gate](task-source-release.md) takes
precedence over any old “resume”, “next”, or autonomous instructions.

Every Binyamin-related work order begins with the agent’s own
[source restatement](../AGENTS.md#restate-binyamins-argument-before-building-on-it).
Require it separately from each subagent. If the explanation cannot be
checked against the original, only the reading question is ready.
Apply the [concrete source requirement](../AGENTS.md#concrete-sources-required-for-every-subagent)
to both the assignment and the subagent’s response.

Tom, 2026-12-12: for **every physical claim** require explicit relativistic treatment or a derived controlled limit with a quantitative error bound for the observable. Stop incompatible runs and reblock claims; `stale` orders cannot be resumed. [Continuum admission](task-shatter-relativity.md) and [nuclear assessment](task-nuclear-relativity.md) apply across task families, including replay, comparisons and reports. Historical `done` records establish only their stated scope. Source audits, mathematical falsifiers, nonphysical tools and synthetic controls do not authorize a physical claim.

This `.tasks/` belongs to the repository root. The scope's `.ok/` and optional
root `.ok.canvas` describe what should stay true. `.tasks/` holds the current
work needed to get there.

## The blocker graph

Each task is a Markdown file directly under `.tasks/`. Its YAML frontmatter
defines a node. `blocked_by` is the sole source of dependency edges and lists
task **IDs**. If A lists B, A waits for B. All listed blockers must be done
before A is ready; `blocked_by: []` means there are no prerequisites. A task
can unblock several others, and unrelated ready tasks can run independently.
Keep the graph acyclic and every blocker ID resolvable.

- **High** is a slice or project. It waits for its medium tasks.
- **Medium** is a component. It waits for its low tasks.
- **Low** is an executable work order with a concrete outcome and evidence for
  completion. A low task can also wait on another low task when it needs that
  task's output.

```yaml
---
id: task-example-component
level: medium
status: pending
blocked_by: ["task-example-implementation", "task-example-validation"]
# ok_refs: ["domain.ok.md#razor"]       # optional
# gap_refs: ["gap-example"]             # optional
---
```

`pending` tasks may be ready or blocked; derive that from the graph. Mark a
ready low task `in-progress` when claimed and `done` when its outcome is
verified. Close medium and high tasks once their blockers are done and their
own acceptance criteria are met. `stale` marks superseded work and does not
satisfy a blocker.

## Human blockers

Only low tasks may list a human blocker ID (`task-needs-attention-YYYY-MM-DD`).
Put every question or access request for that date in one checklist at
`blocked-by-user/needs-attention-YYYY-MM-DD.md`; identify the affected low
task in each item. Once an item is checked, remove that daily ID from the
affected task if it has no other open item for that day. Medium and high
tasks wait on the affected tasks through ordinary dependency edges.

## Reconciliation

In a new DotOK cycle, compare the scope's OK sources with reality, archive
the old work orders under `archive/`, and generate a fresh graph. Save the
gap snapshot as `artifacts/gaps-snapshot-<timestamp>.md` and the graph
snapshot as `artifacts/reconciliation-<timestamp>.canvas`. Use the
`json-canvas` skill for Canvas structure and validation. The canvas is a
snapshot; update `blocked_by` in task YAML to change the live graph.
