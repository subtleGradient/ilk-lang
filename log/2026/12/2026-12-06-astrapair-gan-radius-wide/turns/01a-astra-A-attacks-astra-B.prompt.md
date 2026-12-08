You are side A (astra-A); the other side is astra-B.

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
**Publish two panels, not a leaderboard.** The first shows where one fixed size law misses across the 908 published radii. The second shows every upstream variant beside that same law on the 13 matched identities. Only the second panel supports a paired comparison; it covers \(A=1\) through 14, not the chart at large.

**Reference and scope.** Use only `radius_val` and `radius_unc` from the frozen Angeli–Marinova evaluation (2013, [DOI](https://doi.org/10.1016/j.adt.2011.12.006)), archive revision `532c8ac`, SHA-256 `683d028dae93235376ddf7a345f736561ee7c0dba070091912c034bdf740eee6`. Use the [census join](nuclear/atlas/charge-radii/census.py): same \((Z,A)\), ground state, no final state, rms **charge** radius in fm, published entry, no proxy. These are evaluated experimental references, not theoretical outputs or necessarily direct absolute measurements. Keep all 3,558 identities in the coverage file; the 2,650 without published rms values have no error. Show preliminary values separately (99 overlapping, 48 preliminary-only); never substitute or count them a second time. List the two signed neutron fm² rows and the \(^{8}\)Be resonance/proxy row with reasons for exclusion; neither a square root nor a proxy repairs that mismatch.

**Fixed comparator.** Use \(R=(1.2\ {\rm fm})A^{1/3}\) for the *outer radius* of a sphere, following Ling, Sanny & Moebs, *University Physics Volume 3* (2016), [§10.1, Eq. 10.3 and accompanying coefficient](https://openstax.org/books/university-physics-volume-3/pages/10-1-properties-of-nuclei). My additional assumption is constant charge density out to that edge. Then \(\int_0^R r^4dr/\int_0^R r^2dr=3R^2/5\), so the **only scored law** is \(r_{\rm geom}=\sqrt{3/5}\,R\). The source coefficient is approximate and empirical, fixed here by convention, not an independently established precision charge-radius coefficient. No adjustment for diffuseness, neutron skin, deformation, intrinsic nucleon size or cluster structure. Use \(A\ge21\) as an operational bulk-size stratum, not a physical phase boundary. Show lighter nuclei, including the proton, explicitly as extrapolations; do not let their inclusion depend on their errors.

**What the reader sees.**

* In the chart panel, give each published identity one point at \(A\), with signed residual \(d=r_{\rm output}-r_{\rm eval}\) in fm (positive means too large), a zero line and no clipped tails. Export exact input strings, source lines, calculated radii, \(d\), \(|d|\), and \(100d/r_{\rm eval}\) in percent. For all published identities and separately for \(A=1\!:\!4,\ 5\!:\!20,\ 21\!:\!60,\ 61\!:\!120,\ 121+\), report coverage counts, median signed error, median absolute error, and 90th percentile absolute error in fm. Use equal identity weights, ordinary midpoint median for even counts, nearest-rank P90; mark empty bins NA and singletons as such.
* In the paired panel, use one strip per identity in \((A,Z)\) order, one labeled mark per [original variant](nuclear/atlas/charge-radii/upstream-radius-variants.csv), and one law mark. Offset coincident marks vertically, never drop ties or repeated bank outputs. Retain approximation, calibration, printed comparator, upstream revision `cb149d3`, stdout path/line and receipt link. The printed comparator is metadata, not our reference. Show the proton inverse-boundary and deuteron radius-fit rows with hollow marks labeled **fit target**; exclude both from every performance summary, even if the published edition differs from the fit reference.
* Use one neutral upstream reduction: for each identity take the median **absolute residual over its descriptive rows**. Do not take the absolute residual of a median prediction: opposite misses could cancel. This statistic describes the listed outputs, not a new predictor, and repeated outputs still reflect the inventory’s composition. Summarize those 13 numbers by median and P90 overall and in the same mass bins, alongside the corresponding law absolute errors on **exactly those identities**. Give both identity and variant counts. The 28 descriptive rows are neither 28 independent tests nor a blinded sample; several share calibrated inputs. No best variant, fitted ensemble, or extrapolated upstream accuracy for empty bins.

**Precision.** Keep the evaluation’s absolute uncertainty \(u\) in fm alongside each row; don’t weight by \(1/u^2\) or infer independent Gaussian errors along isotope chains. Parse each stdout value as its printed decimal, including trailing zeros. For documented rounding to nearest with last-place unit \(q\), show a rounding sensitivity of \(\pm q/2\); use \(\pm q\) for known truncation and flag unknown formatting rather than asserting a bound. Do not round calculated law values before subtraction. Show evaluation uncertainty separately from printing resolution: shifting the reference through \(r_{\rm eval}\pm u\) shifts \(d\) by \(\mp u\). These are sensitivity bands, not model uncertainties or confidence intervals. For decisions propagate the combined endpoint range through absolute value (lower bound zero if it crosses zero) and then the prespecified quantiles. A missing uncertainty or unknown print bound is not zero; mark the affected decision indeterminate unless it follows without that bound.

**Cheapest step and freeze.** First, on tosh, regenerate the two census CSVs in a scratch lane with `tools/ilk-remote --lane radius-wide --no-merge tosh -- python3 nuclear/atlas/charge-radii/census.py`; check byte identity with the committed CSVs and the stated counts. No subtraction or model replay is needed. Before scoring, commit a new stdlib `nuclear/atlas/charge-radii/compare.py`, protocol, synthetic fixtures and SHA-256 manifest covering runner, protocol, inputs and provenance. On tosh run synthetic tests for sign, ties, even medians, a residual interval crossing zero, fit exclusion, missing data and unit mismatch. Record the tosh manifest digest, local commit, Python version and exact invocation in a dated freeze receipt **before** enabling the real-data run. Since the remote wrapper syncs working files, require the scorer to verify the receipted hashes, not just a branch name. Stop on drift, lost rows, duplicate reference keys or count mismatch. Success means another invocation on those bytes recreates identical numeric tables with 908 law rows and all 33 upstream rows accounted for. I inspected the census code and variant inventory; no runner was frozen or residual comparison performed in this debate.

**Decision fixed in advance.** For a coarse chart descriptor, retain the law for further broad work only if P90 absolute error is at most **0.30 fm in each bulk bin**. For upstream, commission at most one further *batch* exploration if its identity-weighted median absolute error on the 13 is at most **80%** of the paired law median and its paired P90 is no worse than the law’s. These are proposed effort thresholds, not physical precision claims. Require passage even at conservative sensitivity endpoints; a clear miss stops that branch, and a boundary-sensitive result is inconclusive, not a pass. Passing on the light panel warrants testing transfer, not claiming it. Publish both panels regardless; no post-error fitting, variant switching or single-isotope rescue runs.

VERDICT: PROPOSAL