---
id: task-nuclear-calc-ilk-alphagas
level: low
status: pending
blocked_by: ["task-nuclear-cards-alpha-gas-3b"]
---

# Port the alpha-gas hyperradial solver to ILK as a model-neutral tool

Recommended by the [hlike port report](../nuclear/ilk-machines/README.md): the last alpha-gas batch
took 78 min on tosh. The variant runs the gates require (pairwise, ΔK_Pauli, spectator,
three-α term, box and mesh refinements) multiply that. Take V(R) as an input array, so one kernel
serves every variant. This is the first port checked against an explicit numerical tolerance
instead of bit-exact agreement (gate 3). It is a tool, not a result: alpha-gas fails its held-out
trend. Waits for the 3b worker to release `nuclear/theory/machines/alpha_gas*.py`.

Done when the package passes `align` and `check` on cake and tosh within a stated tolerance of the
Python reference, with gas and wall time per variant recorded in [`nuclear/ilk-machines/README.md`](../nuclear/ilk-machines/README.md).
