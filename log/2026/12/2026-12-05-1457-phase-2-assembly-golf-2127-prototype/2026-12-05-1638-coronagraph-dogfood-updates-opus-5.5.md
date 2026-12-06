Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5|coronagraph: ideation methods]]

# Coronagraph dogfood: updates from running the skill on itself (opus-5.5)

- Date: 2026-12-05 16:38
- Model: claude-opus-5-5 (suffix `opus-5.5`)
- Seed (user): "once you're done running coronagraph on coronagraph; update @.agents/skills/coronagraph/ with
  whatever insights are least unlikely to result in better coronagraph results"
- Rule for inclusion: a change goes in only if something observed in the run supports it. The finder chart
  and decay logs it cites are in the run bundle linked above.
- Mid-run note: at 15:20, while the run was going, the skill's sky format was switched from JSON to TOML
  (`sky.toml`, `example-sky.toml`, `tomllib`, Python 3.11+). None of this run's lanes did it, and the run
  itself kept using `sky.json`. The updates below build on the TOML version. All three scripts read both
  formats.

## Changes, strongest evidence first

| # | Change | Where | Evidence from the run |
|---|---|---|---|
| 1 | Add a fourth survey region, **neighbors**: professions that do the same job under another name. Add an optional **spot surveyor** between rounds when satellites cluster in an unsurveyed region. | SKILL.md (roles, regions, sizes, Steps 2 and 8); 02-lane-prompts.md | 58 of 115 round-1 glimpses were satellites, mostly service design, market research, and civic participation. In round 2, 15 of 18 Binary Star glimpses landed one ring further out, in design research. A mid-run spot survey added 30 stars. |
| 2 | **`darkness.py` v2:** always rank the least-visited dark sides. Count `?` as half a mismatch over all slices, and list wildcard stars. List **thin** cells as well as empty ones, with at most K per slice. Skip one-star artifacts (threshold adapts to sky size). | scripts/darkness.py | The broad sky had no fish-water edge, so observers had no targets. All four empty cells sat on the rarest slice in round 1, and the round-2 empty cells were all one-star artifacts of S19. 62 of 115 glimpses had a `?`-heavy star among their nearest. The round-2 spectroscopist had to compute thin cells by hand; v2 reproduces them (for example, handed-off generator × status inversion, 1 observed vs 9.7 expected). |
| 3 | **Spread the aims.** No slice side may be targeted by more than two lanes. Stacks must come from different aims; convergence caused by aims is a cluster. | SKILL.md Step 6; 01-filters.md; 03-decay-and-glare.md | 68 of 115 round-1 glimpses landed on S11 tails, where every empty cell pointed. The spectroscopist judged stacks A, B, C, and K partly aim-driven. |
| 4 | **Mask everything seen** in later rounds, candidates included. A new script, `next_round.py`, builds the sky and the seen-glimpse list. | SKILL.md Step 8; scripts/next_round.py | Even with round-1 candidates masked, 8 of 54 round-2 glimpses were echoes, and stack D was re-found three times. Without the mask, round 2 would have spent more of its quota there. |
| 5 | **Specimens needn't be documents.** The whimsy contract now allows what someone does, hears, or touches, a floor plan, or a sound. | SKILL.md (whimsy contract) | All 169 specimens were written records (paperwork as legitimacy). The round-2 spectroscopist traced part of this to the fenced-specimen requirement. |
| 6 | **Filter fixes:** Wide Field forbids concealment as a substitute; Binary Star's seed stars must share no institution; Empty Cell drops the diagonal mirror quad; Fish-water Flip falls back to the least-visited sides. | 01-filters.md | 19 of 19 Wide Field glimpses carried a withholding clause, and 6 or more acted on people who didn't know. Both Binary Star seeds were "a house", and the house appeared in 18 of 18 glimpses. 4 of 4 mirror quads decayed. |
| 7 | **Embers go to a filter that changes who or what the idea is built around.** | SKILL.md Step 8; 03-decay-and-glare.md | 4 of 9 relit embers survived. The ones that changed only the trigger fell back into their source glimpse (Port Idea Tables, Counterparty Reconciliation). |
| 8 | **Name the substrate.** Avoid glare as a phrase, not the substrate. | 01-filters.md; 03-decay-and-glare.md; SKILL.md Step 6 | Agent-run methods appeared in 2 of 115 round-1 glimpses and in 8 of 54 round-2 glimpses once an aim named them, with no "AI-powered" glare. |
| 9 | **Prior art first; distance only points.** Echoes are flagged. | 03-decay-and-glare.md; 02-lane-prompts.md | Satellites sat at distance 5 (Slack Gauge), and so did a hallway (Reference Swap). |
| 10 | **Vary the test-bed** when the unit is a procedure. | SKILL.md Step 6; make_requests.py (`testbed`) | Almost every specimen ran on a consumer or civic brief (kettles, bus stops, clinics), and none on maths, science, or software. |
| 11 | **Spectrograph hygiene:** resolve `?`s, no duplicate dark meanings, swap when the lit side is tails. | SKILL.md Step 4; 02-lane-prompts.md | S1 and S14 both claimed "the category" on tails, which made placement hard. S15 ended up lit on tails. The spot-survey pass resolved 60 of 62 `?`s. |
| 12 | **Ship the request generator,** `make_requests.py`: it pastes the contract verbatim, looks up filters, and refuses ranker mentions. Also add the steered-round recipe. | scripts/; 04-handoff.md | The controller's ad-hoc generator was lost when the scratchpad was wiped mid-run. The next run needs a steered round. |

## Left out (not enough evidence it would help)

- **Capping the quota.** Lanes returned 17–31 glimpses against a quota of 12. The spectroscopists handled
  115 and 54 well, so there was no evidence of harm.
- **The suggested slices** "awareness" and "S11 split". These belong to the category, not the instrument.
- **A cross-lineage requirement for lanes.** Stacks are weaker within one lineage, but choosing models isn't
  something this skill should do on its own. The finder chart now states the lineage instead.

## Verification

- `darkness.py` v2 runs on `example-sky.toml` and on the run's JSON skies. Its new sections reproduce the
  round-2 spectroscopist's hand-computed thin cells.
- `next_round.py` rebuilt the run's round-2 sky (248 stars, names identical) as TOML, which reads back
  cleanly.
- `make_requests.py` dry runs pass, its guard rejects an unknown filter and any ranker mention, and the
  changed whimsy contract flows through verbatim.
- Every table in the skill files has consistent columns. SKILL.md is 397 lines.
- The run used the v1 instrument throughout; a copy is kept as `.darkness-v1-as-used.py` in the run bundle.
