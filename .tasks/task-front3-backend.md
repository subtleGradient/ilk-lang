---
id: task-front3-backend
level: low
status: pending
blocked_by: ["task-front3-control"]
---

# Verify the native backend through a complete replay

Start with [onset](../proto/amtflow/sources/wiki/onset.md) and [CM 141–167](../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L141-L167). Both spatial terms act against baseline inertia. The [native kernel](../proto/amtflow/shatter/front3_cpu.c) and [kernel checks](../proto/amtflow/shatter/front3_cpu_check.py) landed in `475b42b`. Kernel parity alone does not verify the time evolution or the saved run.

Wire the [wrapper](../proto/amtflow/shatter/front3_cpu.py) into the [driver](../proto/amtflow/shatter/front3.py) as an explicit option, retaining the NumPy reference. Bind backend and build identity to replay metadata. Preserve the [original replay](../proto/amtflow/report/cm-front3/README.md) and reject mismatched inputs in the [comparison tool](../proto/amtflow/shatter/front3_compare.py).

Freeze criteria first. Check complete paired and single-drive histories, [time refinement](../proto/amtflow/shatter/front3_time_check.py), nonfinite exits and replay on both hosts. Record end-to-end timing separately from compilation and spatial throughput. Close with reproducible evidence or retain a concrete blocker. This is an engineering task, not physical admission.
