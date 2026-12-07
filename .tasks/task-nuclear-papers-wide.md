---
id: task-nuclear-papers-wide
level: low
status: done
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

## Evidence

Host: gold (network-bound fetch, light generation; nothing heavy, so cake was not used). 2026-12-07.

- Commits: `fac6294` (generator, fetcher, `.gitignore` line), `5440f8f` (papers, manifest, index, data notes,
  spot check).
- Commands, from the repo root: `python3 -I nuclear/papers/fetch_decay_rads.py`,
  `python3 -I nuclear/papers/make_paper.py --all`,
  `python3 -I nuclear/papers/spot_check.py > nuclear/papers/spot-check.md`.
- Fetch: 13 992 requests (3 305 non-stable ground states × applicable types), 0 failed, all HTTP 200;
  18:15–19:22 UTC (4 000 s for the main run), 2 workers with a pause and backoff, User-Agent
  `nuclear-data-fetch/0.1`. Cache 102 MB (gitignored); [manifest](../nuclear/cards/data/decay_rads_manifest.csv)
  hashes re-verified, 0 mismatches. 7 431 responses had rows, 6 561 were code `0`. Peak memory of the fetch was
  not measured.
- Generation: 3 558 papers (about 86 MB), 14.6 s wall, 1.9 GB peak.
- ¹¹C: `make_paper.py 6 5` is byte-identical to `c11.md` (and to `nuc-6-5.md`). Its `NOTES` block moved to
  [notes.json](../nuclear/papers/notes.json).
- [Spot check](../nuclear/papers/spot-check.md): 10 random papers (seed 20261207) and then all 3 558 against the
  raw AME2020, NUBASE2020, ENSDF and `decay_rads` files: 0 failures. A deliberately altered half-life and a
  deleted γ row were both reported. Not covered: arithmetic rows, mass models, moments, β, electron and X-ray rows.
- Coverage ([index](../nuclear/papers/index.md)): 3 340 observed and 218 never observed; AME mass measured 2 550,
  estimated 1 008; ENSDF levels 3 356, γ 2 288; ground-state radiation rows 2 357 of 3 305 (α 644, γ 2 011);
  moments 937; charge radius 908.
- Data notes, nuclides per kind ([data-notes.csv](../nuclear/papers/data-notes.csv); none is a theory edge case):
  half-life NUBASE vs ENSDF >3σ 64, 1–3σ 141; Jπ differs 113; stability differs 10; radiation parent's
  half-life more than 1.5× from NUBASE 69; radiation parent at unknown offset X 152; isomer rows dropped 625;
  X-ray lines repeated in the γ response 1 387; γ without final level 222; API lost a limit operator 408; no
  ground-state radiation 733.
- API quirks handled: `decay_rads` mixes isomer parents with the ground state; the β⁻ header repeats `unc_me`.
- The [tracked ENSDF README](../nuclear/cards/data/ensdf/README.md) still says `decay_rads` was not fetched. It is
  outside this task's paths.
