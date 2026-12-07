# Edge case: Which LOCV stress response applies to heavy anchors?

**What holds up.** Our Slater implementation of the #105 recipe is bounded over the variational width search. Its release gate reproduces the exposed ⁴⁰Ca equal-width control within 5 × 10⁻⁷ MeV on both grids. A fine-grid evaluation through 0i₁₃/₂ takes 1.36 s on one thread. The full-quartic forecast converged at 11 of 12 endpoints; one coarse ²⁰⁶Pb start failed.

**The edge case.** In our preregistered forecast using the `03af72a` STEP12 bank, the full quartic overbinds the five scored anchors by 89–1,058 MeV and underpredicts all five charge radii by 0.36–0.97 fm. Here are the RMS errors on identical open rows (five each, from AME2020 masses and Angeli–Marinova 2013 radii):

| Stress reading | Mass RMS (MeV) | Charge-radius RMS (fm) |
|---|---:|---:|
| Full quartic | 620.025 | 0.71272 |
| Scalar secant | 225.128 | 0.08873 |
| UNEDF0 control | 1.930 | 0.02313 |

Both variants use the species-pair mean stress minus the pair's own wake and clamp the stress argument to [0, 3.6]. The secant uses the vacuum and four-nucleon reference values of each channel; it is our scalar variant, not the exact M05 cluster contraction. At `03af72a`, `Nuclear Geometry/trefoil_05_supernucleon_periodic_ladder.py:293–316` gives the reference stresses and the clipped full polynomial; `Nuclear Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py:437–469` gives the sampled load range. The numbers above are open-row diagnostics; the lockbox remains sealed.

**Reproduce.** `ilk-python -B nuclear/theory/machines/anchor_forecast_score_nonlockbox.py nuclear/theory/results/anchor-forecast-predictions.json /tmp/anchor-score.json`. Predictions were frozen in `659d9b2` before scoring; see the [forecast results](../theory/results/anchor-forecast.md) and [release checks](../theory/results/anchor-slater-scale.md).

**The question.** Which stress response should the heavy Slater anchors use: the quartic with M05's [0, 3.6] clamp, the scalar secant, or a different prescription for stresses beyond that range?

**What we do meanwhile.** Retain both frozen readings and their scores. The smaller secant residual does not change the preregistered verdict.
