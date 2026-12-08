# Live Chart bulk `ground_states` table: excited-state moments on ground states, and stale rows

Confirms and characterizes the defect noted in [data/ensdf/README.md § moments.csv](../data/ensdf/README.md#momentscsv). For example, ¹²C 0⁺ gets Q = 0.06 b, and ⁵⁶Fe 0⁺ gets μ = 1.02 and Q = −0.23 b.

## Question

Is the moment misassignment in ENSDF, in Stone's moment tables, or in the API export? How many nuclides does it affect, and what is the pattern?

## Sources (all fetched 2026-12-07 UTC from `https://nds.iaea.org/relnsd/v1/data`)

| query | ¹²C (0⁺) | ⁵⁶Fe (0⁺) | ¹⁸⁰Ta (1⁺) | ²⁰Ne (0⁺) |
|---|---|---|---|---|
| `fields=ground_states&nuclides=all` (bulk) | μ —, **Q 0.06 (3)** | **μ 1.02 (11), Q −0.23 (3)** | **μ 4.814 (12), Q 4.8 (3)** | **μ 1.08 (8), Q −0.23 (3)** |
| `fields=ground_states&nuclides=12c` etc. (per nuclide) | μ —, Q — | μ —, Q — | μ —, Q — | not queried |
| `fields=levels` L0 row (our `levels.csv`) | none | none | none | none |

Our local copies are `data/ensdf/raw/ground_states_all.csv` (bulk), `raw/levels/*.csv`, and `moments.csv`, which has the audit status for each value.

## Pattern (our analysis of the full chart)

1. **Only the bulk `nuclides=all` export is affected.** A sample of 25 `gs_table_value_of_L<k>` rows, re-queried per nuclide, had an empty moment in **25/25**. A sample of 25 `gs_table_differs_from_levels_L0` rows had a per-nuclide value different from the bulk value in **25/25**. Of these, the 12 we compared with ENSDF L0 matched it exactly (e.g. ⁴⁸V: bulk μ 2.012, per-nuclide 2.005, ENSDF L0 2.005). The `gs_table_only` rows (4/4) were empty per nuclide.
2. **When it happens.** In **412 values on 298 nuclides**, the ground state has *no* moment of that kind in ENSDF, and the bulk export fills the slot with an excited level's moment:
   - the **lowest** excited level carrying that moment in 332/412 cases;
   - the second-lowest in 53;
   - a higher one in the remaining 27, with no single rule found (we tested max |value|, last level, smallest uncertainty and longest half-life).

   In all 412 cases the donor level's Jπ differs from the ground state's, which is how the error shows: 0⁺ states with Q ≠ 0. A further **154** values differ from the ENSDF L0 value by small amounts (e.g. ⁴⁷Ti −0.78814 vs −0.7865). They look like another compilation or edition of the same ground-state moment. **4** have no match at all (e.g. ¹⁸⁰Ta μ = 4.814, probably the 9⁻ isomer's). In total, 439 nuclides have at least one bulk-table moment that should not be used.
3. **Not staleness.** For 272 of the 298 nuclides with misplaced moments, the bulk table's ENSDF cut-off is identical to the per-nuclide one. So this is a join fault in building the bulk table, not an old snapshot. Our guess: it joins the moment table on (Z, N) without restricting to the ground-state level.
4. **Separately, the bulk table is partly stale.** Its `ENSDFpublicationcut-off` differs from the per-nuclide `levels` data for **460 of 3384** nuclides. Examples: ⁶³V 28-Aug-2008 vs 30-Sep-2023; ²⁵Si 1-Feb-2008 vs 31-May-2025. Because of this:
   - Jπ differs on 76 nuclides (e.g. ²⁵Si `5/2+` vs `(5/2+)`, ³²Na `(3- 4-)` vs `(3-)`, and ²⁵O blank vs `(3/2+)`);
   - decay modes differ on 695 (613 with extra modes, 59 with different values, 16 missing modes, 7 with different modes).

   Some of the extra modes appear in neither current ENSDF nor the per-nuclide query: ²²⁹Ra `A 100` and ²⁰²Pb `A 1`. Their adopted ENSDF datasets say `%B-=100` and `%EC=100` respectively.

## Verdict

**API export**, high confidence. The values in ENSDF/Stone are fine. The per-nuclide endpoint and the `levels` group are consistent with the ENSDF text, and the bulk `nuclides=all` ground-states table is not.

## What the card data should do

- Already done for moments: `parse.py` takes moments only from the `levels` L0 row. Keep that.
- **New:** `parse.py` still takes ground-state **Jπ and abundance** from the bulk table (`ground_states_all.csv`). Switch Jπ to the per-nuclide `levels` L0 row, or re-fetch `ground_states` one nuclide at a time. Until then, add flag `livechart_bulk_stale` to the 76 Jπ rows whose bulk and L0 values differ. Abundances all matched NUBASE2020, so they are fine.
- Update the README sentence "`nuclides=all` works only for ground_states": it works, but returns a different and partly wrong table.
