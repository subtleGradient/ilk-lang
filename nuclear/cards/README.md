# Cards: one card per pattern of stuff

Goal (Tom, 2026-12-06): a browsable deck covering every pattern that can exist,
with nuclei, atoms, ions, antimatter, exotic atoms and excited states each
getting their own card. Each card shows **what is measured** and **what Binyamin's theory
derives**, side by side, with the gap between them visible. Gaps are a
feature: the map must show what nobody has measured and what the theory has
not yet derived.

Breadth first. Weighted random sampling picks new cards to write up in depth
(biased toward patterns least unlikely to exist). "Property machines" fill one
property for every card at once from the theory.

## Layout and ownership (one writer per path)

| Path | What | Writer |
|---|---|---|
| [`schema.md`](schema.md) | card id grammar, property list, JSON shapes | measured-layer worker |
| `build/` | scripts that build measured data and the site | measured-layer worker |
| `data/measured/` | generated measured-property JSON, one record per card | `build/` scripts |
| `notes/` | shared footnotes: how each property is measured, sources, terms (linked, never copied onto cards) | measured-layer worker; others append new files only |
| `dossiers/<card-id>.md` | deep write-up of a sampled card from all sources | sampler worker |
| `samples/` | sampler script, seed, draw log | sampler worker |
| `data/derived/<machine>.json` | theory-derived values from one property machine | that machine's worker |
| `site/` | generated static HTML (grid, card pages, gap maps) | `build/` scripts only |

Theory analysis lives in [`../theory/`](../theory/).

## Labels on every value

- **measured**: published evaluation or experiment, with source, edition and 1σ uncertainty.
- **conventional**: a standard-physics estimate (e.g. a mass-model extrapolation), labelled with the model.
- **derived**: computed by a property machine from Binyamin's theory, labelled with the
  upstream revision, the machine, and any gap-fill assumptions we made. A value is
  "derived" only if its calculation does not take the measured value of that same
  property on that same card as an input. If it does, it is labelled **fitted**.
- **blank**: nobody has measured or derived it yet. Show it explicitly as a gap.

Gap-fills of the theory are ours, not Binyamin's. Each one is logged in
[`../theory/assumptions.md`](../theory/assumptions.md) and asked about in a
GitHub issue.
