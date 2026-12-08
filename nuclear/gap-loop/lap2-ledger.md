# Lap 2: development gaps before intervention

The [heavy-anchor score](../theory/results/anchor-forecast.md) is development
evidence for any change to stress. Restricting its `split_scores` to the
original **dev** IDs (⁴⁸Ca, ¹³²Sn, ¹⁴⁶Gd) is already sufficient:

| RMS on identical dev cards | quartic | historical secant | UNEDF0 | SLy4 |
|---|---:|---:|---:|---:|
| Binding (MeV) | 486.207 | 176.041 | 0.720 | 1.559 |
| Charge radius (fm) | 0.6552 | 0.0877 | 0.0289 | 0.0431 |

Source: `c77891b`, [per-card values, evaluation sources and uncertainties](../theory/results/anchor-forecast-score.json).
The five already-open anchors give the quoted 620/0.71 versus 225/0.089;
neither aggregate will be called validation here. The earlier
[dev-only block-bond ledger](lap1-ledger.md) independently shows the risk of
continuing a convex response: 288.9 MeV binding RMS vs 14.7 for Geant4 and
0.18 for WS4+RBF. These are two different functions. The heavy result alone
does not establish that any argument exceeded the bank's *tabulation* limit
3.6; the extrapolation is from the few-body **physical reference** to a
many-spectator environment.

## Ranking before a new calculation

Rank by expected *transfer* per added free number. For the zero-number tie
use the existence of a defined operator, independent observable and usable
roster; a numerical ratio with zero denominator is undefined.

1. **T1-A family, on the anchor-Slater calculator:** limit how strongly the
   four-body interaction responds to additional spectator load. Two dev
   observables, different mass ranges and a large existing secant ablation
   support testing one new continuation. Zero fitted numbers. Prefer this
   to running the literal block-bond pair substitution: that still leaves
   the triton/helion immersion and soft α-pair core undetermined.
2. **T1-D, two-body orbital current:** 0 numbers; broad coverage (458 dev
   moments), but the independent return is doubtful: the large-A limit is
   free Schmidt (1.43 μN overall vs 0.93 quenched). A spin-conditioned dipole
   formula does not itself specify the radial quadrupole matrix element.
   Defer rather than spend the second slot on a return toward the control.
3. **Correlate exported states:** potentially high transfer across density,
   moments and GT, but currently no single zero-number operator. The
   [extraction audit](../theory/results/corr-states-audit.md) needs both the
   ket's spectator load and the action on an incoming D wave. No preferred
   completion follows from the energy density. Wait for those answers.
4. **T1-B, Pauli/spectator repairs:** 0 for B1/B2; ≥1 fitted exponent for
   B3. The [projector and α-gas outcomes](../decision-records/calculator-planning-gates.md#outcomes-so-far)
   disfavor adding exclusion to the dressed pair and give no localized heavy
   gas state. The reported 2–14 MeV excess binding in free α geometries is
   a separate clue, not a determination of a missing force. Freeing the
   coordinates lowers variational energies by construction; the
   [independent-start checks](../theory/results/alpha-shape-gen-v2-replay.md)
   are still running. Do not infer an A-dependent counterterm from them.

Numerics first: the frozen anchor code has two-grid, two-start and dense/axis
[release checks](../theory/results/anchor-slater-scale.md). More radial
freedom lowers the energy; it cannot cure excess binding at a trial point.
Retain K=0 and check grid/start sensitivity on the new roster. One physics
change, no chart survey.
