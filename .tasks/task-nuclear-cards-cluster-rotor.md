---
id: task-nuclear-cards-cluster-rotor
level: low
status: done
blocked_by: ["task-nuclear-cards-theory-map"]
---

# Cluster-rotor machine (#3): deformation, 2+ energy, B(E2)

Done when the prereg commit precedes the comparison, derived JSON is written with per-value
`in_fit`/`unc_calibrated`, and the results file reports metrics against measured and conventional
comparators with the assumptions that drive error.

## Evidence (mostly failure)

Prereg `59bfe55` before reading E2 data (code hashes frozen). Rigid α-point rotor on alpha-bond
geometry, nothing fitted. B(E2) median |ln ratio| 1.02 vs FRDM2012 0.56, HFB-24 0.71, BSkG3 0.62
(β2→B(E2)); wins 5/15 against each. E(2+) median |rel err| 0.81, ~70% too low. Works only for
8Be, 12C (E within 20%), 20Ne and 24Mg B(E2). Drivers: rigid moment of inertia, oversized 4.2 fm
geometry (bare 12C B(E2) in NG implies 3.30 fm side), packing makes 40Ca/56Ni deformed and
52Fe/76Sr cubic. Two scorer bugs fixed after prereg, disclosed. Results file:
[cluster-rotor](../nuclear/theory/results/cluster-rotor.md).
