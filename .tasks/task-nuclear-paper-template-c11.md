---
id: task-nuclear-paper-template-c11
level: low
status: pending
blocked_by: []
---

# Draft the per-nuclide paper template on ¹¹C (Binyamin's pick)

Binyamin asked for one paper per nuclide and picked ¹¹C as the first template
([#112 reply](https://github.com/lilalittle/asymmetric-tensor/issues/112)). Start from the existing
dossier [`nuclear/cards/dossiers/nuc-6-5.md`](../nuclear/cards/dossiers/nuc-6-5.md) and the [card schema](../nuclear/cards/schema.md).
Add the sections he listed:

- architecture picture (2α ⊕ h, from `nuclear/cards/viz/`)
- full level scheme with γ cascades below S_α = 7.544 MeV
- parent/daughter links (¹¹N →p ¹¹C →β⁺/ε ¹¹B)
- half-life and branching per decay mode
- emitted particles with energies and intensities
- intermediate states the standard tables omit
- boundary-block references (⁴He, ³He)

Every number is tagged measured, computed or computed-then-tuned, with source. Theory slots stay
empty until his M04 Full-K ¹¹B/¹¹C run arrives; do not fill them with our own guesses.

Done when the template is committed, posted on #112 for his review, and his corrections are
folded in.
