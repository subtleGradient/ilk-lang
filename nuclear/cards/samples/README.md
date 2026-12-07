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
- **Still pending:** the metastable atomic states `atom-1-0-2s`, `atom-2-2-2s3`, `atom-38-50-3p0` and `atom-70-101-2f7` should become `-e<k>` (NIST ASD level index) once the atomic worker's level table is available. None has been drawn yet.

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

All 26 dossiers are in [`../dossiers/`](../dossiers/). Oddities found along the way are in [weird.md](weird.md).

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
- **Theory (Binyamin's asymmetric metric/continuum mechanics): not yet derived** (placeholder for the theory worker)
- sources

Rules:
- Every number carries its source, or "our arithmetic" when it is derived from sourced inputs.
- Unverifiable items are marked "not found" or "not checked".

## Research log

- Web search returned HTTP 402 for the whole session. Research used direct fetches instead: the IAEA Live Chart API (ENSDF), the local NUBASE2020/AME2020 files, FRIB Discovery-of-Nuclides PDF abstracts, the INSPIRE and arXiv APIs (abstracts only), the PDG 2026 API, the NIST ASD ionization-energy table, and Wikipedia isotope tables (used only for leads and "lightest known isotope", and always labelled as such).
- Papers were read at abstract level. Values inside papers that are not in the abstract are marked "not transcribed".

## Notes wanted (for the measured-layer worker's `../notes/`)

Dossiers link to these names; none exist yet:

| Note | Content |
|---|---|
| `half-life.md` | half-life vs mean life, asymmetric errors, limits |
| `nubase-ame.md` | how NUBASE/AME evaluate; what `#` means; `non-exist` rows |
| `evaluation-disagreements.md` | NUBASE vs ENSDF vs single experiments, and which one cards should show |
| `mass-measurement.md` | Penning trap, storage ring, MR-TOF, reaction Q-values |
| `drip-lines.md` | proton and neutron drip lines; resonances vs bound states |
| `invariant-mass-spectroscopy.md` | how unbound nuclei like ¹⁵Ne are "seen" |
| `decay-modes.md` | α, β±, EC, IT, SF, p/2p, βn, cluster |
| `isomers.md` | spin-gap, K, shape and seniority isomers; Weisskopf scaling |
| `shape-coexistence.md` | |
| `cluster-radioactivity.md` | |
| `alpha-clustering.md` | |
| `double-beta-decay.md` | 2νββ, 0νββ, ECEC, resonant 0νECEC |
| `superheavy-synthesis.md` | hot and cold fusion, ⁴⁸Ca, separators, genetic correlation |
| `fission.md` | barriers, scission, SF systematics |
| `r-process.md`, `p-process.md` | |
| `hypernuclei.md` | B_Λ, ΔB_ΛΛ, notation (A counts hyperons), production reactions |
| `exotic-atoms.md` | muonic, pionic, kaonic, antiprotonic; cascade; strong shifts |
| `antimatter-production.md` | coalescence, traps, CPT tests |
| `highly-charged-ions.md` | EBIT, ECR, storage rings, isoelectronic sequences |
| `rydberg-atoms.md` | scaling laws, blackbody, field ionization |
| `charge-radius.md`, `nuclear-moments.md` | laser spectroscopy, muonic atoms, electron scattering |
| `ab-initio-methods.md` | NCSM, CC, IMSRG, lattice EFT, QMC; their cost and reach |
