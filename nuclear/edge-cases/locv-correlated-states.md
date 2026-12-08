# Edge case: Which correlated state should an M04 observable use?

**What holds up.** At `03af72a`, M04's ³H/³He energies replay at −8.287/−7.419 MeV. The same intrinsic one-body charge operator improves the Collard 1964 median errors from 23.91%/25.62% to 12.06%/5.34%, mostly through the radius. Argonne remains better (2.87%/4.51%).

**The edge case.** With free one-body magnetic couplings the exports give +2.79285/−1.91304 μN and 0% D-state for ³H/³He: the spin sits entirely on the odd nucleon. The like-current AV18+UIX benchmark gives +2.569/−1.749 μN (Pastore et al., PRC 87, 035503, Table III); measured moments are +2.978962460(14)/−2.12762531(3) μN (LiveChart ground-level rows). The ⁴He export reproduces −28.243249 MeV, but with the same intrinsic charge operator its first form-factor zero is at 22.65 fm⁻² (proton–neutron charge cancellation), versus a dip bracketed at 9.5–11.0 fm⁻² in the Frosch 1967 replot. At q² = 16 fm⁻², |F| is 0.000282 versus 0.009810 ± 0.000788 (digitized error bar). In `Nuclear Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py:331–388,458–469,1105–1116,1793,1960–1967`, the signed radial amplitudes exist inside the pair solve, but only their energy density is fitted, and the packet norm remains a Slater overlap.

**Reproduce.** `python3 -B nuclear/theory/machines/a3_moments_score.py --model nuclear/theory/results/a3-moments-model.json --out /tmp/a3-moments-score.json`. See the [moments result](../theory/results/a3-moments.md), [⁴He result](../theory/results/he4-ff.md), and [correlator audit](../theory/results/corr-states-audit.md).

**The question.** What ket-side LOCV pair operator is intended for observables on these projected packets, including its spectator-load rule and action on an incoming ³D₁ component?

**What we do meanwhile.** Keep the exported packets as the control; preregister any independently specified correlator as our extension and test it on an observable outside this set.
