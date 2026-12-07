# Weird-item resolutions

Follow-ups to [samples/weird.md](../samples/weird.md): the most tractable anomalies, checked against primary sources. The sources were:

- the ENSDF dataset text (NNDC NuDat `getENSDFDatasets.jsp`);
- the NUBASE2020 paper PDF (AMDC), including its remarks;
- the IAEA Live Chart API, queried per nuclide and in bulk;
- NSR, INSPIRE and arXiv full texts.

Fetched 2026-12-06/07. Every number in these files is quoted from a fetched source or marked as our arithmetic.

| item | file | verdict | confidence | card action |
|---|---|---|---|---|
| ²⁴⁰Pu %SF 5.796 vs 5.769 × 10⁻⁶ (weird 22) | [pu240-sf-branch.md](pu240-sf-branch.md) | **transcription**: both cite Bélier et al. 2018 (PRC 98 034612) with identical ±39; one has swapped digits. *Which one* is unresolved (paper not readable here) | high (that it is a transposition) | flag `transcription_conflict`; keep NUBASE value; read the paper |
| ²⁷³Hs/²⁸¹Cn "α 100 % + SF 12.5 %" (weird 14), ¹¹⁷Ba "β⁺p 0 %" (15), branch sums > 100 % and limits shown as values (29–35) | [livechart-dropped-branch-operators.md](livechart-dropped-branch-operators.md) | **API export**: ENSDF says `%SF LE 12.5` and `%B+P>0`; the Live Chart has no operator field for branches. Whole chart: 70 nuclides where the API number equals NUBASE's limit, 68 nuclides with sums > 100 % (63 with Z ≥ 100), and 11/11 ENSDF spot checks confirmed. ²⁹F and ²⁷⁹Ds are *not* export bugs | high | never ingest Live Chart branches as values; [audit CSV](livechart-branch-audit.csv) ([script](scripts/branch_audit.py)) |
| ²⁷³Hs T½ 1.06 s vs 0.51 s (weird 3) | same file | **evaluation**: NUBASE symmetrizes 760(+710−240) ms → 1060(500) ms (reproduced); ENSDF uses 7 events, modal 0.51 s | high | flag `nubase_symmetrized_few_event` |
| ²⁸⁰Ds 25(20) ms vs 518 µs (weird 1, 11) | [ds280-half-life.md](ds280-half-life.md) | **evaluation**: NUBASE's 25(20) ms is the symmetrized form of *one tentative* RIKEN event (Δt 9.6 ms → 6.7 (+31.9 −3.0) ms; reproduced). 2021 TASCA (518 µs) is after the cut-off; the two times are statistically compatible | high | headline the events; flags `tentative_identification`, `superseded_by_post_cutoff_data` |
| ⁵³Ca 90 / 230 / 461 ms (weird 21) | [ca53-half-life.md](ca53-half-life.md) | **measurement**: three real experiments; both evaluations adopt the γ-gated 461(90) ms (Crawford 2010). Possible second β-decaying state. weird.md's "longer one slightly better" reverses Mantica's R² | high | flag `discrepant_measurements` |
| ²³¹Pa ²⁴Ne 2.2×, ²³F single event (weird 2) | [pa231-cluster-branch.md](pa231-cluster-branch.md) | **measurement**, cause unresolved (Tretyakova text not reachable). weird.md misreads ²³F: B(Ne/F) = 1347 > models means **less** F than predicted, and "4σ" is the charge identification | medium | flags `discrepant_measurements`; ²³F `single_event` |
| ¹²C/⁵⁶Fe ground states carrying excited-state moments | [livechart-bulk-ground-states.md](livechart-bulk-ground-states.md) | **API export**, bulk `nuclides=all` only: 412 values / 298 nuclides take an excited level's moment (332 the lowest such level), plus 154 differing and 4 orphan values. Per-nuclide queries are clean. The bulk table is also stale for 460 nuclides (76 Jπ differ, phantom ²²⁹Ra α 100 %) | high | moments already from L0; **also move ground-state Jπ off the bulk table** |
| ¹⁰He 260 ys vs Γ = 0.3 MeV | [he10-half-life.md](he10-half-life.md) | **evaluation** (cut-off lag): ENSDF 2004 uses the 1994 width; NUBASE2020 averages two 2010 widths of 1.76(27) MeV → 260(40) ys (reproduced) | high | prefer NUBASE; flag `model_dependent_width` |

Side findings:

- The INSPIRE abstract of Mantica 2008 prints "230(6) ms"; the paper says 230 ± 60 ms.
- ENSDF ²⁸⁰Ds writes `7 MS +32-2` while its own comment says 6.7 (+31.9 −3.0) ms.
- ENSDF ²⁷⁹Ds `%A=12.5$%SF=88.5` sums to 101 %.
- weird.md calls the ²⁴⁰Pu Live Chart row "ENSDF 2024". It is the 2025 NDS evaluation (NDS 206, 359) with a 2024 cut-off.

Items in weird.md not attempted: 4–9, 10, 12, 13, 16–20, 23–28. Item 10 (⁹¹ᵐY IT 100 + β⁻ 1.5) is probably the same operator loss; it is an isomer, so the ground-state audit does not cover it.

## Draft reports to database maintainers (not sent)

### A. IAEA NDS, Live Chart of Nuclides API (`nds.iaea.org/relnsd/v1/data`)

> Subject: Live Chart API: decay-branch limits served as values; bulk ground_states table assigns excited-state moments to ground states
>
> Dear Live Chart team,
>
> We use the relnsd v1 API and found two systematic issues (data retrieved 2026-12-07).
>
> 1. Decay-branch operators are lost. `levels` and `ground_states` have `operator_hl` for half-lives but no operator for `decay_N_%`. ENSDF limits and qualifiers are therefore served as plain numbers. Examples, with the ENSDF adopted record → API value:
>    - ²⁷³Hs and ²⁸¹Cn `%SF LE 12.5` → SF 12.5, next to A 100;
>    - ²⁶⁷Rf `%A LE 33.3` → 33.3;
>    - ²²C `%B-2N LT 37` → 37;
>    - ⁶³V `%B-N GT 29` → 29;
>    - ¹¹⁷Ba `%B+P>0$%B+A>0` → 0 and 0.
>
>    Against NUBASE2020 operators, about 70 ground states have a limit printed as a value, and 68 have exclusive branches summing to more than 100 %. A list is available on request. Could an operator column (e.g. `operator_1`) be added, as for half-lives?
>
> 2. `fields=ground_states&nuclides=all` differs from the per-nuclide query.
>    - Where ENSDF gives no ground-state moment, the bulk table often has an excited level's moment: 412 values on 298 nuclides. Examples: ¹²C 0⁺ Q = 0.06 b (2⁺₁ value); ⁵⁶Fe 0⁺ μ = 1.02, Q = −0.23 b (847 keV 2⁺); ¹⁸⁰Ta 1⁺ μ = 4.814, Q = 4.8 b (apparently the 9⁻ isomer). `nuclides=12c` returns empty moments, which is correct.
>    - For 460 nuclides the bulk rows carry an older ENSDF cut-off than the per-nuclide rows, e.g. ⁶³V 28-Aug-2008 vs 30-Sep-2023.
>    - Some bulk rows contain decay modes absent from ENSDF: ²²⁹Ra `A 100` (ENSDF `%B-=100`) and ²⁰²Pb `A 1` (ENSDF `%EC=100`).
>
> Thank you for maintaining the service.

### B. NUBASE2020 authors (AMDC) and the ENSDF A=240 evaluator (via NNDC)

> Subject: ²⁴⁰Pu %SF: 5.796(39)e-6 (NUBASE2020) vs 5.769(39)e-6 (ENSDF, NDS 206, 359 (2025))
>
> Both evaluations cite Bélier et al., Phys. Rev. C 98, 034612 (2018) (18Be29) as the only source of %SF for ²⁴⁰Pu, with the same uncertainty of 39 in the last digits, but the last two digits are transposed. We could not access the paper to check which is correct. Could you confirm the published value?

### C. NNDC / ENSDF (minor)

> 1. ²⁸⁰Ds Adopted Levels (NDS 156, 148 (2019)): the L record gives `7 MS +32-2`, but the comment gives 6.7 ms +31.9 −3.0 (2017Ka66). We expected −3. The 2021 TASCA observation (Såmark-Roth et al., PRL 126, 032503: fission 518 µs after α decay of ²⁸⁴Cn) post-dates this evaluation.
> 2. ²⁷⁹Ds Adopted Levels (NDS 182, 167 (2022)): `%A=12.5$%SF=88.5` sums to 101 % and has no uncertainties.

### D. INSPIRE (metadata)

> Record for Mantica et al., PRC 77, 014313 (2008) (arXiv:0801.0994): the abstract shows "230(6) ms" for ⁵³Ca. The paper's abstract, text and table give 230 ± 60 ms.
