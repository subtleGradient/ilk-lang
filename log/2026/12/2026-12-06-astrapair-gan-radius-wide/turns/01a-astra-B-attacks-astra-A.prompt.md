You are side B (astra-B); the other side is astra-A.

ROLE: attacker. Below is the QUESTION and the OTHER SIDE'S current plan. Attack it, quads-prep style:
1. Falsification: facts, files or published measurements that contradict it (check them; cite them).
2. Stress test: what-ifs and edge cases that break it (be creative, then judge which are real).
3. Practical and stakeholder audit: will it actually run on the available hardware and budget, and will the intent
   holder accept it? Name unstated fears or trust objections if they would sink it.
Rank objections as BLOCKING (the plan is wrong or unsafe to act on until fixed) or MINOR. Say what the plan gets
right too, briefly. End with exactly one line: VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): log/2026/12/2026-12-06-astrapair-gan-radius-wide.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
# How should we show the gamut of charge-radius errors without selecting favorable variants?

Use the [chart-wide census](../atlas/charge-radii/README.md): 908 published rms radii, 30 upstream rows covering 13 directly matchable identities, preliminary-only rows separate. Prior: a single geometric radius law is a cheap descriptive comparator, not precision theory, and charge radius differs from sharp matter radius. Decide exact reference edition/subset, dimensioned fixed baseline (or abstain if missing coefficient provenance), physical applicability, residual sign/units, robust descriptive metrics by prespecified mass ranges, uncertainties and treatment of output rounding, and handling of multiple upstream variants and fitted values. Freeze runner on tosh before comparison. Prefer showing every row/variant and one neutral group summary (no best-of). No new fits after seeing errors. No ranking missing outputs as wrong, measured radius as theory, or legacy script values as new independent tests. Include a simple decision rule for whether cheap law or upstream is worth further broad exploration; no new single-isotope work. Do not perform any residual comparison in the debate.



===== CONTEXT FILE nuclear/atlas/charge-radii/README.md =====
# Ground-state rms charge-radius census

Of the 3,558 [atlas ground-state identities](../ground-states.csv), **908 have a published evaluated rms charge radius; 2,650 do not** in this edition. The [coverage CSV](coverage.csv) retains every identity in atlas order. Of the 147 identities with preliminary values, 99 also have published rms values and 48 have preliminary values only. Neither column fills gaps in the other.

## Source and units

I. Angeli and K. P. Marinova, *Table of experimental nuclear ground state charge radii: An update*, Atomic Data and Nuclear Data Tables 99 (2013), 69–95, [DOI:10.1016/j.adt.2011.12.006](https://doi.org/10.1016/j.adt.2011.12.006). The [IAEA electronic table](https://www-nds.iaea.org/radii/charge_radii.csv) carries separate published and preliminary columns. The [frozen CSV](charge_radii.csv) is from [archive revision 532c8ac](https://raw.githubusercontent.com/Armatores/Simureality/532c8ac2ffb75e652dcf82c181eebd27461adc10/charge_radii.csv); its bytes also matched the CSV body served by [a text relay of the IAEA URL](https://r.jina.ai/https://www-nds.iaea.org/radii/charge_radii.csv). SHA-256: `683d028dae93235376ddf7a345f736561ee7c0dba070091912c034bdf740eee6`. Original header:

```csv
z,symbol,n,a,radius_val,radius_unc,radius_preliminary_val,radius_preliminary_unc
```

`source_line` is one-based including the header. Values and absolute uncertainties are copied as decimal strings in fm, including trailing zeros. The exception is the free neutron: its `−0.1149 ± 0.0027` is a signed mean-square charge radius in fm², recorded in separate columns. Blank fields mean absent, never zero. The table gives evaluated results, including radii inferred from relative measurements; it does not identify the measurement method per row. No entry is classified here as an individual direct measurement.

## Intersection with upstream

The [radius variants](upstream-radius-variants.csv) preserve all original fields of all 33 radius rows in [observations.csv](../upstream/observations.csv), including printed references, calibration labels and stdout locations. The published rms intersection requires matching `(Z,A)`, ground state, no final state, `rms_charge_radius`, fm, a published value, and no proxy flag.

| Result | Upstream rows | Identities |
|---|---:|---:|
| Published ground-state rms available | 30 (28 descriptive; 2 fit targets) | 13 |
| Free neutron: signed mean-square only | 2 (1 descriptive; 1 fit target) | 1 |
| ⁸Be: ground resonance, proxy reference, no evaluated radius in this table | 1 | 1 |

Counts measure identity and observable availability. Variants are not independent measurements. No residuals or accuracy comparisons were computed; those require a separate preregistration.

From the repository root, run `python3 nuclear/atlas/charge-radii/census.py` to verify the source checksum, rebuild both CSVs offline with the standard library, and print the counts.



===== OTHER SIDE'S PLAN =====
**Use two panels with different denominators.** Show the fixed geometric law on all 908 published radii. Show upstream beside that *same* law on the 13 matched identities, with every variant visible. The second panel describes a light-nucleus replay through \(A=14\); it is not a chart-wide contest.

**Freeze the reference and the law.** Use Angeli & Marinova, *ADNDT* 99 (2013), 69–95, [DOI](https://doi.org/10.1016/j.adt.2011.12.006), as transcribed in the [frozen census](nuclear/atlas/charge-radii/README.md), archive `532c8ac`, CSV SHA-256 `683d028dae93235376ddf7a345f736561ee7c0dba070091912c034bdf740eee6`. Reference \(r\) is the **published evaluated ground-state rms charge radius in fm**, not necessarily an individual direct measurement. Leave 2,650 missing published rms cells blank. Show preliminary availability separately: 99 overlaps use only the published value for comparison; 48 preliminary-only identities receive no residual.

Fix \(R=(1.2\,\mathrm{fm})A^{1/3}\), using [OpenStax, *University Physics Volume 3*, §10.1, Eq. 10.3 and “Nuclear Size”](https://openstax.org/books/university-physics-volume-3/pages/10-1-properties-of-nuclei) (checked 2026-12-06). That coefficient describes a bulk nuclear radius, **not** an rms charge-radius coefficient. Our additional assumption is uniform charge filling a sphere with that edge: \(\int_0^R s^4ds/\int_0^R s^2ds=3R^2/5\), hence the comparator is \(p=\sqrt{3/5}\,R\). Keep 1.2 fixed as a convention, not a precision determination. It models a saturated bulk size, not diffuseness, deformation, finite nucleon charge structure, or isotope-specific clustering. Show \(A<16\), including the proton, explicitly as extrapolation; do not silently drop it or use success against it to claim superiority over a precision theory.

**What to show.**

* For each evaluated identity give \((Z,A)\), source line, \(r,u_r,p\), signed \(e=p-r\) (positive = too large), and \(|e|\), all lengths in fm. Plot every signed residual against \(A\) with a zero line and no clipped tails. Fix disjoint bins **1–4, 5–15, 16–39, 40–99, 100–199, ≥200** before scoring. For the law report overall and by bin: evaluated/atlas counts, median signed error, median absolute error, and 90th percentile absolute error. Use empirical quantiles with linear interpolation at zero-based index \((n-1)q\); empty bins get count zero and no statistic. These are descriptions of the available identities, not population estimates.
* Preserve all 33 [upstream radius rows](nuclear/atlas/charge-radii/upstream-radius-variants.csv) and their stdout locators, printed decimals, approximation, variant and calibration labels. Join by \((Z,A)\), ground state, empty final state, `rms_charge_radius`, `fm`, non-proxy and published rms present. Display all 30 matched residuals, including the two `fit_target` rows with distinct open symbols. Print the two free-neutron rows (signed mean-square, fm²) and the ⁸Be resonance proxy in an exclusions table with no rms score. The replay’s `upstream_reference` is metadata, never the comparison column.
* Use **one neutral within-identity summary**: \(m_i=\mathrm{median}_v|p_{iv}-r_i|\) over the 28 `descriptive` rows grouped by identity. This describes the *listed rows*, not independent draws or a deployable median predictor. It cannot cancel opposite errors. Keep repeated outputs visible and label shared lineage; never pick the closest row, pool variants as nuclei, or replace an absent descriptive row with a fit. Alongside all individual signed dots show a table of \(m_i\), variant count and paired law \(|e_i|\). Summarize the two absolute-error columns by median and 90th percentile over the **same identities**, overall and by the frozen bins. Keep the matched-identity denominator visible even when small. No upstream statistic for unrepresented masses. In particular the inverse-boundary proton and radius-fit deuteron are calibration displays, not fresh tests; even the descriptive rows include calibrated interactions. No legacy replay is new independent evidence.

**Precision.** Preserve evaluated decimal strings and quoted absolute uncertainties; blank is unknown. Calculate before display rounding. For a replay value printed to increment \(d\), retain its central residual and show the rounding interval \(e\pm d/2\) if nearest rounding is documented; otherwise label that interval conditional and use \(\pm d\) for decision sensitivity if ordinary decimal truncation or rounding can be verified. If neither can be verified, leave that decision unresolved. Carry \(r\pm u_r\) separately as a reference sensitivity, not a hard physical bound. For decision checks widen each signed interval by \(u_r\), then map it through absolute value (lower endpoint zero if it crosses zero); propagate lower and upper endpoints through the prespecified medians and quantiles. Do not add display rounding to the formula, turn a print digit into a model standard deviation, or compute significance from assumed independent isotope errors.

**Cheapest first step and stop conditions.** On tosh run `tools/ilk-remote --no-merge tosh -- python3 nuclear/atlas/charge-radii/census.py` from the repo root. This is a count/checksum pass only. Next commit the protocol, input manifest, and proposed stdlib runner `nuclear/atlas/charge-radii/compare.py`; test sign, bins, even-count medians, interval crossing zero, fit exclusion and missingness on synthetic fixtures. Before any real residual run, record on tosh the hashes of the synced runner, protocol, census inputs/outputs and replay inventory, host, Python version and command; archive that receipt against the local commit. Require the scoring invocation to verify those hashes. Abort on drift, nonunique census keys, incompatible joins, failed fixtures or counts other than the frozen census. Success means every source row is traceable to a plotted/exported result or an explicit exclusion, and a second invocation produces identical result CSVs. I inspected the census code and inventory; I did not execute the runner or compare residuals.

**Decision rule, fixed now.** For a coarse atlas, adopt **0.30 fm** as a project tolerance, not experimental precision. Retain the cheap law for further broad descriptive use if its upper-sensitivity 90th percentile absolute error is at most that tolerance in **each** populated \(A\ge16\) bin. Authorize one further **batch** upstream coverage study only if, on the fixed 13-identity panel, the median of the \(m_i\) upper endpoints is below **both** 0.30 fm and the paired law’s median absolute-error lower endpoint. This funds a coverage test, not a chart-wide accuracy claim. A clear miss means stop that branch; a decision dependent on rounding, missing uncertainty or an interval crossing the cutoff is inconclusive and does not trigger expansion. Publish the same tables regardless. No coefficient changes, variant switches, new fits or single-isotope follow-ups.

VERDICT: PROPOSAL