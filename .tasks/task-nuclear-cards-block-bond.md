---
id: task-nuclear-cards-block-bond
level: low
status: done
blocked_by: ["task-nuclear-cards-theory-map"]
---

# Chart-wide block-bond machine (binding, radius)

Partition every (Z,N) into blocks; preregistered leave-out; compare with liquid drop, published models and AME2020 # estimates. Done when the prereg commit precedes the comparison, derived JSON is written, and
[`nuclear/theory/results/block-bond.md`](../nuclear/theory/results/block-bond.md) reports held-out metrics with the assumptions that drive error.

## Evidence (documented failure)

Prereg `2d7d9fa` before comparison. [`nuclear/theory/results/block-bond.md`](../nuclear/theory/results/block-bond.md): 10,618 nuclides in
10.5 s. Zero-parameter BB-0 rms 44.8 MeV vs fixed liquid drop 14.6 on 2,548 AME2020 masses;
9-parameter BB-fit held-out 23.4 vs 5-parameter refit liquid drop 3.7. Radii 0.87 fm rms
(nuclei at ~half density). Only possible edge: A≤19 excluding input nuclei, rms 7.1 vs 9.5–11.7,
median no better. Drivers: four-point linear α–α potential (missing Coulomb tail, 176 MeV in
208Pb), constant contact energies, one 4.20 fm lattice. Light-nucleus agreement partly circular
(A26). Bond counting may be the wrong design if Module 05's core ladder is intended (Q7–Q9).
