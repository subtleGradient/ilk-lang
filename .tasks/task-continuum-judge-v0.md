---
id: task-continuum-judge-v0
level: low
status: pending
blocked_by: []
---

# Freeze judge v0 before any plate is scored

Write and commit `proto/clebsch/print/judge-v0.toml` and `proto/clebsch/print/judge.py` **before** the continuum plate is drawn (fair-fight rule 4).

**Reference.** Ground states in `nuclear/cards/data/measured/nuclides.csv` with A ≥ 2 and a measured binding per nucleon (label `measured`, not `#`).

**Splits.** Reuse the frozen rules already committed in lane/nuclear:
- `nuclear/gap-loop/lockbox.py` decides **lockbox**: the edges of each isotope chain, plus post-2020 cards.
- Otherwise `nuclear/gap-loop/holdout.py` decides **dev** or **holdout**.

**Plate format.** `plates/<id>.csv` with columns `card_id,Z,N,A,value_keV,unc_keV,in_fit`, plus `plates/<id>.json` carrying:
- id, label, family;
- strokes, with its breakdown;
- `fitted_on`, `axes` (`ZN` or `A`);
- `compute_s`, provenance.

**A-axis projection.** A plate on the `A` axis is compared, at each A, with the most-bound measured isobar.

**Scoring rules, written down before use.** The loss is the squared error of B/A in keV.
- **Podium (v0):** among plates covering at least 90% of the lockbox's comparable cells, a plate is on the podium if the bootstrap probability (2,000 resamples of cells, seed 0) that its MSE ≤ the best plate's MSE is at least 0.05.
- **Description length (bits):** 32·k + n·max(0, log₂(4.133·σ̂_r / 1 keV)). Uncovered cells cost raw bits, where raw = n·log₂(4.133·σ_values / 1 keV). Report the ratio DL/raw.
- **Fairness:** cells flagged `in_fit` are excluded from that plate's holdout, lockbox and podium scores.

**Checked facts (2026-12-08):**
- `nuclides.csv` has 3,558 ground states. 2,548 of them have a measured binding per nucleon with A ≥ 2. Of the rest, 1,008 are `conventional` (AME `#` estimates) and 2 are blank.
- Filter on `kind == ground` and `binding_energy_per_nucleon_label == measured`.
- `lockbox.lockbox()` returns a set of card IDs: the two most neutron-rich and two most proton-rich measured nuclides of each Z chain, plus every card in `post2020_masses.csv` and `post2020_other.csv`.
- `holdout.side(card_id)` returns `dev` or `holdout`.
- Import both modules by path. Do not copy their rules.
- The judge is fairness-critical: give it to a careful agent, and have the files committed before any continuum plate exists.

## Evidence
