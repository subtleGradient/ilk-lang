# Edge case: M04 places the Hoyle state below breakup and ¹³C above it

**What holds up.** The unmodified full M04 run at `03af72a` reproduces the earlier focused Hoyle result and gives E(⁴He) = −28.243249 MeV.

**The edge case.** The Hoyle root is −87.530 MeV, **2.800 MeV below** the model's 3α threshold of −84.730 MeV, where the measured state is **0.3794 MeV above** threshold (ENSDF Kelley 2017 excitation, AME threshold). Its excitation is 4.758 MeV versus 7.654 MeV measured and 7.466 MeV in the docstring. In the same run, E(¹³C) = −90.814 and E(¹²C) = −92.288 MeV give S_n = −1.474 MeV, so the capture row prints −1473.9 keV versus its measured reference of +4946.1 keV. See `Nuclear Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py:22,1895–1908,2389–2390,2444–2456`.

**Reproduce.** From the pinned upstream checkout, `python3 'Nuclear Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py'`. See the [M04 section of the replay audit](../theory/results/m05-final-audit.md#m04-at-03af72a).

**The question.** Which coupled-K calculation should serve as the V3.4 Hoyle reference: the lowest root printed at `03af72a` or a different state selection?

**What we do meanwhile.** Keep both thresholds as replay residuals and omit the negative-energy capture row from the photon-line catalogue.
