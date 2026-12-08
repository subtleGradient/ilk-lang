<!-- openai/gpt-6.2-astra#xhigh · audit · ses_db0712ffeffexkMqElCACgi3FI · 303 s -->

**Keep trinucleon form factors first and mirrors timing-only. Change the neutron–proton item from “build” to “independently replay.”** I ran the proposed scattering test without refitting. The interaction passes the first experiment’s accuracy screen, but its advantage over a table lookup does not replicate. There is also a dropped stop rule for the first-ranked calculator.

### 1. Blocking for neutron–proton promotion: the conventional comparison reverses on replication

I unpacked the pinned [M03 bank](../../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_03_part2_fewbody_quantum_a1_to_a5.py) (118–135) in read-only `python3 -c`, used the radial matrix coefficients at 274–304 and 336–355, and matched singlet and coupled triplet solutions at the last two mesh points to free Riccati–Bessel functions. The original grid reproduces \(a_{np}=-23.7400\) fm. At 155 keV the cross section is **11.0748 b** on that grid and **11.0636 b** with approximately half the spacing and twice the radius. That is a 0.10% numerical shift. The refined prediction is **2.63% high** against 10.78(12) b: it passes the 5% stop, but misses by 2.36 quoted uncertainties.

Using that refined grid, the published energy centers, and no floated normalization:

| Experiment | Rows | M03 median absolute relative error | ENDF/B-VII.1 | Within two quoted errors, M03 / ENDF |
|---|---:|---:|---:|---:|
| [Daub, EXFOR 14356002, April 2015](https://github.com/IAEA-NDS/exfor_master/blob/main/exforall/143/14356.x4) | 49 | **1.665%** | 1.730% | 45 / 43 |
| [Clement, EXFOR 10173003, December 2000 revision](https://github.com/IAEA-NDS/exfor_master/blob/main/exforall/101/10173.x4), 0.50110–0.63420 MeV | 56 | **3.078%** | 1.255% | 35 / 49 |

The comparator is the [NNDC ENDF/B-VII.1 neutron release](https://www.nndc.bnl.gov/endf-b7.1/download.html), `n-001_H_001.endf`, rev. 532 (2011-12-05), MF3/MT1, linear interpolation in this interval. Clement quotes **statistical** errors; Daub quotes total errors. Clement predates ENDF, so I do not claim it is an out-of-fit test for ENDF.

The Daub result is useful evidence for the interaction: the same-input zero-range control has **9.41%** median error. It is weak evidence for replacing ENDF. M03 is high on 47/49 rows; lowering all Daub central values by just the quoted 0.35% sample systematic reverses the ordering to **2.02% M03 vs 1.47% ENDF**. That is a sensitivity check, not a correction to the data. The odd-bank diagonal P-wave estimate and ENDF capture contribution are each under \(10^{-4}\) b at both endpoints. I did not fold the experimental energy resolution or independently replay the bound-state eigensolve.

**Disposition:** archive the point-energy scores, confirm with a second implementation and the resolution check, and keep the Daub physics pass distinct from the failed practical comparison on Clement. Neither experiment is now an unseen test. Do not spend a development day trying alternative interactions to recover those rows.

### 2. Blocking for trinucleon promotion: “report high-\(q\) errors” is not a stop rule

[Side B’s final plan](03b-astra-B-revision.md) required median relative error ≤25% on resolved \(q>1.75\ \mathrm{fm}^{-1}\) points **on each isotope**. The synthesis drops that requirement in favor of an all-row median, even at the practical gate. This changes what can qualify: a prediction exact on the first six of the ten [Collard Table II](https://www.osti.gov/servlets/purl/4621238) rows and wrong by a factor of two on the last four has **zero median error**. It can beat both Argonne medians while failing most of the high-momentum measurements. These are resolved signals, not upper limits.

Restore the high-\(q\) gate before solving, or explicitly restrict any success claim to the momentum range that passed. I support the synthesis’s choice of the uncontracted coordinate as primary: NG 820–823 warrants it, and the disagreement with M03 937–954 is disclosed. Also label using M01’s **free-proton finite-\(q\)** factor inside the nucleus as ours: NG 740 changes the proton geometry in medium. That is not a reason to switch prescriptions after scoring.

**What survives:** the four-hour mirror pilot is appropriately limited to the draft kernel. For the 13.87-keV practical comparison, retain side B’s original **mean absolute error** plus numerical uncertainty from decreasing refinement shifts; signed mean errors can cancel between two pairs. The retirements stand. In particular, I checked the odd-moment CSV: **109/271** lower-branch signs are correct. The chart-wide objection is underdetermination at this pin, not proof of impossibility.

VERDICT: BLOCKING
