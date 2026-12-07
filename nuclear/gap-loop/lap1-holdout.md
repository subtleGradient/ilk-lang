# Gap loop, lap 1: holdout (validation) and second-observable scores

The one holdout opening for lap 1, made after the fixes were committed (`d9599a0`; ledger
`8434053`). Only the **random holdout** was scored: holdout.py says holdout and lockbox.py does not
list the card. **The lockbox was not opened.** Files: [before](lap1-ledger-holdout-before.txt)
(author settings) and [after](lap1-ledger-holdout-after.txt) (`--m05
lap1-work/m05-e32-p88-s18.txt --drop-unconverged`), each with CSV and JSON. The lockbox removed 134
cards that holdout.py had put in holdout.

## What the lap-1 fixes did on holdout

Only M05 rows can change. The other calculators are untouched by numerical fixes.

| row (holdout cards) | before | after | dev, same row (before → after) |
|---|---|---|---|
| M05 core B, E_C3 (²⁸Si, ⁴⁰Ca) | rms 22.2, mean −13.9 | **rms 40.1, mean −35.8** | 31.0 → 16.6 |
| M05 core B, E_IE4 (²⁸Si, ⁴⁰Ca) | 16.1, −4.5 | **31.3, −26.7** | 38.0 → 21.6 |
| M05 ⁵⁶Fe B | +75.9 | **+32.9** | ⁵⁴Fe +62.5 → +19.5 |
| *second observable:* M05 core r_E (²⁸Si, ⁴⁰Ca) | 0.065, +0.052 | 0.078, +0.066 | 0.113 → 0.114 |
| *second observable:* Stage 3A ³⁹Ca hole | +1.32 | +1.32 | unchanged |

**Reading.** N1 (O(3) quadrature 4 → 32) is a convergence fix of the operator the author states,
and it is chosen by self-convergence, not by data, so it stays applied whatever the holdout says.
But its effect on gaps does **not** validate.

- **Dev improved; holdout worsened.** Dev cores improve, while the two holdout cores go from 14 MeV
  to 36 MeV under-bound.
- **Second observable:** core radii get slightly worse on both splits. The Fe step improves on both,
  because it inherits the ⁵⁶Ni core, which was the most over-bound at the author's grid.
- **The 22.2 MeV holdout "before" figure was partly a quadrature artefact,** like the dev ¹⁶O
  agreement.
- **What this says about M05.** With the operator converged, the per-nucleus scales that M05 names
  (M05 L846–854) do not give a systematic gap. They give scatter: **from +36 MeV (⁵²Fe) to −54 MeV
  (⁴⁰Ca) across the eight scored α-conjugate cores** (⁵⁶Ni is lockbox), with no trend in N_α. The model has no single correction to propose. Read as a
  description of nuclei, the M05 core ladder is not a calculator. It is a replay of chosen
  geometries, and with the integral done properly those geometries do not reproduce the energies.
  This supports the
  [anchor-Slater route](../../.tasks/task-nuclear-calc-anchor-slater-replay.md)'s variational
  scale choice (#105) over named scales.
- N2 (pair box) and N3 (resonance unscored) do not touch any holdout card.

## Cluster ranking on holdout (validation of the dev hypotheses, no fix involved)

| cluster | dev | holdout | conventional on holdout | holds? |
|---|---|---|---|---|
| **A** neutron-excess slope (BB2-0) | +40.6 MeV / unit I²A; rms 288.9 | **+41.6**; rms 288.5 (394 cards) | LD +1.45; LD rms 14.9 | yes |
| **B** α-many-body overbinding | α-gas mean −3.36; BB2-0 α-conj +6.8; M05 now scatter | α-gas: 0 scorable cards; BB2-0 α-conj (2) +3.0; M05 −35.8 | WS4+RBF 0.08 | **weakened**: the M05 leg is gone (N1); the α-gas leg has no holdout card |
| **C** moments, J = l−½ | 2.55 vs Schmidt 1.10 | **2.94 vs 1.23** (51 cards); l+½ 1.22 vs 1.55 | quenched 0.82 | yes, and stronger |
| **D** A = 3 too extended | ³H 23.9% | no holdout card (³He is lockbox) | | untested |
| (scope) H-like IE | 97 / 647 / 3034 ppm | 152 / 650 / 3087 ppm | QED | same scope gap |

## Lap 1 in training terms

- **Weights changed:** numerics only (N1, N2, N3). Free numbers added: **0**.
- **Validation gain on the target** (M05 cores): **negative** (rms 22.2 → 40.1, n = 2). On the Fe
  step it is positive (75.9 → 32.9, n = 1). n is tiny, so neither is a strong signal. The rule still
  applies: no physics line was opened this lap, so there is nothing to stop. **Do not build on the
  M05 named-scale cores in lap 2.**
- **Early-stopping note for M05:** any lap-2 fix aimed at M05 core energies (scales, IE4 vs C3
  column) would be fitting named configurations. Stop that line now.

## Choice for lap 2 (confirmed)

1. **T1-A** (pair immersion from the author's solver): cluster A validates on holdout (slope +41.6),
   it reaches 1518 dev / 394 holdout cards, and it costs 0 numbers. First step: evaluate
   `singlet_pair_eos` / `quasideuteron_eos` on a Σ grid up to about 1.2 at the converged 88 fm box.
   That is numerics, and on tosh.
2. **T1-D** (odd nucleon outside the anchor, two-body g_l): cluster C validates and strengthens on
   holdout (2.94 vs 1.23). 0 numbers.
3. **T1-B1** Saito projector, after the α-projector task. The α-sector evidence now rests on α-gas
   (dev only) and BB2-0 α-conjugates. Hold **T1-B3** (1 fitted exponent) until B1 has been
   validated.
4. **T1-C** waits for an upstream A = 3 export.

Forecasts to register when each change is applied are listed per proposal in
[lap1-proposals.md](lap1-proposals.md): the two-neutron drip line for Z = 10, 12 (T1-A), the ²⁸Si 7α
0⁺ analogue (T1-B), the ³H point-neutron radius (T1-C), and μ of odd-A ground states with J^π but no
measured μ (T1-D).
