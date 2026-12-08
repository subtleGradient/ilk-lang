<!-- openai/gpt-6.2-astra#high · revise · ses_db2a7b3f0ffeCuwovDRvaMqOW7 · 92 s -->

### Objection ledger

1. **Gas cap — conceded.** I checked the M03 `moments` calls and reproduced the lower bounds with `python3 -c`. The literal radius implementations fail delivery before diagonalization. Neither gets a physical accuracy verdict from that fact.
2. **Basis attribution — conceded.** The ⁴He seed fixes candidate generation, not numerical selection. Both radii depend on spectral cutoffs. A final-matrix enclosure alone cannot certify the upstream procedure.
3. **Release blockers — gate accepted; status partly rebutted.** The current `.tasks/task-nuclear-worker-pool.md` says `done` and cites outage, resume and qualification receipts, including `nuclear/workers/evidence/04-with-omnik.json`. Those are H receipts, not helium receipts. `.tasks/task-nuclear-pilot-nucleus.md` still says `in-progress`; I found no certified enclosure in `nuclear/cases/D-Bd-cal-v1/`. Freeze now; do not declare coverage replay complete.
4. **Exposure and accounting — conceded.** Label the radius tolerance exposed, count the neutral-He threshold once, audit its reduction, and meter each scalar method separately.

### Revised plan

**Register six cells: one experimental atomic comparison, two theory-only atomic diagnostics, two cost-blocked nuclear radii, and one unsupported natural lifetime.** No new residual was computed to choose them.

Freeze `63bcc0c:nuclear/data/refs.toml`, source blobs, method expressions, input IDs, tolerances and implementation hashes before grading. Reject missing or non-`verified` reference entries; verification of a quotation does not establish independence. Give the forward process only its allowlisted inputs. Keep H-A6’s exposed 4/12-gas misses as development evidence. D’s clean transfer still requires an adjustment shown to exclude A5 and its descendants; H plus the measured shift is not an independent D measurement.

| Cell | Frozen comparison and disposition |
|---|---|
| ³He⁺ and ⁴He⁺, separately | Positive field-free electronic \(1S_{1/2}\to2S_{1/2}\) interval divided by \(h\), in Hz, not the drive frequency; use the source centroid for ³He. Carry H’s **1 GHz** tolerance. `he3plus.1s2s` and `he4plus.1s2s` are Yerokhin et al. (2019), Table VIII, **theory**, with H-derived Rydberg scale excluded from the printed uncertainties. No empirical score. Reopen each for an independently measured absolute interval with matched centroid, uncertainty and ancestry. A measured isotope difference opens one difference cell instead. |
| Neutral ⁴He | Positive first ionization threshold from \(1\,{}^1S_0\) to ground-state ⁴He⁺ plus a free electron at rest, in Hz; **1 GHz**. `he4.ie`: [Kandula et al., 2011, v1](https://arxiv.org/abs/1109.3228v1) measured two transitions and derived **one** threshold, 5,945,204,212(6) MHz. ASD’s unit variants are not extra observations. `he4.ie_theory` is a literature comparison, not a runnable method. Audit both excited-state term-energy reductions and shared constants before target-excluded credit. The upstream comparison is already public (`changes-cb149d3-to-d2bda8d.md:280–286`). |
| ³He and ⁴He nuclei, separately | Positive ground-state rms **charge** radius in fm, not matter radius. Use `muhe3.rh` and `muhe4.ralpha`, original muonic measurements **with structure-theory extraction**; do not count their difference or revised extractions again. **0.05 fm** is an exposed development tolerance, not independently motivated precision. Literal pocket-CG route over cap; no qualified conventional solver registered. |
| ³H ground state | Natural **half-life**, not mean life. `nubase20.h3.halflife` is the NUBASE2020 evaluation, 12.32(2) y. Reserve **0.1 y**; no forward inputs or score. Reopen for a runnable decay model with normalization and matrix-element ancestry excluding this lifetime. Target-normalized rate is fit-only. |

**Atomic methods.** For each ion the literal upstream Bohr formula \(3cR_\infty\) is the infinite-mass null; do not add isotope dependence to it. The conventional reduced-mass baseline divides this by \(1+1/q\). Allow only `codata22.cRinf` and, for the latter, `codata22.mh_me` or `codata22.malpha_me`, respectively.

For neutral He allow only `codata22.Eh_Hz` and `codata22.malpha_me`. Run separate CPU processes:

```sh
for coefficient in 217/256 1157/1280; do
  python3 -c 'import sys
a,b=map(float,sys.argv[1].split("/"))
H=6.5796839204999e15; q=7294.29954171
print((a/b)*(H/(1.+1./q)))' "$coefficient"
done
```

The first coefficient is the screened-product variational threshold \((2-5/16)^2-2\); the second includes the correlation ansatz in `d2bda8d:Continuum Mechanics/Cheat Sheet - Condensed.tex:4044–4064`. These are fixed analytic reductions, not fits to `he4.ie`. The calculation executes the coefficient division; record three divisions, one addition and one multiply per forward call, with parsing/conversion excluded. Register one additive offset fitted to `he4.ie` separately as a saturated control: zero remaining test groups.

**Nuclear decision tree.** Preserve `D-Bd-cal-v1/contract.md`. A verified binding calibration pass with required parity permits diagnostic follow-up even if opaque `eig_banded` leaves gas unknown; it certifies neither nuclear transfer nor delivery. A certified calibration miss or nonbinding result stops expansion. Missing enclosure, ambiguous sign or missing parity keeps radii queued. Mass closure is fallback only if neither scheduled host yields a locally verified upstream enclosure; it never unlocks radii.

Do not dispatch literal M03 for cap qualification. In blob `8b1e2447`, lines 454–460 and 587–588, the S–S block alone costs at least \(S^2\times28\times P\times B\times2\times(4+4)\) gas for divides and square roots. For `(S, permutations, pair blocks)` of `(175,2,5)` and `(114,4,10)`, that is **137,200,000** and **232,888,320**, respectively, against \(10^8\). Cake’s rounded triton/helion/alpha stdout demonstrates execution, not enclosures or isolated costs.

Reopen only for a separately frozen cheaper implementation of the same operator, embedded bank, charge terms and basis procedure—not the LOCV alternative. Charge setup; disclose bank calibration and empirical moments. For ⁴He verify all 22 screened selections among 44 candidates per round; archive indices and basis digest. For both verify retained ranks, overlap cutoff and kinetic floors, independent assembly, isolated lowest state and both expectations entering the charge radius. Require an enclosing radius interval ≤0.002 fm wide. If selection is unverified, label any enclosure conditional on the supplied basis. Leave binding for a separate total-\(B=-E_0\) contract with verified threshold, AME per-nucleon conversion and atomic-electron correction or bound.

**Schema-only holdout.** Withhold `ame20.li6.atomic_mass`, `nubase20.li6.halflife`, `levels.6li.e2` from adapter development. Require exact round-trip of evaluated mass and uncertainty in micro-u, `stbl` without numeric infinity, and adopted \(0^+,T=1\) excitation above ground in keV (ENSDF cutoff 2001). These public rows share a nuclide already discussed upstream. Synthetic censored bounds retain direction and confidence if supplied; unknown stays null. Neither receives a symmetric residual.

**Release and decision.** Smoke-test locally; release only after both task gates close. Require new cake/tosh receipts for the atomic baseline, within 10 Hz of independent rational evaluation and each other; an offline host stays missing, never replaced by gold. One thread, 120 s/stage, 300 s and 512 MiB per coverage batch per host. Log setup and primitive counts, cold and three warm timings, peak RSS. Scalar time grows linearly with rows at constant streaming workspace. Estimate nuclear assembly by pair-block workload, dense solve by \(K^3\), storage by matrix count times \(8K^2\) plus temporaries; benchmark matching synthetic dimensions before dispatch.

For either route use \(d=x-y,\ U=2u(d)+\sum b\), propagating shared-input covariance or bounding it conservatively; count reduction and numerical bounds once. Pass if \(|d|+U\le\epsilon\), miss if \(|d|-U>\epsilon\), otherwise unresolved; unknown margin cannot certify either. Separate unsupported rows, invalid replays and delivery failures from misses. Expand empirical claims only to named, reproduced, cap-qualified, non-target-fitted passes with audited ancestry, explicitly as known-data results. If only types and theory checks transfer, expand the contract and narrow the physics claim.

VERDICT: REVISED
