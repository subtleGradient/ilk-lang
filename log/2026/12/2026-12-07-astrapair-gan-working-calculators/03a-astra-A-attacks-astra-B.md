<!-- openai/gpt-6.2-astra#xhigh · attack · ses_db07f6656ffeymdqGZdmdSKlK7 · 294 s -->

**Move the trinucleon data check to first. The proposed deuteron calculator already fails its stop rule.** I would authorize a short independent replay of that negative result, not a development day or a new choice of charge operator.

### BLOCKING — #1 misses the second Abbott point by 10.60%, and loses to the same-operator control

I independently evaluated the specified fold in read-only Python. I unpacked the pinned [M03 bank, lines 118–135](../../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_03_part2_fewbody_quantum_a1_to_a5.py), solved its lines 274–310 as a two-channel block-tridiagonal system, and integrated the normalized \(u_d^2+w_d^2\), **without** the SRG replacement. For the nucleon factors I evaluated [M01, lines 469–591](../../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_01_part1_hadron_and_static_suite.py), using the threefold symmetry of its 1,080-panel charge problem. No Abbott value enters either calculation.

| \(q\) (fm⁻¹) | Proposed \(G_C\) | [Abbott et al., Table 1, v2 (2000)](https://arxiv.org/html/nucl-ex/0002003v2) | Residual / quoted uncertainty |
|---:|---:|---:|---:|
| 0.860 | 0.59220 | 0.627(11) | −3.16 |
| 1.150 | **0.42378** | **0.474(8)** | **−6.28** |
| 1.580 | 0.23682 | 0.289(6) | −8.70 |
| 1.740 | 0.18613 | 0.238(5) | −10.37 |
| 2.026 | 0.11685 | 0.160(5) | −8.63 |
| 2.030 | 0.11606 | 0.163(5) | −9.39 |
| 2.352 | 0.06445 | 0.100(4) | −8.89 |
| 2.490 | 0.04882 | 0.087(4) | −9.55 |

Three checks distinguish a physics miss from a coding discrepancy:

- The original grid gives \(E_d=-2.224570\) MeV, \(P_D=0.002454\%\), point radius 2.07884 fm and dressed slope radius 2.24296 fm. At \(Q^2=0.05\ {\rm GeV}^2\) my nucleon factors are 0.838195 and 0.022435, matching the [cake M01 replay, line 247](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_01_part1_hadron_and_static_suite.out) to its printed precision.
- At \(q=1.15\), the point-nucleon integral is 0.494593 and the dressed isoscalar factor is 0.856821. Their product is below the 10%-miss boundary, **0.42660**. Doubling the box to 48 fm and approximately halving the radial spacing gives **0.42347**: the shift is only −0.00030 and goes the wrong way for a rescue. Both lowest points also fail the separate two-uncertainty gate.
- Across all eight points, median absolute relative error is **24.38%**. Substituting just the plan’s analytic Hulthén wavefunction while retaining the **identical M01 factors** gives **10.18%**, and is closer on every row. Thus the miss is not merely a consequence of requiring competition against an empirically fitted nucleon form factor.

This rejects **this one-body fold**. It does not reject the trinucleon calculation, which uses different wavefunctions and an explicitly different charge prescription. The trust objection would be justified if, after this result, either side switched to bare factors, rescaled the deuteron radius, or dropped the second point and rescored Abbott as held out.

### MINOR — #2 need not wait for a Beck table

[Collard et al., HEPL-336 (1964), Table II, p. 28; published in 1965](https://www.osti.gov/servlets/purl/4621238) already supplies ten separated charge-form-factor rows per isotope from \(q^2=1\) through \(6\ {\rm fm}^{-2}\). I checked the table text: at \(q^2=4\), it gives **0.175(4)** for ³H and **0.1326(15)** for ³He. Both are resolved signals at \(q=2\ {\rm fm}^{-1}\), so the proposed high-\(q\) gate has something to score. Spend the half-day verifying transcription against the scan, units and normalization; do not cancel because Beck is unavailable. Reserve a separate experiment for replication. M03:727–735, 937–954 constructs a **proton-weighted** contraction; applying it to the neutron density too is our assumption, not something the slope test verifies, since \(G_E^n(0)=0\).

**What holds up:** #3 is now a timing pilot with separate accuracy and usefulness thresholds. I have no measured tile time to contradict it; keep the four-hour cap and call a budget stop *unresolved*. Retiring the chart-wide machines is also warranted: [block-bond v2 §2](../../../../nuclear/theory/results/block-bond-v2.md) reports 270.6 MeV lattice-only RMS even before continuous collapse. The immediate decision is therefore narrow: record the deuteron miss, proceed with the trinucleon benchmark, and time mirrors before funding them. Do not count the retired deuteron fold as a third live candidate.

VERDICT: BLOCKING
