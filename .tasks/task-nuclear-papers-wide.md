---
id: task-nuclear-papers-wide
level: low
status: in-progress
blocked_by: []
---

# Go wide: generate the per-nuclide paper for every nuclide we have data for

This is Binyamin's request: one paper per nuclide. The template and generator exist
([`nuclear/papers/`](../nuclear/papers/README.md), `853a867`): `make_paper.py` reproduces `c11.md`
exactly. Generalize it from ¹¹C-specific wording to every nuclide with an AME2020/NUBASE2020
ground state, measured data only, with the theory cells as empty slots.

1. **Decay radiation:** fetch IAEA LiveChart `decay_rads` (bp, bm, g, a, e, x as applicable) for
   every radioactive ground state. Be polite to the server: at most 2 concurrent requests, retry
   with backoff, cache under `nuclear/cards/data/raw/decay_rads/` (gitignored), and keep a
   committed `manifest.csv` with URL, fetch time, status, size and sha256, following
   [`nuclear/cards/data/ensdf/README.md`](../nuclear/cards/data/ensdf/README.md).
2. **Generalize `make_paper.py`:** the ¹¹C NOTES block becomes data-driven; ¹¹C must still
   reproduce byte-identically, or the diff must be explained as an improvement. Parent and
   daughter links come from NUBASE decay modes, and boundary-block references are generic (α, d,
   t, h).
3. **Generate `nuclear/papers/nuc-Z-N.md`** for all ground states and an index page. Spot-check 10
   random papers against the source data, and record the check.
4. **Report** coverage counts and data conflicts found (as data notes, not edge cases).

Stdlib only. Don't touch `nuclear/cards/site/`.

Done when the generator, manifest, papers, index and spot-check record are committed.
