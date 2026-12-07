---
id: task-nuclear-cards-measured
level: low
status: done
blocked_by: []
---

# Measured layer and site for the card deck

Schema, build scripts, `data/measured/`, shared `notes/`, and the static site
(grid + card pages + per-property gap maps). Done when the site builds from a
script and every NUBASE2020 ground state and isomer has a card.

## Evidence

`python3 -B nuclear/cards/build/build.py` (stdlib, sha256-pinned AME2020/NUBASE2020 incl. new
rct1.mas20.txt `e6ba1d22…`) builds `data/measured/properties.csv` (135,154 rows incl. ENSDF and
atomic layers), `ame-nubase-radii.csv` (109,975: 90,807 measured, 19,168 systematics), coverage
and comparison CSVs, 23 shared notes, and a minimal site (12,174 card pages, git-ignored,
~4 s rebuild). All 5,843 NUBASE rows (3,558 ground, 2,285 isomer/level/IAS) have cards; 2,548
measured B/A equals the atlas count; spot checks 1H, 12C, 208Pb, 7H, 180Ta-m1 match raw lines.
Open: ENSDF placeholder cards for 244–254U; `frg` Jπ flag meaning unknown; method per value not
recorded in source files.
