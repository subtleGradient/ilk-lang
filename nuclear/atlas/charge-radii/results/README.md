# Radius residuals: one chart-wide law and 13 matched light identities

**The fixed law misses the broad-use gate. The upstream replay passes the gate for one coverage-only audit.** These are separate decisions: the law was tested against 908 evaluated radii; the replay reaches only 13 identities through A=14.

### Where the size law misses

![Signed law errors across the full published mass range](chart.svg)

The fixed comparator converts a sharp bulk radius to an rms charge radius by assuming uniform charge density: `sqrt(3/5) × 1.2 × A^(1/3)` fm. Positive error means too large. The overall median signed error is −0.106 fm. The law tends to underestimate the radii, most strongly at low mass. The chart-wide P90 absolute error (0.239 fm) hides a miss: for **A=16–39**, even the lower sensitivity endpoint (0.415 fm) exceeds the 0.30 fm project tolerance.

| A | Published / atlas | Median signed (fm) | Median absolute (fm) | P90 absolute [lower, upper] (fm) |
|---|---:|---:|---:|---:|
| 1–4 | 5 / 9 | −0.419 | 0.419 | 0.971 [0.962, 0.980] |
| 5–15 | 18 / 62 | −0.365 | 0.365 | 0.868 [0.852, 0.884] |
| 16–39 | 51 / 232 | −0.300 | 0.300 | 0.449 [0.415, 0.478] |
| 40–99 | 191 / 820 | −0.154 | 0.154 | 0.262 [0.259, 0.268] |
| 100–199 | 519 / 1,614 | −0.102 | 0.102 | 0.156 [0.142, 0.189] |
| ≥200 | 124 / 821 | −0.058 | 0.058 | 0.090 [0.059, 0.108] |

The [chart export](chart.csv) retains all 3,558 identities; 2,650 have blank residuals. The 48 preliminary-only identities remain unscored, and the 99 preliminary/published overlaps use only the published value. The law omits surface diffuseness, deformation, clustering and intrinsic nucleon charge structure. A<16 is explicitly extrapolation; the boundary is a reporting convention.

### What the printed upstream values support

![Matched law and variant signed errors, including fit targets](matched.svg)

The [variant export](variants.csv) preserves all 33 rows. On 13 matched identities, 28 descriptive variants enter the summaries. The inverse-boundary proton and radius-fit deuteron are plotted but excluded from all performance statistics. The free neutron's two signed mean-square rows (fm²) and the ⁸Be ground-resonance proxy have no rms score.

For each identity, take the median absolute error across its descriptive variants. The median of these 13 [identity medians](identities.csv) is **0.0645 fm**, with sensitivity enclosure **[0.0445, 0.0917] fm**; their nearest-rank P90 is **0.1959 fm**. On the same 13 identities the fixed law has median absolute error 0.4251 fm and P90 0.9000 fm. The [frozen decision](decisions.csv) uses within-identity comparisons, not those marginal medians: **12/13** upstream upper endpoints lie strictly below their own law lower endpoint (seven required). The upstream median upper endpoint is below 0.30 fm. This authorizes one audit of whether a fixed route can emit additional compatible outputs without per-isotope design; no such outputs were produced here.

The [summary table](summary.csv) includes every bin and paired sensitivity endpoint. The eight matched identities at A=5–15 all use Module 04, and repeated bank outputs are retained. These are neither independent tests nor chart-wide evidence for upstream accuracy. Published references are evaluated radii, sometimes inferred from relative measurements. Enclosures propagate the quoted reference uncertainty and verified print half-widths separately from model error. Reference shifts are shared within an identity; the endpoint summaries are conservative bounds, not confidence intervals or jointly attainable extremes.

### Reproduce

The [contract](../protocol.md) was committed at `c4a269c`. The [count-only tosh receipt](../freeze-2026-12-06.json) was fetched and committed at `da2b3eb` before scoring. From the repo root, the two independent invocations were each:

```sh
tools/ilk-remote --lane radius-wide --no-merge --fetch nuclear/atlas/charge-radii/results/ tosh -- python3 nuclear/atlas/charge-radii/compare.py score
```

The [first-pass SHA-256 list](../repeat.sha256) matched the second fetch for all five numeric tables and both SVGs (`sha256sum -c nuclear/atlas/charge-radii/repeat.sha256`). No solver, recalibration or variant selection was used.
