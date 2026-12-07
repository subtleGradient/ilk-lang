# Edge case: What sets the Stage 4B Σ for tritium?

**What holds up.** The M04 LOCV packets reproduce the ³H/³He binding energies and give a numerically stable one-body B_GT = 2.99526, close to Stage 4B's typed 3.

**The edge case.** M03 at `d2bda8d` gives B_GT = 2.89437; M04 at `03af72a` gives 2.99526 (strengths averaged over initial spin, with no g_A included). In `Nuclear Geometry/trefoil_05_supernucleon_periodic_ladder.py:1723,1730–1736` at `03af72a`, using the measured Q = 18.59 keV and the typed Σ = 0.18 gives 14.088/13.701 y with those strengths. Setting Σ = 0 gives 12.296/11.949 y, compared with the Stage 4B experimental input 12.32 y. The close 12.296 y is conditional: independently, corrected ft is 1076.16/1046.08 s versus 1134.6(3.1) s (Baroni et al., arXiv:1605.01620v3, Eq. 33, using Simpson 1987).

**Reproduce.** `ilk-python -B nuclear/theory/machines/gt_matrix_score.py`. See the [tritium score](../theory/results/gt-matrix.md) for the committed matrix-element receipts and definitions.

**The question.** What rule computes Stage 4B's Σ from the initial and final states before the half-life is known?

**What we do meanwhile.** Keep Σ = 0 and the published Σ as labelled sensitivity checks; the close M03 half-life is not a pass on corrected ft.
