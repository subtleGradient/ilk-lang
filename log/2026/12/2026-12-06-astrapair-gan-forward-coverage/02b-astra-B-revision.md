<!-- openai/gpt-6.2-astra#high · revise · ses_db2a45505ffe6C3mU413s71f73 · 61 s -->

### Objection ledger

1. **Nuclear unlock — conceded and fixed.** Only a verified **M03** deuteron accuracy pass with binding and parity can unlock M03 radius diagnostics. An AV18 pass cannot substitute. Fallback eligibility is a separate decision.
2. **Schema test — conceded and fixed.** Test the normalized observable and the grader’s output, not just lossless parsing. Substituting the width for the excitation must fail; stable, censored and unknown must remain distinguishable after grading.
3. **Worker limits — conceded and fixed.** The inventory allows 90 seconds per command; `starter` runs hydrogen only. Use a new helium payload and fresh receipts. The worker task is done, but the nuclear pilot remains in progress. I did not verify live reachability.

### Revised plan

**Freeze six cells; run neutral ⁴He first ionization as the sole new empirical comparison.** The two He⁺ intervals test the atomic contract against theory. The two nuclear radii have experimental references but cost-blocked implementations. The ³H lifetime has an evaluated reference but no forward method. No new residual was computed to select these cells.

Freeze `63bcc0c:nuclear/data/refs.toml`, upstream source blobs, expressions, input allowlists, tolerances and implementation hashes before scoring. Reject missing or non-`verified` reference entries. Only the grader reads targets. Verification establishes the quotation, not independence. H-A6’s exposed 4/12-gas misses remain development evidence; clean D transfer still needs an adjustment excluding A5 and its descendants. H plus the measured isotope shift is not a second D observation.

| Cell | Observable, reference and acceptance |
|---|---|
| ³He⁺ and ⁴He⁺, separately | Positive field-free \(1S_{1/2}\to2S_{1/2}\) interval divided by \(h\), in Hz, not the drive frequency; source centroid for ³He. Carry H’s **1 GHz** tolerance. `he3plus.1s2s` and `he4plus.1s2s` are Yerokhin et al. (2019), Table VIII, **theory only**; their printed uncertainties omit the H-derived Rydberg scale. Reopen each empirical cell for a pinned independent absolute interval with matched centroid, uncertainty and ancestry. A measured isotope difference opens one difference cell, not two absolutes. |
| Neutral ⁴He | Positive threshold from \(1\,{}^1S_0\) to ground-state ⁴He⁺ plus a free electron at rest, divided by \(h\); **1 GHz**. `he4.ie`: [Kandula et al., 2011 v1](https://arxiv.org/abs/1109.3228v1), **5,945,204,212(6) MHz**. Two measured transitions and calculated upper-state binding energies yield **one** experimental threshold. Audit that reduction, comb-order assignment and shared constants; ASD unit variants add no observation. `he4.ie_theory` is a literature comparator, not an executable method. The upstream comparison is already public. |
| ³He and ⁴He nuclei, separately | Positive ground-state rms **charge** radius, not matter radius. Grade against `muhe3.rh` and `muhe4.ralpha`, original muonic measurements with structure-theory extraction. Audit extraction ancestry; do not recount their difference or updated extractions. **0.05 fm** is an exposed development tolerance. No qualified conventional solver registered. |
| ³H ground state | Natural **half-life**, not mean life. `nubase20.h3.halflife` is the NUBASE2020 evaluation, **12.32(2) y**. Reserve **0.1 y**; no forward inputs or accuracy score. Reopen for a runnable decay model with normalization and matrix-element ancestry excluding this lifetime. A target-normalized rate is fit-only. |

**Atomic calculations.** For either ion, the literal upstream infinite-mass null is \(3cR_\infty\); it contains no isotope dependence. The conventional reduced-mass baseline divides by \(1+1/q\). Allow only `codata22.cRinf`, plus `codata22.mh_me` or `codata22.malpha_me` respectively for the reduced-mass calculation.

For neutral He allow only `codata22.Eh_Hz` and `codata22.malpha_me`. Execute each method separately:

```sh
for coefficient in 217/256 1157/1280; do
  python3 -c 'import sys
a,b=map(float,sys.argv[1].split("/"))
H=6.5796839204999e15; q=7294.29954171
print((a/b)*(H/(1.+1./q)))' "$coefficient"
done
```

The conventional screened-product threshold uses \((2-5/16)^2-2=217/256\); the upstream coefficient adds the correlation ansatz from `d2bda8d:Continuum Mechanics/Cheat Sheet - Condensed.tex:4044–4064`. Each forward call executes three divisions, one addition and one multiplication. Neither call fits the target at runtime; that does **not** establish target-free historical selection. Register a separate additive offset fitted to `he4.ie` as a saturated control with zero remaining test groups. If both fixed formulas pass, two methods met one tolerance on one observation; the correlation term was not necessary to pass.

**Nuclear decision.** Apply the [deuteron contract](../../../../nuclear/cases/D-Bd-cal-v1/contract.md). Unlock a radius *diagnostic*, not a delivery claim, only if `method == M03 && binding_verified && parity_verified && accuracy == pass` at 1 keV. Unknown eigensolver gas stays unknown. A margin straddling the accuracy boundary is unresolved even when binding is certain. Missing verification, nonbinding, sign ambiguity, a miss or missing parity gives no unlock. Use evaluated mass closure only if **neither** scheduled host obtains a locally verified M03 enclosure; even one such enclosure prevents substitution. Mass closure never unlocks radii.

Do not dispatch literal M03 for cap qualification. In blob `8b1e2447` the S–S block alone costs at least \(S^2\,28PB\,2(4+4)\) gas for divisions and square roots. For `(S, permutations, pair blocks)` of `(175,2,5)` and `(114,4,10)` the respective bounds are **137,200,000** and **232,888,320**, already above \(10^8\). Cake’s rounded triton, helion and alpha stdout establishes execution, not radius accuracy, enclosures or isolated costs.

After unlock, reopen delivery for a cheaper frozen implementation preserving the operator, embedded bank, charge terms and basis procedure—not the LOCV alternative. Charge setup and disclose bank fits and empirical moments. For ⁴He verify all 22 selections from 44 candidates per round; a seed fixes candidates, not selection. For both verify retained ranks, spectral cutoffs, kinetic floors, independent assembly, lowest-state isolation and both radius expectations. Require an enclosing radius interval ≤0.002 fm wide; an unchecked selected basis gives only a conditional result. Leave binding open for a separate total-\(B=-E_0\) contract with verified threshold, AME per-nucleon conversion and atomic-electron correction or bound.

**Schema holdout.** Withhold three public rows from adapter development, not from historical knowledge: `ame20.li6.atomic_mass` must normalize to **6015122.88742 ± 0.00155 micro-u**; `nubase20.li6.halflife` to `stable`, not measured infinity; `levels.6li.e2` to adopted \(0^+,T=1\) excitation **3562.88 ± 0.1 keV** above ground (ENSDF cutoff 23-Aug-2001). Reject substitution of the row’s **8.2 eV width**, even after unit conversion. After grading, require distinct `stable`, `lower-limit` (synthetic; retain direction and supplied confidence), and `unknown` (null) records, none with a symmetric residual. Upstream already discusses ⁶Li; this tests schema transfer only.

**Delivery and decision.** Freeze now; release replay evidence only after both task blockers close. Use a fresh bounded helium payload on tosh and cake, not `starter`; require atomic outputs within 10 Hz of independent rational evaluation and each other. One thread, effective 90 s/command, 300 s and 512 MiB per coverage batch per host. Preserve missing, partial and timed-out attempts; never substitute gold. Record source hashes, primitive counts, setup, cold and three warm unmetered timings and peak RSS. Cap setup plus one forward evaluation at \(10^8\) gas per method; opaque work precludes cap certification. Estimate scalar time from startup plus measured cost per row, with constant streaming workspace. For nuclear work budget pair-block assembly separately from \(O(K^3)\) dense solves and \(8K^2\) bytes per dense matrix plus temporaries; benchmark matching synthetic dimensions before dispatch.

For either route use \(d=x-y,\ U=2u(d)+\sum b\), propagating covariance or bounding it conservatively, counting numerical and reduction errors once. Pass if \(|d|+U\le\epsilon\), miss if \(|d|-U>\epsilon\), otherwise unresolved; unknown margin cannot certify either. Separate accuracy from unsupported methods, invalid replay, exposure, fitting and delivery. Expand empirical claims only to enumerated, reproduced, cap-qualified, non-target-fitted passes with audited ancestry, as **known-data results**. If only schema and theory checks transfer, expand the contract and narrow the physics claim.

VERDICT: REVISED
