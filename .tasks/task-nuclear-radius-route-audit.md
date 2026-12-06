---
id: task-nuclear-radius-route-audit
level: low
status: done
blocked_by: ["task-nuclear-radius-residuals"]
---

# Bounded audit of batch radius calculation routes

The matched-radius gate opened. Inspect the pinned source for an existing fixed route to additional ground-state rms charge radii without per-isotope design. No new solver or variant selection. Done when the common operator, its required inputs, fixed workloads and any extra manuscript-only coverage are accounted for, and the expansion/stop decision is explicit.

## Evidence

[Audit](../nuclear/atlas/charge-radii/route-audit.md), source `d2bda8d`, frozen gate `c4a269c`, results `eb9556b`. `rg` on the pinned Python, Lean, scripts/docs and manuscript; inspected Module 04 lines 934–964/1071ff, draft lines 2220–2245, manuscript line 1259 and cake's draft stderr. No general driver; ¹³C manuscript-only, not a 14th scored identity. Zero new solver runs.
