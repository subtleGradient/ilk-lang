---
id: task-front3-control
level: low
status: done
blocked_by: ["task-source-fronts"]
---

# Restart with a manufactured 3D displacement control

[CM 141–151](../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L141-L151)
assigns baseline inertia to displacement and two spatial terms to elastic
response. Our driven box checks that reading only. A linear superposition
cannot establish nonlinear creation.

Freeze before execution: [reference](../proto/amtflow/shatter/front3.py)
and [manufactured checks](../proto/amtflow/shatter/front3_check.py). Require
exact quadratic stencil, curl cancellation and signed rotation, undriven
rest, release and same-host replay. Mirrored fields and independent left
plus right must match the paired trace to absolute 1e-15 in fixture units.
Reject invalid inputs. Run on tosh and cake. Preserve failures. No claims
about physical frame equivalence, stability of matter or actual collisions.

**Evidence:** [two-host run and replay](../proto/amtflow/report/cm-front3/README.md).
The first CLI run failed serializing a NumPy boolean. The fixed CLI and
five numerical checks passed on both hosts. This closes the engineering
control only, not [first circulation attribution](task-shatter-fronts.md).
