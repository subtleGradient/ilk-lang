# Edge case: The ⁷Li M1 line in the text and in M04

**What holds up.** At `01ada1f`, M04 gives 430.514 keV for ⁷Be, within 1.45 keV of the 429.07 keV ENSDF value.

**The edge case.** M04 gives 454.646 keV for ⁷Li versus 477.595 keV in ENSDF (Tilley et al., 23-Aug-2001 snapshot), while Nuclear Geometry quotes 474.1 keV. The computed mirror shift is 24.132 keV versus 48.525 keV measured. See `Nuclear Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py:1977–1982,2437–2446` and `Nuclear Geometry/Nuclear Geometry.tex:1199,1318` at `01ada1f`. The full `03af72a` replay still prints 454.6/430.5 keV for ⁷Li/⁷Be.

**Reproduce.** `ilk-python -B nuclear/theory/machines/m04_a7_replay.py --m04 '/path/to/01ada1f/Nuclear Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py' --out /tmp/a7-replay.json`. See the [A=7 replay](../theory/results/gamma-a7-replay.md).

**The question.** What version or setting produced the 474.1 keV ⁷Li line?

**What we do meanwhile.** Use the pinned energies as the control and keep the closed-form B(M1) separate from a wavefunction transition calculation.
