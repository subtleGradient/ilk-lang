---
id: task-nuclear-paper-template-c11
level: low
status: pending
blocked_by: ["task-nuclear-relativity"]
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

## Evidence

- [Template](../nuclear/papers/template.md), [¹¹C instance](../nuclear/papers/c11.md), [README with the
  generate-for-another-nuclide note](../nuclear/papers/README.md), and
  [make_paper.py](../nuclear/papers/make_paper.py) (stdlib). `python3 -I nuclear/papers/make_paper.py 6 5 | diff -
  nuclear/papers/c11.md` is empty.
- Decay radiation fetched 2026-12-07 (UTC) from IAEA LiveChart `decay_rads` for 11c, saved as
  `nuclear/cards/data/reference/iaea-decay_rads-11c-{bp,g,e,x}.csv`; `e` and `x` returned code `0` (no data).
- Data findings (in c11.md §10):
  - "¹¹N →p ¹¹C" in this task is not a decay path: ¹¹N p-decays to ¹⁰C (NUBASE2020 p=100, 585 ys).
    No NUBASE2020 state lists a decay ending on ¹¹C.
  - T½: NUBASE2020 20.3402(53) min vs ENSDF (cut-off 2011) 20.364(14) min, 1.6σ apart. Binyamin quoted ENSDF.
  - Branching: NUBASE2020 `B+=100`; ENSDF β⁺ 99.7669(25) % / ε 0.233(25) % (Binyamin's 99.75/0.25 is rounded).
  - ENSDF level 7400 keV 3/2+ below S_α has no energy uncertainty, lifetime or γ rows.
  - 9 ENSDF γ rows have no final level in the API; c11.md marks the energy-matched level as ours.
  - No A = 11 configuration in `cards/viz/`; no measured charge radius; no cited shell-model comparator on
    file yet (Cohen–Kurath named as candidate; web search was unavailable).

## Status: ready for Binyamin's review

The orchestrator posts the template to #112 in its daily digest. Remaining for Done-when: his review and
corrections, then the theory slots from his M04 Full-K ¹¹B/¹¹C run (list in c11.md §9).
