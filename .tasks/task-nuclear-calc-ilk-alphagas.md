---
id: task-nuclear-calc-ilk-alphagas
level: low
status: stale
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

## Status: stale

Superseded by the [alpha-gas-3b results](../nuclear/theory/results/alpha-gas-3b.md) (`3649b7b`).
Our three-α force collapses ²⁰Ne/²⁴Mg. Binyamin's published repairs leave no localized state.
The biggest open caveat is that this solver averages the new terms over all configurations, so
the next step needs a different method (non-averaged hyperspherical terms, or M05's fermion kernel
at dilute sizes, as he suggests), not a faster port of this one.
