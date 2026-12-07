# ¹¹B 5.02 MeV (3/2⁻₂) gamma branches: source audit

Task: [task-nuclear-calc-b11-source-audit](../../../.tasks/task-nuclear-calc-b11-source-audit.md). Gate: the "Evidence gate" section of the [gamma-pattern design FINAL](../../../log/2026/12/2026-12-07-astrapair-gan-gamma-patterns/FINAL.md), and item 1 of the [audit](../../../log/2026/12/2026-12-07-astrapair-gan-gamma-patterns/91-audit.md). This is a literature audit only. It uses no model calculation. By design it records no theoretical branch predictions for this level: some sources' abstracts mention shell-model work, and their numbers were neither read nor recorded. Branch values are in [b11-5020-branches.csv](../../cards/data/reference/b11-5020-branches.csv). Audit date: 2026-12-07.

## Verdict

**Two established branches; extras not testable.**

The ground and 1/2⁻₁ (2.12 MeV) branches are established. Four or more independent preparations place them quantitatively, and they agree. No accessed source documents a **95% upper limit** of ≤ 1% of the strongest direct photon for a third branch. The triton-gated study gives only "< 5%" for the 4.44 MeV daughter, which is 5.9% of the ground branch. The proton-gated 1965OL03 limit "< 0.3%" (0.35% of ground) would meet the floor numerically. However, its confidence level and construction are not stated in any evaluation, the original was not accessed, and it comes from a different preparation. No source gives a limit from the triton gate at the required level.

Kinematics narrows the window more than the gate text assumes. Below 5.020 MeV the only known ¹¹B levels are g.s., 2.125 MeV and 4.445 MeV. Every listed evaluation (1968AJ02 Table 11.9, 1975AJ02 and 1980AJ01 Table 11.4, 1985AJ01 Table 11.4, 2012KE01 Table 11.19) shows no other bound level below 5.02 MeV. So the only possible extra primary photon in 0.30–6.00 MeV is **5.02 → 4.44 at E_γ = 575.30 keV**. This value is recoil-corrected from the adopted levels 5020.3(3) and 4444.98(7) keV. An unknown level below 5.02 MeV would also need to be excluded; the evaluations do not address that explicitly. The single action that could change the verdict is to obtain 1965OL03 and 1982MI08 in full text (APS, paywalled) and recover the 575 keV limit's operator, confidence level, efficiency and background (see Gaps).

## Frozen experimental ratio interval

R ≡ I_γ(5.02→2.12, 1/2⁻₁) / I_γ(5.02→g.s.)

| Construction | R central | 95% interval |
|---|---|---|
| 1982MI08 (adopted): b = 14.4 ± 0.6 %, two branches summing to 100, so R = b/(100−b) with b at ±1.96σ | 0.1682 | [0.1524, 0.1845] |
| 2009RU04 (NRF, 2012KE01 Table 11.31): 14.2 ± 0.6 / 85.8 ± 2.6, errors propagated as independent, Gaussian ±1.96σ | 0.1655 | [0.1486, 0.1824] |
| **Frozen: union of the two independent-preparation 95% intervals, rounded outward** | — | **[0.148, 0.185]** |
| For reference only, the triton gate (1963CA09): 15 ± 5 / 85 ± 5, b at ±1.96σ | 0.176 | [0.055, 0.330] |

Construction notes:
- Neither the evaluations nor the accessed abstracts state what the quoted ± means. The interval assumes 1σ, which is the TUNL evaluation convention. If the originals quote a different coverage, the interval must be rebuilt before scoring.
- The union is deliberately conservative. It assumes neither that the two measurements are independent nor that their systematics combine. A weighted combination would be narrower and was not used.
- The two preparations are β-decay (1982MI08) and polarized-photon resonance scattering (2009RU04). Neither has feeding from above: 2009RU04 is resonant absorption, and 1982MI08 records β-feeding of 5.02 directly. The 6.79→5.02 feeding is 4.0% of 6.79 decays, but that is a cascade into the level and does not change the intrinsic branch ratio. These preparations establish *intrinsic* ratios. They do not establish the triton gate's completeness.
- Older values that support the interval: 85 ± 2 / 15 ± 2 (1965OL03; R 95% [0.125, 0.233]); 88 ± 2 / 12 ± 2 (1968EA03); 88 ± 2.5 / 12 ± 2.5 (1968BE30); 83 ± 5 / 17 ± 5 (1971AL07, β-decay). All are compatible with the frozen interval at about 1.2σ or better.
- The upper end depends on the summing assessment below.

## Coincidence-summing assessment

The cascade sum 2895.30 + 2124.473 = 5019.773 keV lies 0.793 keV from the direct ground photon at 5018.98 keV. No Ge(Li)/HPGe or NaI detector resolves 0.8 keV at 5 MeV, so any true summing goes straight into the ground-branch peak.

- **Direction of bias is fixed.** Summing removes counts from the 2895 keV peak (factor 1 − ε_tot(2124)·W) and adds them to the 5019 keV peak. An uncorrected measurement therefore *underestimates* R. The true R would lie at or above the measured value. The lower end of the frozen interval is unaffected. The upper end is valid only if summing was corrected for, or is negligible.
- **Size of bias: not established.** For the bias to stay inside the quoted ±0.6 (about 4% of b), the total detection efficiency for 2124 keV in the summing geometry must be ≲ 2%. None of the accessed material gives detector geometry or a summing correction for 1982MI08 or 2009RU04. 2009RU04 used collimated-beam NRF, where detectors typically sit at large distance, so summing is plausibly small. The paper itself was not accessed to confirm this.
- **Empirical cross-check (not a bound).** Two different preparations and geometries give 14.4 ± 0.6 and 14.2 ± 0.6, a 0.24-point difference. Unless both share a similar summing loss, this argues that the bias is small compared with the quoted error.
- In the triton-gated 1963CA09 work, a two-parameter particle–γ analyzer with a coarse 256-channel γ axis was used. Its detector type and solid angle were not accessed, and summing there is unassessed.

## Triton-gated acquisition (1963CA09): what is and is not established

The source is R. R. Carlson and E. Norbeck, "Two-Parameter Analysis of Be10, B11, B12, and B13 Spectra", Phys. Rev. 131, 1204–1211 (1963), doi:10.1103/PhysRev.131.1204. Only the abstract was accessed, via OSTI record 4677741; the full text is paywalled and APS blocked access. The abstract states that ⁷Li was bombarded with 3 MeV ⁷Li ions and that γ-rays and the associated particles were measured in coincidence with "a 256 × 256-channel two-parameter analyzer". It states that γ emission from individual bound states was "obtained uncontaminated by cascade feeding of levels", and that the ¹¹B branching ratios "confirm previous measurements". The values come from TUNL 1968AJ02, ¹¹B reaction 8: 5.02→g.s. 85 ± 5%, →2.12 15 ± 5%, →4.44 < 5%; also 4.44→g.s. 100%, 4.44→2.12 < 5%.

| Gate item | Status |
|---|---|
| Branch placements (g.s., 2.12) | Established, as percent of total decays (85 ± 5, 15 ± 5) |
| Limit on 4.44 branch | "< 5%" of total decays; denominator = sum of branches; **CL not stated**; operator "<" as printed in 1968AJ02 |
| Gate purity (5.02 vs 4.44 triton groups, competing (⁷Li,d)/(⁷Li,p)/(⁷Li,α) particles) | Not accessed |
| Feeding | Abstract claims no cascade feeding (direct particle tag); not otherwise verified |
| γ efficiency, resolution, response unfolding | Not accessed |
| Doppler / angular-correlation corrections | Not accessed |
| Background, random-coincidence subtraction | Not accessed |
| Coincidence summing | Not accessed |
| 95% exclusion at ≤ 1% of strongest line over 0.30–6.00 MeV | **Not established.** The only published limit is 5/85 = 5.9% of ground |

Later evaluations (1975AJ02, 1980AJ01, 1985AJ01, 1990AJ01, 2012KE01) record only angular distributions for ⁷Li(⁷Li,t), plus 2010RO09 on reaction mechanism (20–60% direct population of 0, 2.12, 4.44, 5.02). None reports a later triton–γ coincidence branch measurement. No stronger same-preparation search exists in the evaluated record.

## Limits on the 575 keV (5.02 → 4.44) branch from any preparation

| Source | Preparation | Limit | Of ground | CL / construction | Accessed |
|---|---|---|---|---|---|
| 1963CA09 via 1968AJ02 reaction 8 | ⁷Li(⁷Li,t), triton–γ | < 5% | 5.9% | not stated | abstract only |
| 1965OL03 via 1968AJ02 Table 11.9 (fn a) | ⁹Be(³He,p), ¹⁰B(d,p), p–γ | < 0.3% | 0.35% | not stated | no |
| 1975AJ02, 1980AJ01 Table 11.4 | (default ref 1965OL03) | printed "0.3" without operator or uncertainty | — | — | evaluation only |
| 1982MI08 (2012KE01 Table 11.29) | ¹¹Be β-decay | **none listed** (limits are given for 6.79 → 4.44, < 0.04%, and 7.98 → 4.44/5.02/6.79) | — | — | abstract only |
| 2009RU04 (2012KE01 Table 11.31) | NRF | none listed; two branches only | — | — | abstract only |
| 2012KE01 Table 11.19 | adopted | 4.44 cell blank | — | — | yes |

A blank cell is not a limit. The 1975/1980 printing of "0.3" without its operator is taken to be the 1968 "< 0.3" carried forward. That reading is an inference: the 1975/1980 tables give 1965OL03 as their default reference.

## Mixing ratios and sign convention

2012KE01 Table 11.19 (Krane–Steffen convention; values from 1968BE03 converted from Rose–Brink):

| Branch | δ (2009RU04, KS) | δ (1968BE03, converted) |
|---|---|---|
| 5.02→g.s. | −0.036 ± 0.013 | −0.03 ± 0.05 |
| 5.02→2.12 | −0.19 (+0.10 / −0.17) | −0.05 ± 0.20 |

1975AJ02/1980AJ01 Table 11.4 instead list δ = 0.03 ± 0.05 and −0.05 ± 0.2 (1968BE30, unconverted). Our [ENSDF cache](../../cards/data/ensdf/raw/gammas/005-006_11b.csv) lists **+0.19** for the 2895 keV line with no uncertainty, and −0.036(13) for 5018.98 keV. The 2895 keV sign disagrees with the evaluation's Krane–Steffen value of −0.19. Before any response correction that uses δ, take −0.19 (+0.10/−0.17) KS from 2012KE01 Table 11.31 / 2009RU04 and treat the cache sign as unverified. The cause of the difference has not been traced (possibly a dropped sign or a convention change in ENSDF).

## Other level data (context, from evaluations)

- Γ_γ(total) = 1.97 ± 0.07 eV (2012KE01 Table 11.19, from 11B(γ,γ′) 1980MO23); Γ_γ0 mean 1.68 ± 0.06 eV (Table 11.30).
- τ_m = 0.33 ± 0.03 fs (1975AJ02 Table 11.5); 0.34 ± 0.01 fs (1985AJ01 Table 11.4).
- β-feeding from ¹¹Be: 0.282 ± 0.020%, log ft 7.93 ± 0.03 (2012KE01 Table 11.29).

## Gaps

1. **No documented 95% limit at ≤ 1%** for the 575 keV branch from any accessed source. The 1965OL03 "< 0.3%" is numerically sufficient, but its CL, efficiency at 575 keV, background and the p–γ gate purity (with the 4.44 level 575 keV away in proton energy) are unknown. Original not accessed.
2. **Unknown levels below 5.02 MeV** are excluded only by the evaluations' silence. No accessed source states a search sensitivity for them.
3. **Uncertainty coverage** of 14.4 ± 0.6 / 85.6 ± 0.6 (1982MI08) and 14.2 ± 0.6 / 85.8 ± 2.6 (2009RU04) is assumed to be 1σ. The originals were not accessed. The 2009RU04 branches are a private communication quoted in 2012KE01; they are not in the published abstract.
4. **Summing correction** in 1982MI08 and 2009RU04 is unverified. The bias is one-sided (R underestimated if uncorrected), so the upper end of the frozen interval is conditional.
5. **1963CA09 acquisition details**: gate purity, efficiency, resolution, Doppler/angular corrections, background and summing. All not accessed (paywalled; APS blocks automated access).
6. **1968EA03, 1968BE30/1968BE03, 1971AL07, 1965OL03**: full bibliographic identity not resolved through Crossref in the time cap. Recorded by NSR key as cited by TUNL.
7. **ENSDF cache δ sign** for 2895 keV (+0.19, no uncertainty) disagrees with 2012KE01 (−0.19 KS). Untraced.
8. **EXFOR** was not searched in depth: γ branching ratios of bound levels are normally not compiled there. arXiv returned nothing for 2009RU04. The NNDC NSR link pages redirect to APS, which blocked access.

## Sources accessed

- TUNL 1968AJ02 ¹¹B HTML, [reaction 8](https://nucldata.tunl.duke.edu/nucldata/HTML/A=11/11B_1968.shtml#8), and Table 11.9 (PDF `11_09_1968.pdf`, incl. footnotes a, j).
- TUNL 1975AJ02 Tables 11.4, 11.5; 1980AJ01 Tables 11.4, 11.15; 1985AJ01 Tables 11.4, 11.13; 1990AJ01 Tables 11.4, 11.12; reaction text for ⁷Li(⁷Li,t) in each.
- TUNL 2012KE01 (Kelley et al., Nucl. Phys. A 880, 88 (2012)) ¹¹B HTML (reactions 7Li(7Li,t), 11Be(β⁻), 11B(γ,γ)), Tables 11.19, 11.29, 11.30, 11.31.
- OSTI abstracts: 4677741 (1963CA09), 7060929 (1982MI08), 21286911 (2009RU04). Crossref metadata for the same three DOIs.
- Local: [ENSDF cache 005-006_11b.csv](../../cards/data/ensdf/raw/gammas/005-006_11b.csv) (Kelley & Sheu, cutoff 1-Jan-2011).
