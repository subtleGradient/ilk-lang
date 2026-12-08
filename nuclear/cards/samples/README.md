# Sampler: weighted random draws over patterns of stuff

[`sample.py`](sample.py) draws card ids for deep [dossiers](../dossiers/). It is stdlib Python, seeded and reproducible, and each run writes `draws-<seed>.csv`. The `#` header lines in that file record the command and the SHA-256 of every input, so a draw can be replayed exactly.

```sh
# batch 1 (existence stratum only; replays exactly)
python3 -B nuclear/cards/samples/sample.py --seed 20261206 --n 16 --strata existence
# batch 2 (default mixture: 60 % existence, 40 % expensive)
python3 -B nuclear/cards/samples/sample.py --seed 20261207 --n 10
```

**Inputs:**
- [`../../atlas/ground-states.csv`](../../atlas/ground-states.csv): all 3,558 NUBASE2020/AME2020 ground states. Required.
- `../build/raw/nubase_4.mas20.txt`: the NUBASE2020 raw table (gitignored, owned by the measured-layer worker). Used for isomers and isotopic abundances. If it is missing, a 5-entry hand list of isomers replaces it, and the hash line says so; draws then differ.

**Card ids** follow [`../schema.md`](../schema.md) §1. That file arrived mid-session; the sampler's ids were migrated to it without changing any weights, so recorded seeds replay to the same patterns.
- `nuc-Z-N-m<i>` uses the NUBASE2020 state index `i`. NUBASE sometimes lists an *unobserved* "m" (systematics, `#`) below an observed "n", so `-m2` can be the only real isomer (example: [nuc-47-80-m2](../dossiers/nuc-47-80-m2.md)).
- Cluster states use `nuc-Z-N-L<k>`, the ENSDF adopted level index, looked up in `../data/ensdf/levels.csv` (for example `nuc-6-6-L2` is the Hoyle state).
- Ions are `ion-Z-N-q<c>` (`qm1` for an anion); Rydberg states are `atom-Z-N-ryd<n>`.
- Antimatter: `anti-hydrogen`, `anti-deuterium`, `anti-nuc-Z-N`, `anti-lambda-nuc-1-1` (antihypertriton).
- Exotic: `exotic-<kind>-nuc-Z-N` with the core as an embedded nuc id, e.g. `exotic-muonic-nuc-1-0`, `exotic-kaonic-nuc-2-2`, `exotic-lambda-nuc-1-2` (⁴ΛH), `exotic-lambda-lambda-nuc-2-2` (ΛΛ⁶He).
- Migrated dossier ids:
  - `exotic-hyp-LL-2-4` → `exotic-lambda-lambda-nuc-2-2`
  - `exotic-hyp-L-1-3` → `exotic-lambda-nuc-1-2`
  - `exotic-kaonic-2-2` → `exotic-kaonic-nuc-2-2`
  - `exotic-hyp-L-82-126` → `exotic-lambda-nuc-82-126`
  - `nuc-8-8-x6049` → `nuc-8-8-L1`
- **Metastable states** use `-e<k>` (NIST ASD level index): `atom-2-2-e2` (He 1s2s ³S₁, formerly `atom-2-2-2s3`) and `atom-38-50-e2` (Sr 5s5p ³P₀). **Still pending:** `atom-1-0-2s` (H 2S; its ASD index among the near-degenerate n = 2 levels was not checked) and `atom-70-101-2f7` (Yb⁺ ²F₇/₂).

## Two strata

Each draw first picks a stratum (`--strata`, default `existence:0.6,expensive:0.4`), then a category or subclass, then an item. Within a category, item weights are relative. The CSV records:
- `stratum`
- `category` (the subclass, for the expensive stratum)
- `p_draw`: the exact single-draw probability under the full mixture, before de-duplication
- `expensive_tags`: every expensive subclass the card belongs to, whichever stratum drew it

Draws are without replacement at the card level.

### Stratum 1: `existence` (default 60 %): least unlikely to exist, with a real tail

| Category | Weight | Population | Item weights inside |
|---|---|---|---|
| `nuclide_known` | 0.50 | 3,558 | Stable: 1. Finite T½: (log₁₀(T/s) + 9)/27, clipped to [0.05, 1] (10¹⁸ s → 1, 1 s → 0.33, 1 ns → 0.05). ×0.5 if the mass is from systematics. Floor 0.05 for no value or particle-unstable. |
| `nuclide_beyond` | 0.12 | 20,043 | k steps past the last NUBASE2020 isotope: 1/k² (heavy tail on purpose; neutron side to k = 120, proton side to k = 40). Z = 0 gives multineutrons. Superheavies Z = 119–173: exp(−(Z−118)/4) × Gaussian in N around 1.5 Z (σ = 6). |
| `isomer` | 0.08 | 1,841 | NUBASE "m"/"n" states, weighted by half-life as above. The 16 rows flagged `non-exist` are rejected when drawn (kept in the list so recorded seeds replay). |
| `ion` | 0.08 | 7,257 | Element weight 1 (Z ≤ 92) or 0.3. Isotope = most abundant, else longest-lived. Charge q = −2 (0.03), −1 (0.15), +q ∝ 1/√q, plus bumps for bare (+0.5), H-like (+0.4), He-like (+0.3). |
| `excited_atom` | 0.05 | 17,923 | Rydberg n = 10–2000 ∝ n^−1.5 for 9 laser-friendly elements, plus 4 metastable clock/2S states. |
| `exotic_atom` | 0.07 | 22 | Hand list. Weight 1 = observed and characterised; 0.6 = observed, barely or disputed; 0.3 = predicted and searched for; 0.15 = speculative. |
| `antimatter` | 0.05 | 12 | Same scale. |
| `hypernucleus` | 0.05 | 12 | Same scale. |

**Why:**
- Most draws should be cards that exist, so the deck isn't mostly noise. Half the mass goes to the measured chart, tilted toward long-lived states, because those are where measured properties exist to compare against.
- The `nuclide_beyond` tail (12 %) with 1/k² keeps "hydrogen with 100 neutrons" or "element 140" reachable, at about 10⁻⁶ per draw for H-101.
- The 1/k² tail is a choice, not physics. Real bound-nuclide counts past the drip line drop much faster, which is exactly why the gap is interesting.
- The non-nuclide categories get fixed shares so they appear in every batch of about 16.

### Stratum 2: `expensive` (default 40 %): expensive for conventional physics

This oversamples patterns where state-of-the-art theory is costly or struggles, and where a geometric/continuum theory might be cheap. There are ten subclasses with **equal weight** (1.0 each). Within a subclass, items keep their existence weight, so the stratum is still biased toward things that exist.

| Subclass | Members | Count |
|---|---|---|
| `abinitio_heavy` | known nuclides with A > 40 | 3,243 |
| `heavy_odd` | Z ≥ 50 and odd-A or odd-odd | 1,601 |
| `cluster_state` | hand list: ¹²C Hoyle 0⁺₂ and 2⁺₂, ¹⁶O 0⁺₂ and 0⁺₆, ²⁰Ne α + ¹⁶O band, ⁸Be, ²⁴Mg, ¹⁰Be | 8 |
| `halo` | hand list: ⁶He, ¹¹Li, ¹¹Be, ²²C, ⁸B, ¹⁴Be, ¹⁹C, ³¹Ne, ³⁷Mg, ²⁹F, ⁸He, ¹⁷Ne | 12 |
| `fission` | known Z ≥ 90 | 517 |
| `shape_isomer` | hand list (¹⁸⁶Pb, ¹⁸⁰ᵐTa, ¹⁷⁸ᵐ²Hf, ⁶⁸Ni, ³²Mg, ⁴⁰Ca, ⁷²Kr, ⁹⁸Sr, ¹⁸⁶Hg, ¹⁵²Sm, ²²⁹ᵐTh, the ²⁴²ᵐ²Am fission isomer at 2200 keV, 14.0(1.0) ms, SF ≈ 100 % per NUBASE2020), plus NUBASE isomers with E* > 1 MeV at ×0.3 | 567 |
| `superheavy` | known Z ≥ 104, plus beyond-chart Z = 119–126 | 484 |
| `dripline` | proton side: within 2 of the lightest known isotope, Z ≤ 93; neutron side: within 2 of the heaviest, Z ≤ 12; plus 1–2 steps past (×0.5) | 415 |
| `rprocess` | 26 ≤ Z ≤ 82, ≥ 6 neutrons past the heaviest stable isotope, T½ < 10 s | 405 |
| `exotic_hyper` | the exotic-atom and hypernucleus hand lists | 34 |

**Why equal subclass weights:** the subclasses differ in size by 400× (8 cluster states versus 3,243 heavy nuclides). Weighting by population would make this stratum almost all `abinitio_heavy`, which is the least specific reason for being hard.

`dripline` was first defined as "edge of the known chart". That caught ²⁷⁹Bh, which is not near any drip line, so the definition was narrowed before batch 2 was committed.

Each dossier drawn by this stratum, and every dossier with a specific tag, has a section **"Why conventional theory finds this hard / expensive"** with sources.

## Batches

| Seed | n | Strata | File |
|---|---|---|---|
| 20261206 | 16 | existence only (drawn before stratum 2 existed; replays with `--strata existence`) | [draws-20261206.csv](draws-20261206.csv) |
| 20261207 | 10 | 60/40 (3 expensive draws: ¹⁸⁵Po, ²⁸⁰Ds, ¹⁶O 0⁺₂) | [draws-20261207.csv](draws-20261207.csv) |
| 20261208 | 10 | 60/40 (3 expensive: ¹⁹C, ²⁸¹Cn, ⁶⁰Sc) | [draws-20261208.csv](draws-20261208.csv) |
| 20261209 | 10 | 60/40 (3 expensive: ²⁴²ᶠAm, "⁴Be", ¹⁴⁹Lu) | [draws-20261209.csv](draws-20261209.csv) |
| 20261210 | 10 | 60/40 (5 expensive: ⁸B, ²⁴¹Np, ³²Mg, ¹²⁴Nd, ²⁶³Bh) | [draws-20261210.csv](draws-20261210.csv) |
| 20261211 | 10 | 60/40 (4 expensive: ²³⁷Pa, ⁷²Cu, μp, ¹⁸⁰Ta) | [draws-20261211.csv](draws-20261211.csv) |
| 20261212 | 10 | 60/40 (6 expensive: ³¹⁰123, ³⁰²119, ²⁶⁵Db, ²³⁶Np, ¹⁹⁰Pb 12⁺, ¹²²Te) | [draws-20261212.csv](draws-20261212.csv) |
| 20261213 | 10 | 60/40 (3 expensive: ⁹¹Se, ¹⁸¹Tl, ²⁴⁰Pu; He 2³S₁ drawn again) | [draws-20261213.csv](draws-20261213.csv) |
| 20261214 | 10 | 60/40, `--boost-holes 4` (2 expensive: ¹⁵²Yb 10⁺, ²⁷³Sg) | [draws-20261214.csv](draws-20261214.csv) |
| 20261215 | 10 | 60/40, `--boost-holes 4` (4 expensive: ²²⁸ᵐFr, ¹²⁷Cd, ²²C, ²⁹F) | [draws-20261215.csv](draws-20261215.csv) |
| 20261216 | 10 | 60/40, `--boost-holes 4` (5 expensive: p̄He⁺, ¹⁵⁷Sm, ¹⁶⁰W, ¹⁶⁹Lu, ¹⁰He) | [draws-20261216.csv](draws-20261216.csv) |
| 20261217 | 10 | 60/40, `--boost-holes 4 --focus ion,cluster_state,exotic_atom,exotic_hyper:3` (0 expensive) | [draws-20261217.csv](draws-20261217.csv) |
| 20261218 | 10 | same flags (2 expensive: ¹¹²Pd, ¹²C 2⁺₂) | [draws-20261218.csv](draws-20261218.csv) |
| 20261219 | 10 | same flags (5 expensive: ²⁰Ne 1⁻, μ⁴He⁺, ²⁵⁴No, μ⁴He atom, ⁸⁹Br) | [draws-20261219.csv](draws-20261219.csv) |
| 20261220 | 3 | `--boost-holes 4 --focus ion,cluster_state:10` (1 expensive: the Hoyle state) | [draws-20261220.csv](draws-20261220.csv) |
| 20261221 | 8 | 60/40, `--boost-holes 4 --anion-weight 0.08 --focus anion:30` (3 expensive: ¹¹Li, ¹⁵⁰Ba, ¹⁴Be; 4 anions) | [draws-20261221.csv](draws-20261221.csv) |
| 20261222 | 5 | existence only, `--boost-holes 4 --anion-weight 0.08 --focus anion:60` (4 anions incl. Hg⁻, which does not exist) | [draws-20261222.csv](draws-20261222.csv) |
| 20261223 | 10 | 60/40, `--boost-holes 4 --focus exotic_atom,hypernucleus,cluster_state,halo,shape_isomer:5` (6 expensive incl. ⁸Be, ¹⁶O 0⁺ at 15.1 MeV, ²²Al) | [draws-20261223.csv](draws-20261223.csv) |
| 20261224 | 10 | same flags (4 expensive: ⁹⁸Sr, ¹⁹²Osᵐ, ¹⁷Ne, ⁹²Rb; plus o-Ps, tauonium) | [draws-20261224.csv](draws-20261224.csv) |
| 20261225 | 4 | existence only, `--boost-holes 4 --focus exotic_atom,hypernucleus:40` (⁶ΛH, nnΛ, p-Ps, Ps⁻) | [draws-20261225.csv](draws-20261225.csv) |
| 20261226 | 3 | same flags (⁴ΣHe, dtμ, hypertriton) | [draws-20261226.csv](draws-20261226.csv) |
| 20261227 | 2 | existence only, `--boost-holes 4 --focus exotic_atom:60` (μ³He⁺, ¹⁶⁶Luᵐ) | [draws-20261227.csv](draws-20261227.csv) |
| 20261228 | 1 | existence only, `--boost-holes 4 --focus exotic_atom:200` (muonium) | [draws-20261228.csv](draws-20261228.csv) |
| 20261229 | 16 | existence only, `--boost-holes 4 --anion-weight 0.08 --focus anion:500` (14 anions; ²⁰⁰Bi; ²³⁵ᵐU) | [draws-20261229.csv](draws-20261229.csv) |
| 20261230 | 7 | existence only, `--boost-holes 4 --focus exotic_atom,antimatter,hypernucleus:300` (H-dibaryon, true muonium, 4 antimatter; ¹⁵⁴Ta) | [draws-20261230.csv](draws-20261230.csv) |
| 20261231 | 13 | expensive only, `--boost-holes 4 --hand-only --focus halo,shape_isomer:300` (all 4 remaining halos, all 9 remaining shape/isomer entries) | [draws-20261231.csv](draws-20261231.csv) |
| 20261232 | 3 | existence only, `--boost-holes 4 --anion-weight 0.08 --focus anion,antimatter:500` (Ar⁻, Ne⁻, anti-⁶Li) | [draws-20261232.csv](draws-20261232.csv) |
| 20261233 | 6 | existence only, `--boost-holes 40 --focus excited_atom:500` (5 Rydberg, H 2S; no Li/K, see below) | [draws-20261233.csv](draws-20261233.csv) |
| 20261234 | 30 | **default weights** (60/40, no boost, no focus); 21 new cards, 9 re-draws of existing dossiers | [draws-20261234.csv](draws-20261234.csv) |
| 20261235 | 12 | default weights; 9 new, 3 re-draws (taken next in order to reach about 30 new cards) | [draws-20261235.csv](draws-20261235.csv) |
| 20261236 | 30 | default weights + `--no-repeat` (60/40, no boost, no focus); 30 new, 0 re-draws | [draws-20261236.csv](draws-20261236.csv) |
| 20261237 | 30 | default weights + `--no-repeat`; 30 new, including the ³⁹K Rydberg and Yb⁺ ²F₇/₂ holes | [draws-20261237.csv](draws-20261237.csv) |
| 20261238 | 30 | default weights + `--no-repeat`; 30 new | [draws-20261238.csv](draws-20261238.csv) |
| 20261239 | 30 | default weights + `--no-repeat`; 30 new, including the last cluster-state hole (¹⁰Be) | [draws-20261239.csv](draws-20261239.csv) |
| 20261240 | 30 | default weights + `--no-repeat`; 30 new | [draws-20261240.csv](draws-20261240.csv) |
| 20261241 | 30 | default weights + `--no-repeat`; 30 new | [draws-20261241.csv](draws-20261241.csv) |
| 20261242 | 30 | default weights + `--no-repeat`; 30 new | [draws-20261242.csv](draws-20261242.csv) |
| 20261243 | 30 | default weights + `--no-repeat`; 30 new | [draws-20261243.csv](draws-20261243.csv) |
| 20261244 | 30 | default weights + `--no-repeat`; 30 new, including a blind-test hit (²⁵²Rf, 2025) | [draws-20261244.csv](draws-20261244.csv) |
| 20261245 | 30 | default weights + `--no-repeat`; 30 new | [draws-20261245.csv](draws-20261245.csv) |
| 20261246 | 30 | default weights + `--no-repeat`; 30 new | [draws-20261246.csv](draws-20261246.csv) |
| 20261247 | 30 | default weights + `--no-repeat`; 30 new, including a blind-test hit (¹⁴⁷Yb, 2026) | [draws-20261247.csv](draws-20261247.csv) |
| 20261248 | 30 | default weights + `--no-repeat`; 30 new | [draws-20261248.csv](draws-20261248.csv) |
| 20261249 | 30 | default weights + `--no-repeat`; 30 new, including the first ⁷Li Rydberg card | [draws-20261249.csv](draws-20261249.csv) |
| 20261250 | 30 | default weights + `--no-repeat`; 30 new | [draws-20261250.csv](draws-20261250.csv) |
| 20261251 | 30 | default weights + `--no-repeat`; 30 new, including a blind-test hit (⁹⁸Sn, 2025) | [draws-20261251.csv](draws-20261251.csv) |
| 20261252 | 30 | default weights + `--no-repeat`; 30 new | [draws-20261252.csv](draws-20261252.csv) |
| 20261253 | 30 | default weights + `--no-repeat`; 30 new, including a blind-test hit (¹⁹⁰At, 2023) | [draws-20261253.csv](draws-20261253.csv) |
| 20261254 | 30 | default weights + `--no-repeat`; 30 new, including blind-test hits ¹⁸Mg (2021) and ¹⁵⁸La (2026) | [draws-20261254.csv](draws-20261254.csv) |
| 20261255 | 30 | default weights + `--no-repeat`; 30 new, including the first ¹⁷⁴Yb Rydberg card (last Rydberg hole) and a blind-test hit (²⁴¹U, 2023) | [draws-20261255.csv](draws-20261255.csv) |
| 20261256 | 30 | default weights + `--no-repeat`; 30 new (last round before the user paused dataset growth on 2026-12-07) | [draws-20261256.csv](draws-20261256.csv) |

All 896 dossiers are in [`../dossiers/`](../dossiers/). Oddities found along the way are in [weird.md](weird.md).

## Dossier template

Each dossier has these sections:
- one-line verdict
- observed? (by whom, how, when)
- searches
- theoretically possible?
- look away and look back (1 ns / 1 s / 1 year)
- how to make one
- measured properties (value, uncertainty, source)
- open questions
- *why conventional theory finds this hard* (expensive-tagged cards)
- **Theory (Binyamin's asymmetric metric/continuum mechanics)**: current machine outputs and failure modes (see [Theory sections](#theory-sections))
- sources

Rules:
- Every number carries its source, or "our arithmetic" when it is derived from sourced inputs.
- Unverifiable items are marked "not found" or "not checked".

## Research log

- Web search returned HTTP 402 for the whole session. Research used direct fetches instead: the IAEA Live Chart API (ENSDF), the local NUBASE2020/AME2020 files, FRIB Discovery-of-Nuclides PDF abstracts, the INSPIRE and arXiv APIs (abstracts only), the PDG 2026 API, the NIST ASD ionization-energy table, and Wikipedia isotope tables (used only for leads and "lightest known isotope", and always labelled as such).
- Papers were read at abstract level. Values inside papers that are not in the abstract are marked "not transcribed".

## Value kinds (fruit) in dossiers

Every value in a dossier carries the fruit of its kind, as defined in [schema.md §2](../schema.md#2-labels-and-kinds) and [notes/provenance.md](../notes/provenance.md):
- 🍌 measured
- 🥝 systematics (AME/NUBASE `#`)
- 🍋 semi-empirical (ASD `[ ]`)
- 🍊 theory-calc quoted by a data source (ASD `( )`)
- 🍎 conventional model, always named (e.g. the hydrogenic Rydberg formula)
- 🍏 Binyamin-derived, never used in dossiers (the theory section is a placeholder)
- 🍍 fitted

Conventions:
- **Who / when:** each table carries a "Who / when" column. FRIB discovery abstracts give NSR keys (e.g. 2010El06), and those are quoted. Where an evaluation (NUBASE2020, ENSDF, AME2020) is named, the value is the evaluators' adopted one and the underlying measurement was not traced.
- **Arithmetic:** "Our arithmetic" from 🍌 inputs (decayed fractions, Q from mass differences) keeps 🍌 and says so in the text.
- **Retrofit:** the 26 batch-1/2 dossiers were retrofitted by script (`#` → 🥝, ASD-theory values → 🍊, Rydberg-formula table → 🍎, other values with an uncertainty → 🍌), then reviewed by hand.

## Notes

The shared notes these dossiers link to now exist in [`../notes/`](../notes/). I wrote these new files; I did not edit any existing note:

| Note | Topic |
|---|---|
| [drip-lines](../notes/drip-lines.md) | where binding ends |
| [invariant-mass-spectroscopy](../notes/invariant-mass-spectroscopy.md) | how unbound nuclei are seen |
| [shape-coexistence](../notes/shape-coexistence.md) | coexisting nuclear shapes |
| [cluster-radioactivity](../notes/cluster-radioactivity.md) | emission of heavier fragments than α |
| [double-beta-decay](../notes/double-beta-decay.md) | double-β and double-EC |
| [superheavy-synthesis](../notes/superheavy-synthesis.md) | how superheavies are made and identified |
| [fission](../notes/fission.md) | barriers and fission isomers |
| [r-process](../notes/r-process.md) | rapid neutron capture |
| [p-process](../notes/p-process.md) | p-nuclei and the γ-process |
| [hypernuclei](../notes/hypernuclei.md) | nuclei with hyperons |
| [antimatter-production](../notes/antimatter-production.md) | making antinuclei and antiatoms |
| [highly-charged-ions](../notes/highly-charged-ions.md) | HCI and isoelectronic sequences |
| [rydberg-atoms](../notes/rydberg-atoms.md) | high-n atoms |
| [evaluation-disagreements](../notes/evaluation-disagreements.md) | when sources disagree |

Dossier links to "isomers" now point at the existing [isomers-and-states](../notes/isomers-and-states.md).

Round 3 added [exotic-atoms](../notes/exotic-atoms.md), [alpha-clustering](../notes/alpha-clustering.md), [ab-initio-methods](../notes/ab-initio-methods.md) and [nuclear-moments](../notes/nuclear-moments.md). No notes are outstanding.

**Duplicates across batches.** Draws are without replacement *within* a batch only. A card drawn again in a later batch (He 2³S₁ in 20261211 and 20261213) keeps its one dossier, which lists both draws.

## Theory sections

Each dossier's "Theory (Binyamin …)" section lists what the property machines give for that card today. It is generated by [`theory_sections.py`](theory_sections.py) from `../data/derived/*.json` and `../data/measured/properties.csv`:

```sh
python3 -B nuclear/cards/samples/theory_sections.py           # rewrite every dossier's Theory section
python3 -B nuclear/cards/samples/theory_sections.py --check   # exit 1 if anything would change
python3 -B nuclear/cards/samples/theory_sections.py nuc-82-116  # print one section
```

**Idempotent.** It rewrites only the text from `## Theory (Binyamin` to the next `## ` heading; running it twice changes nothing.

**Hand-written notes.** Text that must survive regeneration goes between `<!-- theory-notes:begin -->` and `<!-- theory-notes:end -->` inside the section; it is used on `nuc-8-8-L1`, `nuc-6-6-L2` (Hoyle) and `ion-4-5-q3`.

**Automatic "not a test" flags.** The generator marks the 11 nuclides whose energies are block-bond inputs (²H … ¹⁴N), and alpha-bond's A ≤ 28 calibration nuclides, so close agreement there is not mistaken for a prediction.

**Committed outputs only (round 10).** The generator reads only `data/derived/*.json` files that git tracks, and only those with a `machine` key.
- **Why:** dossiers stay reproducible from the committed state, and another session's work in progress is not published early.
- **Skipped files are printed.** On 2026-12-07 these were the uncommitted `alpha-gas-0plus*.json` (no `results/alpha-gas.md` yet; the JSON's selection rule is marked as a post-hoc deviation) and three `cluster-rotor-*.json`.
- **Updating:** once they are committed, rerunning the generator adds them. The alpha-gas hand notes on ⁸Be, the Hoyle state, ¹⁶O 0⁺ at 15.1 MeV and ²⁴Mg then need revising, and alpha-gas keys its values by ground-state id, so the mapping to state cards must be added.

**Alpha-gas (round 11).** `alpha-gas-0plus.json` is now committed (995113f). It keys its values by ground-state id, so the generator maps them onto the cards that *are* the states:
- `nuc-4-4` → ⁸Be ground state, calibration;
- `nuc-6-6` → Hoyle state `nuc-6-6-L2`, calibration;
- `nuc-8-8` → `nuc-8-8-L35`, the preregistered held-out comparator.

How the values are shown:
- **Prereg rule first:** the preregistered-rule value (`prereg_rule_*`) is the primary 🍏 row.
- **D1 second:** the JSON's headline value, deviation D1 (lowest quasi-bound state, chosen after seeing n ≥ 4 output), is shown second and labelled *post hoc*. `results/alpha-gas.md` itself puts D1 on its tables; the card order follows the coordinator's decision.
- **Scoring:** both are scored with the preregistered §4 tolerance.
- **Calibration cases:** ¹²C and ⁸Be are labelled calibration, "not scored".
- **No state card yet:** ²⁰Ne, ²⁴Mg and ²⁸Si have no measured state card. Their predictions appear only as a context note on the ground-state card (²⁴Mg).
- **Cluster-rotor:** committed in d6df4d2 but deliberately not used yet, because it is still in progress.

**Cluster-rotor (round 12).** Machine #3 (committed in d6df4d2; [results](../../theory/results/cluster-rotor.md)) adds E(2⁺₁) and B(E2; 2⁺₁→0⁺) rows to N = Z α-conjugate **ground-state** cards only.
- **Values:** the preregistered primary variant (raw FCC geometry, lowest allowed 2⁺) from `cluster-rotor-e2plus.json` and `cluster-rotor-be2.json`. The radius-scaled and "strongest-state" variants are not shown.
- **Comparators and grades:** the per-nucleus grade (hit / near / miss / miss (absent)) and the machine's measured comparator are parsed from the results table, so the card shows exactly what the preregistered scoring used.
- **Notes on each card:** the chart-wide verdict (the preregistered test fails), and whether the nucleus is in the A ≤ 28 calibration half of the error model or held out.

**Moments (round 10).** `odd-block-moment.json` (machine #5, committed 608113b) adds a 🍏 μ row for odd-A ground states and, for context, on their isomer cards. Each row comes with:
- the machine's verdict (it loses to free and quenched Schmidt lines);
- the card's J = l ± ½ branch (the machine is never closer than free Schmidt on l − ½);
- its "not a test" flags: monograph-reported nuclei, the calibration-half error band, and tentative Jπ input.

**What each section shows:**
- 🍏 values from block-bond BB-0, block-bond v2 BB2-0 and v2 radius, alpha-bond and hydrogenic-1s.
- 🍍 values from block-bond BB-fit and v2 BB2-fit.
- The comparison value and Δ. The comparison is 🍌 or 🥝 for nuclei. For H-like ions it is the NIST ASD element value, which may be 🍊 (a QED calculation), and it is labelled as such.
- The block-bond failure modes documented in [block-bond results](../../theory/results/block-bond.md).
- **Block-bond v2 (round 13).** Rows from `block-bond-v2-*.json` (committed in 17fb028) on every nuclide card the machine covers, with the preregistered verdict from [block-bond v2 results](../../theory/results/block-bond-v2.md): it fails all four criteria (`7d4878f`), worse than v1. Each card also gets the cause (dineutron immersion overbinding) and, where it applies, the neutron-excess note (N − Z ≥ 10) or the α-conjugate success-region note (N = Z, 8 ≤ A ≤ 40).

**Caveats:**
- The block-bond "±" bands are earned over all measured nuclides including the card, so no z-score is quoted.
- Excited states, many-electron ions and exotic cards say explicitly that no machine covers them.
- Rerun after any machine update. Upstream rev at the last run: `d2bda8d`.

## Coverage and hole boost (reweighting)

[`coverage.py`](coverage.py) writes [coverage.md](coverage.md): cards per stratum and category, a chart-region grid, ion charge classes, Rydberg elements, and the undrawn entries of every hand list. Regenerate it after each batch:

```sh
python3 -B nuclear/cards/samples/coverage.py
```

**Chart regions.**
- Z bands: 0–8, 9–20, 21–50, 51–82, 83–103, 104–118, ≥ 119.
- ΔN = N − N_valley, where N_valley is the N of the element's stable or longest-lived isotope (1.5 Z for Z ≥ 119).
- ΔN bands: ≤ −10, −9…−4, −3…+3, +4…+9, ≥ +10.

### Hole-boost reweighting

`sample.py --boost-holes B` (B = 4 was used for seeds 20261214–16) changes only the weights:
- **Category or subclass weight** × (1 + B / (1 + cards already drawn from it)). An empty category gets ×5 at B = 4; one with 9 cards gets ×1.4.
- **Item weight** × (1 + B / (1 + cards already drawn in its coverage cell)). The cell is the chart region for nuclides and isomers, the charge class for ions, the element for Rydberg atoms, and the item itself for hand-listed exotics.
- **Item already drawn** × 0. Boosted draws are without replacement across the whole deck.

**Reproducibility.** "Already drawn" counts only `draws-<seed>.csv` logs with a smaller seed than the current one. A boosted seed therefore replays exactly, whatever is drawn or written later; replays of 20261215 were checked byte-for-byte. `--boost-holes 0` (the default) is the original sampler, and all earlier seeds still replay.

### Focus (round 5)

`--focus CAT[,CAT…][:F]` multiplies the named categories' or subclasses' weights by F (default 3) after the hole boost. It is recorded in the log header, so seeds replay.
- **Use in round 5:** the user asked to prioritise the remaining holes (ion classes, cluster states, exotic atoms). F = 3 was used on `ion, cluster_state, exotic_atom, exotic_hyper` for 20261217–19, then F = 10 on `ion, cluster_state` for a 3-card seed (20261220) that reached the Hoyle state.
- **Effect:** the ion classes He-like, bare and low-charge, and the Hoyle state, are now covered.
- **Still empty (fixed in round 6, below):** negative ions remain at 0. Their weight is small even after focusing (q = −1 gets 0.15 of a 1/√q-normalised distribution per element). A dedicated hand list of real negative ions (H⁻, Au⁻, Cl⁻, …) would be the next fix.

### `--no-repeat` (round 9; the standard from seed 20261236 on)

The deck's purpose is coverage, so a card already drawn should not be drawn again.
- **What it does:** every card id that appears in an **earlier seed's** log (`draws-<seed>.csv` with a smaller seed) gets weight 0. All other weights stay at their base values. Among undrawn cards the sampler is therefore still representative of the base weights, without the hole boost's reweighting toward empty regions.
- **Replay:** only logs from earlier seeds count, not dossier files, so a seed replays exactly whatever is written later. At the time of adding it, the set of logged ids and the set of dossier files were identical (296 = 296, no orphans either way).
- **Empty categories:** a category or subclass emptied this way gets weight 0, by the round-7 drained-category rule.
- **Default:** off, so all older seeds replay unchanged. It is recorded in the log header.
- **Usage:** `python3 -B sample.py --seed <next> --n 30 --no-repeat`

### Default-weight rounds and re-draws (round 8)

Without `--boost-holes`, nothing excludes cards drawn in earlier seeds. Each seed still draws without replacement within itself.
- **Re-draws:** a draw of a card that already has a dossier is kept in the log as drawn. It gets no new dossier and counts as a re-draw.
- **Round 8:** 12 of 42 draws were re-draws (29 %), all of high-weight hand-list cards ([weird.md](weird.md) item 62).
- **Stopping rule:** seed 20261235 was taken next in order, with n = 12, to bring the number of new cards to 30. The n was fixed before drawing.

### Draining the hand lists (round 7)

- **`--hand-only`** (default off) restricts the `shape_isomer` subclass to its 12-entry hand list. Without it, the 567 NUBASE isomers with E* > 1 MeV (×0.3 each) outweigh the hand entries under any focus. It is recorded in the log header.
- **Drained categories:** once every card of a category or subclass has been drawn, boosting gives it total weight 0. The sampler now sets that category's weight to 0 instead of dividing by zero. Older seeds never hit this, and all of them replay.
- **Status after round 7:** every exotic-atom, antimatter, hypernucleus, anion, halo and shape/isomer hand entry has a dossier. Still undrawn:
  - `nuc-4-6` (¹⁰Be molecular states)
  - `atom-70-101-2f7` (Yb⁺ octupole clock state)
  - Rydberg cards for ⁷Li, ³⁹K and ¹⁷⁴Yb
- **Disclosure (seed peeking):** for the Li/K Rydberg holes I first ran seeds 20261233–37 (n = 2) into scratch files and looked at them. A Li card appeared at 20261236 and a K card at 20261235. Choosing those seeds would have been cherry-picking. I discarded the runs and kept 20261233 with n = 6 as drawn. A future round should take seeds in order from 20261234.

### Anions (round 6)

`ANIONS` in [sample.py](sample.py) is a hand list of 24 atomic negative ions, category `anion` in the existence stratum ([negative ions](../notes/negative-ions.md)).
- **Bound ground-state anions** (weight 1.0, 15 entries): H⁻, Li⁻, C⁻, O⁻, F⁻, Na⁻, Cl⁻, K⁻, Ca⁻, Sr⁻, Ba⁻, Cs⁻, I⁻, Pt⁻, Au⁻.
- **Metastable only** (weight 0.6): He⁻ 1s2s2p ⁴P.
- **Known not to exist** (weight 0.3, EA estimated negative): He⁻, Be⁻, N⁻, Ne⁻, Mg⁻, Ar⁻, Xe⁻, Hg⁻.
- **Electron affinities** come from the Wikipedia *Electron affinity (data page)* compilation. Each dossier cites the primary paper given in that row.

The category weight is **0 by default** so that every pre-round-6 seed replays unchanged. `--anion-weight W` turns it on and is written to the log header. Round 6 used W = 0.08 with `--focus anion:30` / `:60`, which drew 8 of the 24.

Hand-list ids use `ion-<Z>-<N>-qm1` (schema.md: `qm1` = net charge −1). The metastable He⁻ uses `ion-2-2-qm1-4p`.

**Why this rule.** It is simple, bounded and monotone. Holes get at most (1 + B)× their base weight, so the existence bias is kept rather than replaced: a hole that is mostly unbound noise stays rare.

**Effect of the round-4 boost:**
- It drew into previously empty cells: Ξ⁻ and Λ⁷Li hypernuclei, Σ⁻ and antiprotonic-helium exotic atoms, anti-α and the antideuteron, ²²C/²⁹F halos, ¹⁰He, an H-like ion (Be³⁺), Rb Rydberg, the Sr clock state, and Z 9–20 valley (³⁵Cl).
- Region holes fell from 7 to 3.
- Remaining holes are listed at the top of [coverage.md](coverage.md): ion classes, most Rydberg elements, and most hand-list entries.

## Post-2020 discoveries (blind-test set)

[post-2020-discoveries.csv](post-2020-discoveries.csv) lists 142 nuclides first credibly observed after the NUBASE2020/AME2020 cut-off, taken from FRIB Discovery-of-Nuclides abstracts.

**Round 7 rebuild.** A systematic scan found 97 missing rows, now added ([weird.md](weird.md) item 51):
- **Scope:** every NUBASE2020 entry without a discovery year, plus 6 nuclides past each isotopic edge.
- **Rule:** the first parenthesised NSR key in each FRIB abstract must be dated 2021 or later.
- **Content of the added rows:** NUBASE status and values, and the FRIB citation. `measured_values` reads "not transcribed".
- **New `observation` column:** either `unbound resonance (invariant/decay-energy spectrum)` (11 rows) or `bound (identified in flight or via decay chain)`. Drip-line scoring must drop the resonances; `data/post2020/scripts/score.py` does not yet.

Columns:
- id, year, NSR key
- NUBASE2020 status (absent, or present as systematics) and NUBASE2020's systematic values where present
- what was measured (most are in-flight identifications only), with fruit
- citation, URL, and dossier if one exists
- `observation`: bound, unbound resonance (round 7), or not observed (round 9: ¹⁸²,¹⁸³Bi, which FRIB lists with only a lifetime limit)

Because NUBASE2020 and any model tuned before 2021 could not have seen these, they are a natural blind test of predictions: existence, half-lives, Q_α/Q_p where measured. Candidate rows that turned out not to be discoveries were excluded: ²⁹⁴Lv ("not been discovered yet" per FRIB), and ²³⁶Cf and ¹⁵¹Hf (no FRIB abstract found). The list is not exhaustive. It covers the batches touched here, the ENSDF worker's `not_in_nubase.csv`, and two RIBF papers.
