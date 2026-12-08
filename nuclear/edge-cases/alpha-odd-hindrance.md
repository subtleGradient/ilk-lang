# Edge case: Stage 4A α half-lives for odd parents

**What holds up.** The M05 `03af72a` WKB function replays all five published demos to print precision. With measured Qα and a frozen extension of the printed G assignments, it gives finite predictions for all 637 non-demo emitters in our roster.

**The edge case.** `Nuclear Geometry/trefoil_05_supernucleon_periodic_ladder.py:1652–1680,1696–1705` has no emitted α angular momentum or odd-particle hindrance input. On the evaluated AME2020/NUBASE2020 roster, the RMS log₁₀ partial-half-life error is 1.249 dex on 304 odd-A emitters and 1.663 dex on 134 odd–odd emitters, against Royer's 0.717 and 0.810 dex on the same rows. M05's even–even RMS is 0.676 dex (184 emitters); Royer gives 0.750 with ⁸Be but 0.421 without that light extrapolation (M05: 0.674).

**Reproduce.** `python3 -B nuclear/theory/machines/alpha_chartwide_score.py` scores the committed forecast. See the [chart-wide result](../theory/results/alpha-chartwide.md) for the run command and evaluated inputs.

**The question.** What hindrance term, if any, is intended in Stage 4A for decays of odd-A and odd–odd parents?

**What we do meanwhile.** Preserve the unchanged WKB score conditional on measured Qα and keep Royer as the conventional control.
