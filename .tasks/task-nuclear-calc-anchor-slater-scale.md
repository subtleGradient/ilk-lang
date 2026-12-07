---
id: task-nuclear-calc-anchor-slater-scale
level: low
status: in-progress
blocked_by: ["task-nuclear-calc-anchor-slater-replay"]
---

# Make the Slater calculator reach ²⁰⁸Pb at fixed choices

From the [anchor-Slater results](../nuclear/theory/results/anchor-slater.md):
(1) add a cheaper two-body contraction for HO shells N ≥ 4 (current method: about 0.4 GB per width
pair for g9/2, about 13 GB for i13/2), validated bit-for-bit or to < 1 keV against the current
method on ¹⁶O/⁴⁰Ca/⁵⁶Ni; (2) add radial freedom to the orbitals (e.g. two widths per l, or a
Gaussian expansion), showing convergence; (3) time and memory per evaluation for a dummy
N = Z = 82/126 occupation on cake/tosh **without** computing or printing any energy for a reserved
anchor (⁴⁸Ca, ⁶⁸Ni, ⁷⁸Ni, ⁹⁰Zr, ¹⁰⁰Sn, ¹³²Sn, ¹⁴⁶Gd, ²⁰⁸Pb). For the timing, use a nonphysical
test occupation or discard the energy unread.

Done when the calculator scales to i13/2 within 8 GiB, with fidelity, convergence and cost
receipts committed.
