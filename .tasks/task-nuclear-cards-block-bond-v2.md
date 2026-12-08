---
id: task-nuclear-cards-block-bond-v2
level: low
status: done
blocked_by: ["task-nuclear-cards-block-bond", "task-nuclear-cards-alpha-gas"]
---

# Block-bond iteration 2: full α–α curve and in-medium contacts

Replace the four-point potential with the V_BO(R) curve recomputed by the alpha-gas machine
(with its Coulomb tail), add the monograph's coordination-dependent contact energies, and
optimize geometry instead of one greedy lattice. New prereg before comparison. Write `in_fit` /
`unc_calibrated` per value (schema §7) so z-scores are not flagged wholesale. Done when
held-out rms is reported against the same comparators as v1.

## Evidence (documented failure, worse than v1)

Prereg `7d4878f`. BB2-0 (zero fitted) rms 288 MeV on 2,548 AME2020 masses (v1 44.8, fixed liquid
drop 14.6); BB2-fit (5 params, out of sample) 27.6 vs refit drop 3.7; post-2020 blind 216 / 21.2.
No neutron drip line (slope +38.9 MeV vs (N−Z)²/A). Only gain: α-only nuclei to 40Ca within
+0.3–5.3 MeV unfitted. Causes: NG-calibrated immersion contacts curve upward beyond their
light-nucleus range (−988 MeV in 208Pb); annealing exploits it; soft-core α–α lets blocks stack.
Post-hoc cap gives 37.5 (not adopted). Optimizer cache (24 MB) git-ignored; copies in ~/bb2 on
tosh and cake. Model file hash changed after prereg for a speed-only update (1e-13 MeV match).
Results: [block-bond-v2](../nuclear/theory/results/block-bond-v2.md).
