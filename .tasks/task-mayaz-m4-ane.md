---
id: task-mayaz-m4-ane
level: low
status: pending
blocked_by: []
---

# Add a Mayaz path for the M4 Neural Engine

The [`ane` tier](../proto/mayaz.ilk/impl/ane/README.md) is empty. On `cake`,
start with Core ML and a conversion of the existing Mayaz model. Check
supported operators, shapes, precision, and CPU fallback before committing to
how much of the graph to place on the Neural Engine.

Done when a selectable Mayaz path uses the Neural Engine in a live run,
verified with Core ML runtime profiling or equivalent device evidence, and
passes the applicable decision evidence against the existing golden outputs.
Record any CPU-partitioned work and the end-to-end cost. A compute-unit
setting or successful model conversion alone does not verify ANE execution.
