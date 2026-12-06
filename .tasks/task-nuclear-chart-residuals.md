---
id: task-nuclear-chart-residuals
level: low
status: done
blocked_by: ["task-nuclear-atlas"]
---

# Chart-wide descriptive ground-state structure residuals

Run the [breadth benchmark](../nuclear/questions/chart-wide-screen.md) on the full predeclared applicable subset, preserving no-model, estimated, incomparable and missing as explicit statuses. Done when an inspectable table, distributions and denominator reconciliation show both conventional and asymmetric-tensor coverage; do not turn absent upstream outputs into model misses.

## Evidence

[Paired dashboard](../nuclear/atlas/binding/index.html), [control](../nuclear/atlas/binding/control/results/summary.csv), [full variant reconciliation](../nuclear/atlas/binding/replay/variants.csv). Source/recipe commits `377fa78` and `37b0e03`; verified results `697659e`, `6bd5f70`. On tosh two byte-identical passes each (control 0.086/0.085 s; overlay 0.023/0.023 s). 2,548 control scores in 3,558 atlas rows; all 38 upstream energy candidates disposed, 31 scored variants on 12 keys. Median absolute error M04 ordinary on ten keys 0.23543 vs 0.13717 MeV/nucleon for the same-key control. No chart-wide upstream model or overall SOTA claim.
