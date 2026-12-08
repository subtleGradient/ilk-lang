# When evaluations disagree

Cards draw "measured" values from several evaluated sources: NUBASE2020/AME2020, ENSDF via the IAEA Live Chart API, NIST ASD, and the FRIB Discovery of Nuclides Project. Individual papers are used too. These sources **do not always agree**, and the reasons are mostly mundane:

1. **Different cut-off dates.** ENSDF mass-chain evaluations are updated one A-chain at a time; some are 15+ years old (e.g. A = 127 cut-off 2009, A = 263 cut-off 1999). NUBASE2020 has a 2020 cut-off. Newer measurements appear in one but not the other. Examples:
   - ⁴⁴S: 🍌 100(1) ms (NUBASE2020) vs 🍌 117(6) ms (ENSDF)
   - ¹²⁷Ag: 🍌 89(2) ms vs 🍌 109(25) ms
   - ²⁸⁰Ds: NUBASE2020 🍌 25(20) ms, while a 2021 single event fissioned at 518 µs
2. **Different averaging rules.** NUBASE symmetrises asymmetric uncertainties; ENSDF often keeps them ([half-life](half-life.md)).
3. **Discovery bookkeeping.** NUBASE's discovery year and the FRIB database's can differ:
   - ¹²¹ⁿSn: 1995 vs 1992
   - ⁴⁴ᵐS: 2005 vs 2010
   - ²⁸⁰Ds: 1999 vs 2021
4. **Branches that don't sum.** ENSDF rows exported by the Live Chart API sometimes list α 100 % *and* SF 12.5 % (²⁷³Hs, ²⁸¹Cn), or IT 100 % *and* β⁻ 1.5 % (⁹¹ᵐY). Others show 0 for a branch NUBASE gives as 13(3) % (¹¹⁷Ba β⁺p). The anomaly investigation found that most of these are **API export artefacts**: ENSDF limits such as `%SF LE 12.5` lose their operator in the Live Chart API. ²⁹F and ²⁷⁹Ds are genuine ENSDF values. See [livechart-dropped-branch-operators](../weird/livechart-dropped-branch-operators.md). Cards should never ingest Live Chart branch percentages as values.
5. **Retracted states.** NUBASE keeps 16 rows flagged "non-exist" (RN); see [nubase-flags](nubase-flags.md).
6. **Post-evaluation discoveries.** Nuclides found after 2020 (¹⁴⁹Lu 2022, ¹²⁴Nd 2025, ²⁰⁰Re 2026) are absent from NUBASE2020 or present only as systematics.

**Card policy, as practised in the dossiers:**
- Show both values when they differ by more than about 1σ, each with its source and cut-off.
- Do not average them by hand.
- Log the case in [samples/weird.md](../samples/weird.md) with a "likely cause" line.

The measured-layer build has its own cross-check table (`data/ensdf/crosscheck_nubase.csv`).
