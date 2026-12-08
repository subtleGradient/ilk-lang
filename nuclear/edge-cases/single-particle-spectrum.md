# Edge case: Stage 3A single-particle ordering and splittings

**What holds up.** At `03af72a` the lowest-root rule gets all four ground-state spins around ⁵⁶Ni right, tying Universal Woods–Saxon. The neutron N = 28 gap is 6.74 MeV versus 6.40 MeV measured.

**The edge case.** Using the folded fields in `Nuclear Geometry/trefoil_05_supernucleon_periodic_ladder.py:1383–1396,1400–1453`, the known ¹⁷O inversion also appears in ¹⁷F. The model puts 1/2⁺ below 5/2⁺ by 0.815 and 1.056 MeV respectively; ENSDF puts it above by 0.871 and 0.495 MeV. The ¹⁵N/¹⁵O p-hole splittings are 4.04/4.24 versus 6.32/6.18 MeV, and the ⁴¹Ca/⁴¹Sc p₃/₂–f₇/₂ gaps are 1.10/0.73 versus 1.94/1.72 MeV. The latter compare different ℓ, not spin–orbit partners; in ⁴¹Ca the f-partner splitting is 6.67 MeV versus the 6.80 MeV spectroscopic centroid. At ⁵⁶Ni ± 1, the measured ground-state orbitals instead overbind by 5.8–8.0 MeV, with neutron/proton f splittings of 11.93/10.53 MeV versus 7.16/7.50 (Universal: 7.13/7.32). References are AME2020 separations, NUBASE2020 spins, ENSDF levels and Schwierz et al., arXiv:0709.3525, Table II for the ⁴¹Ca centroid. The scored energy MAEs are 7.10/2.96 MeV (ground orbitals/excitations), versus 1.10/1.42 for Universal.

**Reproduce.** `python3 nuclear/theory/machines/odd_spins_report.py nuclear/theory/results/odd-spins-forecast.json --score`. See the [¹⁶O/⁴⁰Ca replay](../theory/results/odd-spins-replay.md) and the [⁵⁶Ni forecast score](../theory/results/odd-spins-score.md).

**The question.** Is the same folded spin–orbit field intended for both particle and vacancy-hole roots, including an f doublet that straddles the ⁵⁶Ni closure?

**What we do meanwhile.** Keep the raw root ordering and the Woods–Saxon comparator in the scored record, without retuning the field on these cases.
