---
id: task-nuclear-cards-block-bond-v2
level: low
status: in-progress
blocked_by: ["task-nuclear-cards-block-bond", "task-nuclear-cards-alpha-gas"]
---

# Block-bond iteration 2: full α–α curve and in-medium contacts

Replace the four-point potential with the V_BO(R) curve recomputed by the alpha-gas machine
(with its Coulomb tail), add the monograph's coordination-dependent contact energies, and
optimize geometry instead of one greedy lattice. New prereg before comparison. Write `in_fit` /
`unc_calibrated` per value (schema §7) so z-scores are not flagged wholesale. Done when
held-out rms is reported against the same comparators as v1.
