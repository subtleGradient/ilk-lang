<!-- openai/gpt-6.2-astra#high · revise · ses_db2a19ceeffe1kWk8sw1u6HaEK · 66 s -->

### Objection ledger

- **Two neutral-He passes — conceded.** Exact arithmetic gives \(1157/1280-217/256=9/160\). With the permitted constants, the outputs differ by more than twice the 1 GHz tolerance, independently of the target. Two passes invalidate the grading run. The 10 Hz replay check compares each method only with itself.
- **Missing enclosure versus missing receipt — conceded.** Use the sealed-batch `fallback(batch)` predicate, not a count of enclosure files. A disconnected host with no authenticated forward receipt cannot authorize substitution.
- **Stable versus null — conceded.** Keep the typed observable alongside the scalar score. Test their joined receipt: `not-applicable` is a scoring status, not a synonym for stable, censored or unknown.

### Revised plan

**Freeze six cells. Run neutral ⁴He first ionization as the sole new empirical comparison.** Two He⁺ intervals test transfer against theory; two nuclear charge radii have experimental references but no cap-qualified solver; one unstable-nuclide half-life has an evaluated reference but no registered forward method. None of those five gaps is an empirical miss.

Freeze the implementation hashes, expressions, input allowlists, conventions, tolerances and `63bcc0c:nuclear/data/refs.toml` before comparison. Reject absent or non-`verified` IDs. Give each forward process only its allowed inputs; keep target lookup in the grader, except for an explicitly separate fitted control. Verification establishes what a source says, not independence. No new physical residual was calculated to select this roster.

| Cells | Contract, reference and opening condition |
|---|---|
| ³He⁺ and ⁴He⁺, separately | Positive field-free \(1S_{1/2}\to2S_{1/2}\) energy interval divided by \(h\), in Hz, not the drive frequency; source centroid for ³He. Carry the **1 GHz** tolerance. `he3plus.1s2s` and `he4plus.1s2s` are **theory only** (Yerokhin et al., 2019, Table VIII); their printed errors exclude the H-derived Rydberg scale. Reopen either empirical cell for a pinned independent absolute measurement with matched centroid, uncertainty and ancestry. An isotope difference opens one difference cell, not two absolutes. |
| Neutral ⁴He | Positive threshold from \(1\,{}^1S_0\) to ground-state ⁴He⁺ plus a free electron at rest, divided by \(h\); **1 GHz**. `he4.ie`: [Kandula et al., v1, 15 Sep 2011](https://arxiv.org/abs/1109.3228v1), **5,945,204,212(6) MHz**. Two measured transitions plus calculated upper-state binding energies yield **one experimental threshold**. Audit reduction, comb-order assignment and shared constants. ASD unit variants add no observation; `he4.ie_theory` is a literature comparator, not an executable method. |
| ³He and ⁴He nuclei, separately | Positive ground-state rms **charge** radius in fm, not matter radius. `muhe3.rh` and `muhe4.ralpha` are the original radii extracted from measured muonic transitions using structure theory. Audit extraction ancestry; do not recount their difference or later extractions. **0.05 fm** is an exposed development tolerance. Reopening gates below. |
| ³H ground state | Natural **half-life**, not mean life. `nubase20.h3.halflife` is the NUBASE2020 evaluation, **12.32(2) y**. Reserve **0.1 y**; no forward inputs or accuracy score now. Reopen for a runnable model whose rate normalization and matrix element exclude this lifetime. A target-normalized rate is fitted. |

**Atomic methods.** For either ion the literal upstream infinite-mass null is \(3cR_\infty\), using only `codata22.cRinf`; it cannot distinguish isotopes. The conventional reduced-mass baseline divides by \(1+1/q\), adding only `codata22.mh_me` or `codata22.malpha_me`, respectively. H-A6’s 4/12-gas misses are development evidence. Clean D transfer still requires an adjustment excluding A5 and its descendants; adding the measured shift to H does not supply another observation.

For neutral He allow only `codata22.Eh_Hz` and `codata22.malpha_me`. Execute separately, in the order conventional screened product, then upstream correlation ansatz:

```sh
for coefficient in 217/256 1157/1280; do
  python3 -c 'import sys
a,b=map(float,sys.argv[1].split("/"))
H=6.5796839204999e15; q=7294.29954171
print((a/b)*(H/(1.+1./q)))' "$coefficient"
done
```

The first coefficient is \((2-5/16)^2-2\); the second adds the term in `d2bda8d:Continuum Mechanics/Cheat Sheet - Condensed.tex:4044–4064`. Each call costs three divisions, one addition and one multiplication (14 arithmetic gas before setup). Neither fits at runtime; historical selection is exposed. Fit a separate additive offset to `he4.ie` as a saturated control with zero remaining test groups. If both **fixed** methods pass, quarantine both receipts and check units, dispatch and method IDs.

**Nuclear branch.** Follow the [deuteron contract](../../../../nuclear/cases/D-Bd-cal-v1/contract.md). Unlock M03 radius diagnostics only for verified **M03** binding, parity and an enclosure-backed accuracy pass at 1 keV. AV18 success, nonbinding, ambiguous sign, miss, unresolved margin or missing verification does not unlock them. Evaluated-mass closure is calibration only: [the fallback predicate](../../../../nuclear/cases/D-Bd-cal-v1/evidence.py#L108) requires the sealed schedule, an authenticated forward attempt on **each** host and no locally verified M03 enclosure on **either**. Fallback never unlocks radii.

Do not dispatch literal M03 for delivery. In blob `8b1e2447` the S–S block alone requires at least \(S^2\,28PB\,2(4+4)\) gas for divisions and square roots: **137,200,000** for helion and **232,888,320** for alpha. Both exceed \(10^8\). Cake’s rounded triton, helion and alpha energies/radii establish execution, not enclosures or isolated costs.

After unlock, require a cheaper registered implementation preserving the operator, embedded bank, charge terms and basis procedure; no LOCV substitution. Disclose bank fits and empirical moments. Verify independent assembly, rank cutoffs, kinetic floors, lowest-state isolation and both radius expectations; for alpha verify all 22 selections from 44 candidates per round, not just the seed. Require an enclosing radius interval ≤0.002 fm wide. Leave binding open for a separate total-\(B=-E_0\) contract with verified threshold, AME per-nucleon conversion and atomic-electron correction or bound.

**Schema holdout.** Withhold three public ⁶Li rows from adapter development. Require `ame20.li6.atomic_mass` → **6015122.88742 ± 0.00155 micro-u**; `nubase20.li6.halflife` → **stable**, not measured infinity; `levels.6li.e2` → adopted \(0^+,T=1\) excitation **3562.88 ± 0.1 keV** above ground (ENSDF cutoff 23-Aug-2001). Substitution of its 8.2 eV width must fail even after unit conversion. For stable, synthetic lower-limit and unknown fixtures, pass null numeric fields and `applicable=False` to the [scalar scorer](../../../../nuclear/policy/score.py#L30). Assert distinct kinds in the joined receipts, retained limit value/direction/confidence where supplied, and no symmetric residual. Upstream already discusses ⁶Li; these are schema checks, not blind physics tests.

**Delivery and decision.** Freeze now; execute coverage after both task blockers close. The worker task is done, the nuclear pilot in progress; live reachability and an enclosure were not verified here. Use fresh helium payloads on tosh and cake, not the hydrogen `starter`. Require each atomic method within 10 Hz of its own independent rational evaluation and its counterpart across hosts. One CPU thread, 90 s/command, 300 s and 512 MiB per host batch; no gold substitution. Preserve partial attempts. Record setup and primitive counts, cold and three warm unmetered timings, peak RSS and host identity. Cap setup plus one evaluation at \(10^8\) gas per method; opaque work cannot certify delivery. Estimate streamed scalar time as startup plus measured per-row time, constant workspace. For nuclear estimates count pair-block assembly and basis trials separately from \(O(K^3)\) dense solves and \(8K^2\) bytes per binary64 matrix plus temporaries; benchmark matching synthetic sizes first.

For both routes use \(d=x-y,\ U=2u(d)+\sum b\), propagating covariance or bounding it conservatively without double counting. Pass if \(|d|+U\le\epsilon\); miss if \(|d|-U>\epsilon\); otherwise unresolved. Unknown margin cannot certify either. Keep accuracy separate from support, replay validity, fitting, exposure and delivery. Expand empirical claims only to **enumerated, reproduced, cap-qualified known-data passes** with audited ancestry and no target fit. If only schema and theory checks transfer, expand the contract, not the physics claim.

VERDICT: REVISED
