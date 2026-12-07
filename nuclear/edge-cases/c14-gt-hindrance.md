# Edge case: ¹⁴C β decay has unhindered one-body GT strength

**What holds up.** At `03af72a`, M04's exported ¹⁴C/¹⁴N ground states reproduce −99.00636/−100.89081 MeV and pass the tested breakup gates. Doubling the transition quadrature changes the reduced amplitude by less than 2.3 × 10⁻¹⁰.

**The edge case.** One-body GT between those five-configuration mixtures gives |M_GT| = 2.01274 and B_GT = 4.05114. ENSDF log ft = 9.040(3) implies an effective B_GT = 3.462 × 10⁻⁶, smaller by a factor of 1.17 million. With the ENSDF endpoint 156.475(4) keV, B_F = 0 and Σ = 0, M05 Stage 4B gives 1.83 days versus NUBASE2020's 5.70(3) thousand years. In `Nuclear Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py:2250–2289,2295–2339`, the ¹⁴C ground-state Hamiltonian uses `hc3`; the ¹⁴N ground-state Hamiltonian uses `hie4`. The rate formula is in `Nuclear Geometry/trefoil_05_supernucleon_periodic_ladder.py:1730–1736`.

**Reproduce.** `ilk-python -B nuclear/theory/machines/c14_gt_score.py` scores the frozen transition receipt; the [result](../theory/results/c14-gt.md) has the state and projection checks.

**The question.** For this 0⁺→1⁺ test, should the #106 nucleon spectator terms enter both ground-state Hamiltonians at full 3B+4B order, rather than the pinned C3(¹⁴C)/IE4(¹⁴N) split?

**What we do meanwhile.** Retain the pinned mixtures and one-body current as the frozen baseline. The failure does not distinguish a change in the states from a change in the axial current.
