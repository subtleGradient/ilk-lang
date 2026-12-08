You are side B (astra-B); the other side is astra-A.

ROLE: auditor. Below is the QUESTION and the SYNTHESIS written by the other side from both plans. Audit it
as an attacker would (falsification, stress test, practical/stakeholder audit), and also check that it did not drop
a correct objection or misrepresent your side's plan. End with exactly one line:
VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): log/2026/12/2026-12-06-astrapair-gan-he-sequence.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
# Fast transfer scan and advancement decision

Decide the Li II / Be III ground-state ionization energy exploratory comparison
before scoring either. Prior: `d2bda8d` condensed sheet lines 4045–4064 gives a
symbolic Z expression but demonstrates helium only. A fixed 9/160 Hartree
correction may improve the screened error without beating a cheap conventional
correlation approximation or precision theory. Compare both ions, both signs
and magnitudes; forbid adjustments. Decide whether to call this an extension
of the formula rather than an author prediction. Fix units, mass convention,
permitted constants, exact equations, edition/row and tolerance, time/cost
treatment, exposure, and what warrants a next test. Consider the large-Z
second-order conventional correlation term as an equally cheap comparator;
never infer empirical independence or matched precision merely from agreement.
If a rigorous cost/accuracy SOTA point isn't available, say so. No long builds
or new infrastructure. One CPU, stdlib, capture a first result before optimizing.
Also suggest one separate runnable low-cost test in atomic spectroscopy or
stable light-nucleus structure grounded in an exact script/equation. No
weapon, reaction, or device design; no unsupported extrapolation to materials.



===== CONTEXT FILE nuclear/cases/He-coverage-v1/results.md =====
# Helium exploratory coverage — UNRATIFIED

Decision: reuse the scalar packet and receipt format, not a blanket accuracy claim. Narrow physical claims to the rows below. The [joint grade](grade-691a20d2b54e4e7b9eaff79679e99552.json) replayed byte-for-byte; both hosts returned the same floating-point words on all six calculations. Formula/input freeze `1b22d00`; runtime-only retry `c17c5f9` after Linux exposure. Failed attempts retained. No new blind prediction.

| Observable | What the comparison actually showed |
|---|---|
| ³He⁺ / ⁴He⁺ 1S–2S | Versus published **theory**, the infinite-mass formula was high by 1407.50 / 964.87 GHz; finite mass low by 387.98 / 387.99 GHz. Neither met 1 GHz. No measured interval scored. |
| Neutral ⁴He first ionization | The screened formula was low by 368.659 THz; adding the sheet correction put it high by 1.398 THz. Known experimental threshold, known agreement scale: useful retrospective comparison only. |
| ³He / ⁴He charge radii | Deuteron fit passed on both hosts, so the first qualification gate is clear. Literal M03 exceeds the registered budget; no qualified cheaper radius implementation or scored radius. Printed numbers are development evidence. |
| ⁶He half-life | Finite evaluated value available; no model output. Unsupported, not a miss. |
| ⁶Li ground mass, excitation, stability | Evaluated-data schema checks only. Stable and unknown are not numeric lifetimes; the adopted excitation is not its width. |

Six packets and four launches each took 2.19 s on cake and 2.46 s on tosh including probes and local verification, excluding transport. For the fixed scalar formulas, work and receipt storage grow linearly with packet count; the streamed worker needs constant space. Do not extrapolate this to many-body nuclear operators. See the [cost model and reopening conditions](README.md#interpretation-and-scaling).



===== SYNTHESIS =====
**Advance to one B IV threshold lookup. Do not adopt the sheet correction as the preferred cheap approximation.** It lowers the absolute error on both Li II and Be III, beating both the screened formula and conventional second-order perturbation theory (PT2). But adding one published term to PT2 gives smaller errors on both ions. The B IV test is worth doing to see where the sheet’s advantage over PT2 ends, not to establish precision or empirical independence.

### Fixed comparison

This is **our extension of the formula, not an author prediction**. The [condensed sheet at `d2bda8d`, lines 4044–4064](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d83b861568d0b79c8ab5d3c7d25769c766/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4044-L4064) retains \(Z\) symbolically but evaluates helium only, with an alpha-particle mass correction. Its separate variational minimization is not the formula tested here. The [known helium result](../../../../nuclear/cases/He-coverage-v1/results.md) motivated the comparison; it is not a third success or a calibration input.

The observable is the positive energy \(I=E_{\rm one}-E_{\rm two}\) to remove one electron from \(1s^2\,{}^1S_0\), leaving \(1s\,{}^2S_{1/2}\) and a free electron at rest. All methods use a point nucleus of infinite mass, \(E_{\rm one}/E_h=-Z^2/2\), and \(Z=3,4\), not ionic charge. Set \(H=27.211386245981\) eV per Hartree ([CODATA 2022](../../../../nuclear/data/refs.toml)) and \(A=Z^2/2-5Z/8\). The three original predictions in eV are:

- **Screened:** \(H(A+25/256)\).
- **Sheet:** \(H(A+25/256+9/160)\). Lowering the two-electron energy raises the threshold by 1.530640 eV.
- **PT2:** \(H(A+0.15766642946915)\). The conventional second-order total-energy coefficient is negative. Its magnitude **replaces**, rather than augments, \(25/256\) ([López Vieyra & Turbiner, v3, 15 Dec 2013, Table 1](https://arxiv.org/html/1309.2707v3#S0.T1)).

Use only these inputs. No isotope rescaling, recoil, relativity, QED, sign choice, fitted offset or ion-specific adjustment. Each side reported choosing a per-ion tolerance and requiring wins over both comparators before lookup. Their tolerances differed; both decisions are reported below. The saved proposals contain rules and results together, so their ordering is self-reported, not independently witnessed. This was an exposed public-data comparison.

### Results and what they establish

References are the [NIST ASD v5.12 ground-state rows](../../../../nuclear/cases/he-sequence/refs/README.md), 2024 edition, retrieved 2026-12-06. The associated levels identify ⁷Li and ⁹Be. Both thresholds are parenthesized **theoretical** values from the same [Drake calculation (1988)](https://doi.org/10.1139/p88-100), not independent measurements or exact infinite-mass targets.

| Method | Li II prediction (eV) | Error (meV) | Be III prediction (eV) | Error (meV) |
|---|---:|---:|---:|---:|
| ASD reference ± uncertainty | 75.6400970 ± 0.0000012 | — | 153.896205 ± 0.000004 | — |
| Screened | 74.087251 | −1552.846 | 152.319986 | −1576.219 |
| Sheet | 75.617891 | −22.206 | 153.850627 | −45.578 |
| PT2 | 75.720211 | +80.114 | 153.952946 | +56.741 |
| PT3 (*post-score*) | 75.641307 | +1.210 | 153.893768 | −2.437 |

Errors are prediction minus reference. The sheet stays low on both ions; its absolute-error advantage over PT2 shrinks from **57.908 to 11.163 meV**. Both rows pass A’s 100 meV ceiling and \(>2u\) improvement rule, and B’s 50 meV ceiling and strict ordering throughout the quoted uncertainty plus rounding interval. Neither result approaches ASD’s quoted precision.

The win tests an **offset**, not improved charge dependence: the three original formulas all predict a Li-to-Be spacing of 78.232735 eV, low by 23.373 meV. Moreover, \(I_{\rm PT3}=I_{\rm PT2}-H(0.00869903152790)/Z\), from the same published table, beats the sheet on both rows. PT3 was not part of the original gate; it limits the conclusion without changing that gate’s outcome.

### Execution and next decision

Replay serially on one CPU with stdlib Python. This prints forward predictions before residuals, including the unscored B IV predictions; no build or optimization is needed.

```sh
python3 -ISB -c 'H=27.211386245981
for z,r in ((3,75.6400970),(4,153.896205),(5,None)):
 a=z*z/2-5*z/8
 p=[H*(a+c) for c in (25/256,25/256+9/160,.15766642946915,
                       .15766642946915-.00869903152790/z)]
 print(z,p)
 if r is not None: print("errors (meV)",[1000*(x-r) for x in p])'
```

The sides reported capturing first scalar outputs before timing; their fresh-interpreter replays of the six original predictions took 7.42 and 7.77 ms, including launch, output capture and reap. Those are batch times, not per-method speed rankings. They exclude retrieval, grading, and historical coefficient and reference calculations. **No rigorous matched-cost, matched-accuracy state-of-the-art point was established.**

**B IV freeze, before ASD lookup:** for \(Z=5\), screened, sheet, PT2 and PT3 predict **257.764108, 259.294748, 259.397068 and 259.349726 eV**, respectively. Preserve this record; then fetch only the ASD v5.12 B IV ground-state ionization row in eV. Retain its source flag, uncertainty \(u\), last-digit increment \(q\), and all signed residuals. Pass only if, for every reference value in \(R\pm(u+q/2)\), the sheet is within **0.050 eV** and strictly closer than **each** comparator. A tie, miss, missing uncertainty or unavailable edition stops advancement. No replacement row or retuning.

The B IV **fixed-nucleus** comparison is already exposed: [Table 2, right column](https://arxiv.org/html/1309.2707v3#S0.T2) gives \(E_{\rm two}=-22.030971580242781\,E_h\), hence \(I=259.350949\) eV. The sheet misses by −56.200 meV; PT2 and PT3 miss by +46.119 and −1.223 meV. Only the distinct *physical ASD threshold* remains to be checked. Even a pass cannot reverse the matched-Hamiltonian loss.

**Separate spectroscopy test:** compare the two resolved H I \(2p\,{}^2P_{3/2,1/2}\) levels. The sheet’s \(n\)-only equation (line 4074) predicts zero splitting; the leading fixed-nucleus Dirac prediction is \((E_h/h)\alpha^2/32\). Run `python3 -c 'print(0.,6579683920499900*(7.2973525643e-3)**2/32)'` (Hz; CODATA 2022). Compare zero and 10.949284 GHz to the ASD v5.12 upper-minus-lower level difference in cm⁻¹ multiplied by exactly 29979245800 Hz per cm⁻¹. Report signed errors and pass each separately at ≤50 MHz absolute error. Do not substitute a blended line. This tests resolution of fine structure by that equation, not two-electron correlation.

### Open disagreements

- **Tolerance and comparator set:** retain both original Li/Be judgments. For B IV choose the stricter 50 meV ceiling and include PT3 because it costs one more published term and already changes the practical ranking. This is a prospective rule, not a retroactive Li/Be failure.
- **Separate test:** choose the H I doublet rather than H/D isotope shift because the latter largely replays an [existing reduced-mass diagnostic](../../../../nuclear/cases/D-A5-transfer-v1/exposed_reduced_mass-v1a.md).

VERDICT: SYNTHESIS