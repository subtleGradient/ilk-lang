# Provenance: what kind of number is this?

Every value in the deck has exactly one **kind**. Each kind has a fruit, which is prefixed to the value wherever it is displayed, and a chart mark. The same fields are in the `kind` and `fruit` columns of `data/measured/properties.csv`. The definitions and mapping rules are in [schema.md §2](../schema.md#2-labels-and-kinds).

| fruit | kind | chart mark | what it is |
|---|---|---|---|
| 🍌 | measured | filled square | experiment, or an evaluation of experiments: AME/NUBASE without `#`, ENSDF evaluated values, plain NIST ASD values, the charge-radius table |
| 🥝 | systematics | filled diamond | evaluator estimate from trends of neighbouring nuclides: AME/NUBASE `#` (see [extrapolated](extrapolated.md)), NUBASE `#` J^π, ENSDF values the ENSDF worker flags as NUBASE systematics or unobserved |
| 🍋 | semi-empirical | filled triangle | semi-empirical value quoted by a data source (ASD `[ ]`) |
| 🍊 | theory-calc | filled circle | first-principles calculation quoted by a data source: ASD `( )`, including QED-grade hydrogen-like ionization energies, and ASD's calculated level names |
| 🍏 | binyamin-derived | hollow square | computed by a property machine from Binyamin's theory without this card's measured value |
| 🍍 | fitted | cross | a theory or model value that used this card's measured value of the same property, or whose fit set contained it (e.g. FRDM2012 masses flagged `exp_in_fit_base`) |
| 🍎 | conventional-model | ring | a published conventional model table (FRDM2012, HFB-24, BSkG3, WS4, DZ28, Skyrme and covariant DFT, …). The model name is always shown. |

Rules the viewer follows:

- **No chart puts two kinds on one colour scale.** The value view colours one layer only: one kind, and for theory one source. Every other cell shows the GAP colour (magenta), with a small dark mark for whatever other kind exists there.
- The shape tells the kind, so the chart reads without colour vision.
- In the difference view, the shape is the kind of the *observed* side, so "theory vs systematics" never looks like "theory vs experiment". A white cross marks cells where the theory value was fitted to that card.
- When a theory gives no uncertainty, the difference view colours by Δ, says so, and shows no z-score.

Warnings (`warning` column, ⚠ on pages) mark rows that need care:

- mean-field-only HFB tables that are *not* the published mass models (`*-HFB-meanfield`);
- odd-A or odd-odd model entries whose source paper could not be identified;
- local corrections trained on measured masses (`+RBF`);
- Binyamin values whose *uncertainty* (not value) was calibrated on that card's measured value. On those cards z is not an independent test.

**Sureness** (`sureness` column) is a coarse grade built only from what the source states: limit or tentative flags, the systematics kind, and the size of the stated 1σ relative to the value. It says nothing about how many experiments agree. The bands are in [schema.md §4b](../schema.md#4b-rel_unc-and-sureness).
