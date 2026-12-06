You are side B (astra-B); the other side is astra-A.

ROLE: auditor. Below is the QUESTION and the SYNTHESIS written by the other side from both plans. Audit it
as an attacker would (falsification, stress test, practical/stakeholder audit), and also check that it did not drop
a correct objection or misrepresent your side's plan. End with exactly one line:
VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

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



===== SYNTHESIS =====
**Publish two panels, not a leaderboard.** The chart-wide panel asks where one fixed size law misses across 908 evaluated radii. The paired panel shows every upstream variant beside that same law on the 13 identities both cover. Those 13 reach only \(A=14\); even a favorable result there cannot establish chart-wide accuracy. This is a preregistration: no residual comparison has been performed and the runner has not yet been frozen on tosh.

### Reference and comparator

Use Angeli & Marinova, *Atomic Data and Nuclear Data Tables* 99 (2013), 69–95 ([DOI](https://doi.org/10.1016/j.adt.2011.12.006)), specifically the [frozen electronic census](nuclear/atlas/charge-radii/README.md) at archive revision `532c8ac`, source CSV SHA-256 `683d028dae93235376ddf7a345f736561ee7c0dba070091912c034bdf740eee6`. The reference \(r_i\) is the published evaluated ground-state **rms charge radius** in fm, not a theoretical prediction or necessarily a direct absolute measurement. Retain all 3,558 atlas identities in the coverage export; 2,650 have no published rms residual. Show preliminary columns separately: use only the published value for the 99 overlaps, and score none of the 48 preliminary-only identities.

Fix the sharp outer radius at \(R=(1.2\,\mathrm{fm})A^{1/3}\), using Ling, Sanny & Moebs, *University Physics Volume 3* (2016), [§10.1, Eq. 10.3 and accompanying coefficient](https://openstax.org/books/university-physics-volume-3/pages/10-1-properties-of-nuclei). The source gives an approximate **bulk radius**. Our additional assumption is uniform charge density out to that edge. Since \(\langle s^2\rangle=\int_0^R s^4ds/\int_0^R s^2ds=3R^2/5\), the **only scored law** is \(p_i=\sqrt{3/5}\,R\). It has no correction for surface diffuseness, deformation, clustering or intrinsic nucleon charge structure. Treat \(A<16\), including the proton and the entire upstream panel, as extrapolation. This cutoff is a reporting convention, not a physical transition.

### Panels and statistics

1. **Chart-wide:** Plot every published identity at its \(A\), with signed error \(e=p-r\) in fm: **positive means too large**. Show zero and the full range. Export \((Z,A)\), source line, original reference and uncertainty strings, output, \(e\) and \(|e|\). Overall and in the fixed bins **1–4, 5–15, 16–39, 40–99, 100–199, ≥200**, give published/atlas counts, median signed error, median absolute error and P90 absolute error. Weight each identity once. Use the midpoint median for even counts and nearest-rank P90 (sorted observation \(\lceil0.9n\rceil\), one-based); label singletons and leave empty-bin statistics blank.
2. **Paired replay:** Use the named `value` field in the [frozen variant inventory](nuclear/atlas/charge-radii/upstream-radius-variants.csv) at upstream revision `cb149d3`. Require matching \((Z,A)\), ground state, no final state, `rms_charge_radius`, fm, a published rms reference, and no proxy flag. Plot one strip per identity in \((A,Z)\) order, with one law mark and one labeled signed-error mark per matched row. Offset coincident marks *across* the error axis so their values remain exact. Preserve printed digits, variant, approximation, calibration status, stdout path/line and replay receipt. `upstream_reference` is metadata, never the scoring reference.
3. **Account for all 33 rows.** Display all 30 matches. Mark the inverse-boundary proton and radius-fit deuteron as **fit targets**, visible but excluded from every performance statistic and decision. List the two free-neutron rows (signed mean-square radius, fm²) and the \(^{8}\)Be resonance/proxy row separately, without rms scores. Missing or incompatible output is not an error of any magnitude.
4. **One upstream summary per identity:** \(m_i=\operatorname{median}_{v}|p_{iv}-r_i|\) over its listed `descriptive` rows. This prevents opposite misses from cancelling without selecting the closest variant. Tabulate \(m_i\), descriptive-row count and paired law error \(|p_i-r_i|\); give median and P90 of each column overall and by the same bins, with identity and variant counts. The 28 descriptive rows represent 13 identities, not 28 independent tests. Keep repeated bank outputs and flag shared lineage: all eight matched identities in the 5–15 bin draw their descriptive outputs from Module 04. Neither the summaries nor the replay constitute a new predictor or an independent validation.

### Precision and freeze

Retain each quoted absolute reference uncertainty \(u_i\) in fm. Before scoring, record the model field, pinned script hash and formatter for each stdout row family. For last-place increment \(q\), use print sensitivity \(\pm q/2\) for verified nearest rounding and conservatively \(\pm q\) for verified truncation; unknown is not zero. Do not round the law or intermediate residuals for display before scoring. Show print resolution separately from reference sensitivity. For decisions, widen the signed-error interval by \(u_i\), map through absolute value (lower endpoint zero if it crosses zero), then apply the frozen statistics to lower and upper endpoints separately. The reference shift is shared within an identity: these are conservative enclosures, not jointly attainable extremes, confidence intervals or model uncertainties. Do not inverse-variance weight the census.

Commit the protocol, proposed stdlib `nuclear/atlas/charge-radii/compare.py`, synthetic fixtures and input/provenance manifest before scoring. Derive expected hashes from committed blobs (`git show "$REV:$path"`), not the live worktree. Use [the remote wrapper](tools/ilk-remote) with `--lane radius-wide --no-merge tosh`. In **one count-only invocation**, verify synced inputs, run `python3 nuclear/atlas/charge-radii/census.py`, then verify both regenerated CSVs against the committed hashes before another sync can replace them. Test sign, bin edges, quantiles, interval crossing zero, fit exclusion, missingness and unit mismatch on fixtures. Include two variants sharing a stdout line with a separate printed reference: neither row may disappear or score the reference as the model value.

Fetch and archive a dated tosh freeze receipt outside the resynced lane **before** real scoring: local revision, manifest digest, verified hashes, fixture results, host, Python version and exact scoring invocation. Require the scorer to verify the receipted bytes. Stop on drift, duplicate census keys, unexpected joins or counts, or failed fixtures. Require two invocations to reproduce byte-identical numeric tables accounting for all 908 law rows and all 33 upstream rows. No solver or GPU run is needed.

### Decision

Use **0.30 fm** as a coarse project tolerance, not a claim about experimental precision. Retain the cheap law for broad descriptive work only if the upper-sensitivity P90 is at most 0.30 fm in **each** populated \(A\ge16\) bin. For upstream, authorize one batch **coverage audit** only if the median of the 13 upper endpoints of \(m_i\) is at most 0.30 fm **and** at least seven identities have an \(m_i\) upper endpoint strictly below their **own** law lower endpoint. The audit asks whether a fixed route can emit additional compatible outputs without per-isotope design. If none exists, stop; that is a coverage finding, not an accuracy failure. A clear miss stops the branch; an unresolved sensitivity or missing bound that could change the decision is inconclusive and does not authorize expansion. Publish both panels regardless. No post-error fitting, variant switching or single-isotope follow-up.

### Open disagreements

The choices were methodological, not disputes about the reference. Use the six-bin split rather than pooling all \(A\ge121\), to keep the heaviest nuclei visible; use nearest-rank P90 rather than interpolation so the reported tail corresponds to an observed error. For upstream spending, use an absolute tolerance plus a majority of within-identity improvements rather than a ratio of marginal medians: different identities can supply those medians, and a relative win alone can leave both methods unusable. Keep P90 visible rather than making the tail of 13 legacy cases a separate funding test.

VERDICT: SYNTHESIS