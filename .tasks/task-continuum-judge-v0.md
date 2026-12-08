---
id: task-continuum-judge-v0
level: low
status: done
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

- **Frozen in commit `b72c2dd`** (2026-12-08), before any plate existed: no `plates/` directory or plate file was present at the commit. Files: [`judge-v0.toml`](../proto/clebsch/print/judge-v0.toml) (every number and name), [`judge.py`](../proto/clebsch/print/judge.py) (executes it, pure Python, no NumPy), [`selftest_judge.py`](../proto/clebsch/print/selftest_judge.py). Judge identity `judge-v0:83fba00d9cc93f05` (sha256 of judge.py + toml, first 16 hex).
- **Splits** import `nuclear/gap-loop/lockbox.py` and `holdout.py` by path through `importlib`. The lockbox overrides holdout.py, as lockbox.py's docstring says.
- **Reference counts** from `python3 proto/clebsch/print/judge.py counts`. These are counts only; no lockbox or holdout value was printed or inspected.

  | Axis | Total | dev | holdout | lockbox |
  |---|---|---|---|---|
  | ZN (nuclides) | 2,548 | 1,518 | 394 | 636 |
  | A (most-bound isobar per A) | 266 | 187 | 54 | 25 |

- **Choices the task left open, now frozen in the toml:**
  - The podium runs once per axis. ZN plates are also read on the A axis at the reference's most-bound isobar, so they can sit on the A podium. A plates never enter the ZN podium.
  - The bootstrap is paired, over cells both plates scored. It draws `random.Random(0).choices(d, k=n)` fresh for each (plate, best) pair, with d = e²_plate − e²_best. The best plate is the lowest lockbox MSE (ties go to the smaller id).
  - Podium coverage counts only cells that are scored, meaning covered and not `in_fit`. Consequence: a table such as FRDM that flags its AME-fitted lockbox cells `in_fit` can reach the podium only if at least 90% of lockbox cells are unflagged.
  - In description length, k is the plate JSON's `strokes` total. n and σ̂_r use every covered cell on the plate's axis, across all splits and including `in_fit` cells. σ_values is the population standard deviation of the reference on that axis.
  - `in_fit` cells still count on dev.
- **Self-test** (`python3 proto/clebsch/print/selftest_judge.py`, 0.13 s). It uses a synthetic 257-cell reference (154 dev, 39 holdout, 64 lockbox) and eight synthetic plates written to a temp directory as CSV + JSON. It reads no real value and no model plate. Result: **ALL OK** on 25 checks:
  - **Podium.** Two plates with equal lockbox MSE by construction share the podium (p = 0.505 and 1.000). A worse plate (p = 0.000) and the exact ±100 keV plate (p = 0.000) are off it. A perfect plate at 0.67 lockbox coverage is not eligible. The scores repeat on a re-run. `bootstrap_p` gives 1 for all-zero d, 0 for all-positive d, and 0.2–0.8 for symmetric zero-mean d.
  - **Description length.** The ±100 keV plate gives 2393.599 bits, equal to 32·5 + 257·log₂(413.3). An empty plate has ratio exactly 1. Uncovered cells cost raw bits. Residuals of 0 or 0.1 keV cost 0 bits (the clamp).
  - **`in_fit`.** A lookup plate whose holdout and lockbox cells are all `in_fit` scores 0/39 holdout and 0/64 lockbox, but 154/154 on dev. Wrecking its `in_fit` values by 9×10⁵ keV leaves holdout, lockbox and podium identical. Description length still rises (3088 → 5536 bits).
  - **A axis.** A plate set 10 keV above the most-bound isobar reads 10.0 keV RMS on every split. A ZN plate projected to A keeps its own residual (MSE 10⁴).
- The first draft of the self-test had two failures. They were synthetic draws that happened to sit 2.2–2.6σ apart, not judge bugs: the bootstrap was checked against z-scores on five seeds. The "equal" cases were then made equal by construction; the judge was not changed.
- `nuclear/cards/build/ensure.py` was not needed. Every file the judge reads (`nuclides.csv`, `ame-nubase-radii.csv`, `post2020_masses.csv`, `post2020_other.csv`) is tracked.

