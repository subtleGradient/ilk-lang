# Labels: measured, conventional, derived, fitted, gap

Every value on a card carries one label. The definitions are in the [cards README](../README.md#labels-on-every-value) and [schema.md](../schema.md#2-labels). In short:

- **measured**: a published evaluation of experimental data (AME2020, NUBASE2020, Angeli & Marinova, ENSDF, NIST, CIAAW) or a direct experiment, with its 1σ uncertainty. For masses this means "derived from experimental data by the evaluators", which is often a chain of reaction or decay Q-values rather than a direct mass measurement. See [ame-mass-evaluation](ame-mass-evaluation.md).
- **conventional**: a standard-physics estimate, not an experimental value. In AME/NUBASE these are the values printed with `#` (see [extrapolated](extrapolated.md)).
- **derived**: computed by a property machine from Binyamin's theory without using this card's measured value of the same property.
- **fitted**: as derived, but the calculation did use that measured value.
- **GAP**: nobody has measured it and no machine has derived it. Gaps are shown, never hidden or filled.

The difference column shows observed − derived. When at least one side has an uncertainty it also shows z = (observed − derived) / √(σ_obs² + σ_der²). A z computed against a *conventional* value compares theory with systematics, not with experiment.
