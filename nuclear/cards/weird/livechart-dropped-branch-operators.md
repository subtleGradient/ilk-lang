# Live Chart drops decay-branch operators ("α 100 % and SF 12.5 %", "β⁺p 0 %", "<37 % shown as 37 %")

Resolves [weird.md items 14 and 15](../samples/weird.md) and the branch-sum and limit-as-value leads in items 29–35. It also explains the half-life spread in item 3. Cards: [nuc-108-165](../dossiers/nuc-108-165.md), [nuc-112-169](../dossiers/nuc-112-169.md), [nuc-56-61](../dossiers/nuc-56-61.md).

## Question

The Live Chart API shows exactly α 100 % *and* SF 12.5 % for both ²⁷³Hs and ²⁸¹Cn, and 0 % for ¹¹⁷Ba β⁺p and β⁺α. Are these in ENSDF, or are they made by the export?

## Sources

**ENSDF text** (NNDC NuDat `getENSDFDatasets.jsp`, fetched 2026-12-07). Both nuclides are from C. Morse, NDS 182, 167 (2022), cut-off 14-Sep-2021.

```
273HS  L 0                              0.51 S   +30-13
273HS2 L %A=100$%SF LE 12.5
273HS cL T$From seven events.
```
```
281CN  L 0                              0.18 S    +10-5
281CN2 L %A=100$%SF LE 12.5
281CN cL T$From seven events.
```
```
117BA  H TYP=FUL$AUT=JEAN BLACHOT$CIT=ENSDF$CUT=1-Mar-2009$
117BA  L 0.0         (3/2)             1.75 S    7
117BAX L %EC+%B+=100$%B+P>0$%B+A>0
```

**Live Chart API** `fields=ground_states`, queried both per nuclide and with `nuclides=all` on 2026-12-07. Both forms give the same answer here:

- ²⁷³Hs: `decay_1=A, decay_1_%=100; decay_2=SF, decay_2_%=12.5`
- ¹¹⁷Ba: `EC+B+ 100; B+A 0; B+P 0`

The table has `operator_hl` for half-lives but **no operator column for decay branches**, so `LE` and `>` have nowhere to go.

**NUBASE2020** (ASCII and PDF):

- ²⁷³Hs: `1060 ms 500 … A~100; SF ?`; remark `symmetrized from 17Og01,15Ut02=760(+710-240); other 16Ho09=765(+765-255)`
- ²⁸¹Cn: `180 ms 80 … A~100;SF ?`; remark `symmetrized from 17Og01,15Ut02=130(+120-40)`
- ¹¹⁷Ba: `B+=100;B+p=13 3;B+A=0.024 8`; remarks `%β+p from 97Ja12` and `%β+α=0.011%-0.037%`

## Verdict

**API export: confirmed, high confidence.**

- ENSDF says SF **≤ 12.5 %**, an upper limit. The API drops the `LE` and serves 12.5 as a value.
- For ¹¹⁷Ba, ENSDF says β⁺p **> 0** and β⁺α **> 0** (seen but not quantified). The API serves `0`.
- The identical 12.5 on both nuclides is not a template. Both are seven-event datasets with no SF observed, from the same evaluator. Our inference, not stated in ENSDF: 12.5 % = 1/8 = 1/(7+1).

**Half-lives (item 3): evaluation, high confidence.**

- ENSDF uses seven events (2010El06, 2015Ut02, 2018Ut02) and gives the modal value 0.51 (+30 −13) s.
- NUBASE2020 uses a different event set (17Og01, 15Ut02), 760 (+710 −240) ms. It then *symmetrizes* this with its two-piece-normal rule, m = X + 0.64(a−b) and σ² = (1−2/π)(a−b)² + ab (NUBASE2020 §3.3, eqs. 9, 12). Our recomputation gives 1060.8(500.7) ms, which matches the 1060(500) ms in the table. The same rule gives ²⁸¹Cn 181(84) ms, rounded to 180(80).
- So NUBASE's "1.06 s" is a shifted median, not a different measurement.
- The Wikipedia/TASCA 0.68 s value was not traced.

## Whole-chart audit (follow-up to weird.md items 29–35)

[`scripts/branch_audit.py`](scripts/branch_audit.py) writes [`livechart-branch-audit.csv`](livechart-branch-audit.csv). For every ground state, it compares the Live Chart branches with NUBASE2020's operators (`<`, `>`, `?`). It uses both the per-nuclide `levels` L0 rows (current) and the bulk `ground_states` table. NUBASE is the proxy for ENSDF; the ENSDF text was checked for the spot cases below.

**Root cause.** The API's level and ground-state tables have `operator_hl` for half-lives, but **no operator column for decay branches**. Every ENSDF branch written as `LE`, `LT`, `<`, `GT`, `>`, `AP` or `>0` is served as a bare number. `>0` becomes `0`. This affects every evaluation, not one.

**Counts** (`levels_L0`, current per-nuclide data):

| pattern | rows / nuclides |
|---|---|
| NUBASE has a `<`/`>` limit and the API has **exactly that number** | 76 rows, 70 nuclides (e.g. ²²C β⁻2n `<37` → 37; ¹⁰⁰Sn β⁺p `<17` → 17; ²³¹Pa SF `<3e-10` → 3e-10; ¹¹⁵Ba β⁺p `>15` → 15) |
| NUBASE limit, API a different number or 0 | 28 rows (e.g. ⁶³V β⁻n `>35` vs API 29; ⁴¹Si β⁻n `>55` vs API 0) |
| NUBASE `?`, API a number other than 100, or 0 | 181 rows (mixed: some are newer ENSDF values, many are lost `LE` limits) |
| NUBASE `?`, API exactly 100 | 130 rows (mostly ENSDF's own "%B-=100 assumed" convention, so weak) |
| exclusive primary modes sum to more than 100 % beyond the stated uncertainties | 68 nuclides, **63 with Z ≥ 100**. ENSDF cut-offs: 30 from 14-Sep-2021 (Morse, NDS 182), 15 from 31-Jan-2019, the rest scattered |
| union of limit-as-value (excluding the "100" class) and sum > 100 | 285 nuclides, ENSDF cut-off years 1998–2025 |

**Spot checks against the ENSDF text** (NNDC, 2026-12-07). All of these are operators that the API dropped:

| nuclide | ENSDF | API |
|---|---|---|
| ²⁷³Hs, ²⁸¹Cn | `%A=100$%SF LE 12.5` | SF 12.5 |
| ²⁶⁷Rf | `%SF=100$%A LE 33.3` | A 33.3 |
| ²⁷¹Bh | `%A=100$%SF LE 25` | SF 25 |
| ²⁷⁷Cn | `%A=100$%SF<17` | SF 17 |
| ²⁸⁴Cn | `%SF=100 (2016Ho09)$ %A LE 3 (2016Ho09)` | A 3 |
| ²⁸⁸Fl | `%A=100 (2016Ho09) $ %SF LE 3 (2016Ho09)` | SF 3 |
| ²⁷⁸Hs | `%SF AP 100 $ %A LE 50 (2016Ho09)` | SF 100, A 50 |
| ²²C | `%B-=100$%B-N=61 +14-13$%B-2N LT 37` | B-2N 37 |
| ⁶³V | `%B-=100$%B-N GT 29 (2014Su07)` | B-N 29 |
| ¹¹⁷Ba | `%EC+%B+=100$%B+P>0$%B+A>0` | 0, 0 |

**Not export bugs** (checked):

- **²⁹F.** ENSDF itself says `%B-=100$%B-N=100 80` (Basunia, NDS 113, 909 (2012), "%B-N From 1999Dl01"). NUBASE2020 says `B-n=60 40; B-2n ?`. This is an evaluation difference, not a lost limit.
- **²⁷⁹Ds.** ENSDF itself says `%A=12.5$%SF=88.5`, which sums to 101 % with no uncertainties. NUBASE has `SF=88 5;A=12 5`. This is a small ENSDF issue, not an export bug.
- **⁶Be.** ENSDF `%2P=100 $ %A=100` describes one three-body break-up two ways. Not an error.

**Superheavy pattern.** In the superheavy evaluations, the SF or α upper limits are small-number fractions: 12.5, 25, 33.3, 50, 20, 17. This is consistent with limits set from n events with none observed. Our reading, not stated in the ENSDF records seen: 12.5 = 1/8 and 25 = 1/4. Read as values, they push the sum over 100 %, which is why the superheavies dominate the "sum > 100" list.

**Bulk table only.** The bulk `nuclides=all` ground-states table also has decay modes that current ENSDF and the per-nuclide query do not. Examples: ²²⁹Ra `B- 100; A 100` (ENSDF `%B-=100`) and ²⁰²Pb `EC 100; A 1` (ENSDF `%EC=100`). It also carries older ENSDF snapshots for 460 nuclides, e.g. ⁶³V from 2008, `B-N 35`. See [livechart-bulk-ground-states.md](livechart-bulk-ground-states.md).

## What the card data should do

- `branch[SF]` for nuc-108-165 and nuc-112-169: if any Live Chart decay value is ingested, store it as `upper_limit` with value 12.5, never as a value. Note: "ENSDF %SF LE 12.5; API drops operator". The merged deck currently shows NUBASE2020's `SF ?`, which is consistent with this.
- nuc-56-61: β⁺p and β⁺α from the API must be read as "> 0 (unquantified)", not 0. Prefer NUBASE2020's 13(3) % for β⁺p.
- Never ingest a Live Chart `decay_N_%` as a value without checking it against NUBASE2020 or the ENSDF text. The deck currently takes branches from NUBASE2020 (`source_id=nubase2020`), which keeps its operators, so the deck is not affected today.
- If Live Chart branches are ever merged, use NUBASE2020's operator wherever [`livechart-branch-audit.csv`](livechart-branch-audit.csv) lists the nuclide. Add flag `livechart_branch_operator_lost`, and never sum Live Chart branches.
- Half-life: when NUBASE2020 says "symmetrized from", show the modal value with its asymmetric errors as the headline, and give NUBASE's symmetrized value as the evaluation. Add flag `nubase_symmetrized_few_event`.
