---
id: task-nuclear-cards
level: medium
status: done
blocked_by: ["task-nuclear-cards-measured", "task-nuclear-cards-theory-map", "task-nuclear-cards-sampler", "task-nuclear-cards-ensdf", "task-nuclear-cards-atomic", "task-nuclear-cards-models", "task-nuclear-cards-block-bond", "task-nuclear-cards-alpha-gas", "task-nuclear-cards-block-bond-v2", "task-nuclear-cards-post2020", "task-nuclear-cards-weird", "task-nuclear-cards-cluster-rotor", "task-nuclear-cards-odd-block-moment", "task-nuclear-cards-ilk-port", "task-nuclear-cards-alpha-gas-3b"]
---

# A deck of cards for every pattern of stuff, measured vs derived

See [the card contract](../nuclear/cards/README.md). Breadth first: a full
proton×neutron map plus atoms, ions, antimatter, exotic atoms and states; random
weighted sampling for deep dossiers; one property machine per property filling
derived values from Binyamin's theory. Show gaps and observed−derived differences.
Done when the site renders the full map with measured values and gaps, at least
one property machine fills derived values chart-wide with calibration error, and
sampled dossiers exist. Further machines get their own low tasks as they start.

## Evidence

Closed 2026-12-07. All 15 blockers are done. The two still-pending card tasks, `-stories` and `-stories-video`,
are not blockers.

- **Full map with measured values and gaps.** The site was rendered headlessly on gold:
  `chromium --headless=new --window-size=1600,2400 --virtual-time-budget=8000 --screenshot file://…/nuclear/cards/site/index.html`
  (local build from Dec 6 23:30; `site/` is generated and gitignored).
  - The page shows the whole proton×neutron chart: 13362 nuclide ground-state cards, including model-only cells,
    plus 2286 other nuclear states and 9892 non-nuclide cards (atoms, ions, antimatter, exotic).
  - Every value carries a provenance mark. GAP cells are shown in magenta.
  - The per-property coverage table counts each kind separately. For binding_energy_per_nucleon: measured 2548,
    systematics 1008, binyamin-derived 10618, fitted 10618, conventional-model 13348.
  - There are 25540 card pages under `site/card/`. Example: the `nuc-26-30` (⁵⁶Fe) page puts the measured
    8790.3563±0.0048 keV beside block-bond-binding's derived 8649.5±287.5 keV and the conventional models.
    That makes the observed−derived gap visible.
- **Chart-wide property machine with calibration error.** `data/derived/block-bond-binding.json` gives
  binding_energy_per_nucleon for 10618 nuclides, labeled derived at upstream rev d2bda8d83b with 0 fitted
  parameters. Its uncertainty is the per-A-band q68 of |B_model − B_AME| over all 2548 measured cards.
  `block-bond-v2-*` (10646 values, 2-fold hash-split calibration) and `block-bond-radius` (10618) are also
  chart-wide. Caveat shown on each card: unc_calibrated_on_card, meaning the v1 bands include the card's own
  measured value.
- **Sampled dossiers.** 896 files in `nuclear/cards/dossiers/`, all tracked in git. Draw logs are in
  `nuclear/cards/samples/draws-*.csv`.

Defect found, outside these criteria: a clean tree cannot rebuild the site because the model raw manifest is
gitignored. On cake the `closeout` lane's build.py failed in `ensure_models`. This is filed as
`task-nuclear-cards-models-manifest` (low, not a blocker of this task).
