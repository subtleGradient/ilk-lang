---
id: task-front3-backend
level: low
status: done
blocked_by: ["task-front3-control"]
---

# Verify the native backend through a complete replay

Start with [onset](../proto/amtflow/sources/wiki/onset.md) and [CM 141–167](../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L141-L167). Both spatial terms act against baseline inertia. The [native kernel](../proto/amtflow/shatter/front3_cpu.c) and [kernel checks](../proto/amtflow/shatter/front3_cpu_check.py) landed in `475b42b`. Kernel parity alone does not verify the time evolution or the saved run.

Wire the [wrapper](../proto/amtflow/shatter/front3_cpu.py) into the [driver](../proto/amtflow/shatter/front3.py) as an explicit option, retaining the NumPy reference. Bind backend and build identity to replay metadata. Preserve the [original replay](../proto/amtflow/report/cm-front3/README.md) and reject mismatched inputs in the [comparison tool](../proto/amtflow/shatter/front3_compare.py).

Freeze criteria first. Check complete paired and single-drive histories, [time refinement](../proto/amtflow/shatter/front3_time_check.py), nonfinite exits and replay on both hosts. Record end-to-end timing separately from compilation and spatial throughput. Close with reproducible evidence or retain a concrete blocker. This is an engineering task, not physical admission.

**Frozen before integration.** Orchestrator, `cm-front3` on tosh and cake.
Require finite exact same-host equality of all 81 displacement and velocity
states on the original 33³ offset-8 fixture for both, left and right.
Require exact saved/reloaded velocities at stride 2, identical displayed
fields, and rejection of mixed backend/build inputs. Keep the existing
RK4 thresholds with NumPy as reference. Overflow must stop before publishing
a replay and retain the preceding state, step, site, field and recipe.
Time warm evolution and full compressed record separately from first build;
report performance without an acceptance cutoff. Stop on discrepancy.

**Passed on both hosts.** [Recipe and timings](../proto/amtflow/report/cm-front3/BACKEND.md).
Native and NumPy returned identical states at all 243 comparisons per host.
Compression now dominates the paired recording cost.
