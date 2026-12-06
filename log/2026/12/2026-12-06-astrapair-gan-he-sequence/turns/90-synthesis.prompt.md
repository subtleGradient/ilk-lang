You are side A (astra-A); the other side is astra-B.

ROLE: synthesizer. Below is the QUESTION and both sides' final plans plus the last attacks. Write the
single plan both sides could act on: keep what survived attack, drop what did not, and where they still disagree,
choose with a reason and list the disagreement under a final heading "Open disagreements". The result must stand
alone as the deliverable. End with the line: VERDICT: SYNTHESIS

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



===== PLAN A (astra-A) =====
**Advance the fixed formula to one more ion, B IV, not to a precision or empirical claim.** The correction puts Li II **0.02221 eV low** and Be III **0.04558 eV low**. It beats both the screened formula and the second-order conventional comparator on each row. Its advantage over the latter shrinks from 0.05791 eV to 0.01116 eV, making the next consecutive ion a useful test of where the advantage ends.

**What was tested.** This is our extension of a formula, not an author prediction for either ion. In the [condensed sheet](repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex), lines 4045–4055 retain \(Z\) symbolically, but the heading specifies \(1s^2,Z=2\), and line 4064 evaluates helium with an alpha-particle reduced-mass factor. The [prior result](nuclear/cases/He-coverage-v1/results.md) already exposed the helium agreement; it is neither a third test point nor a calibration input. I fixed the following rule in the turn before querying either ASD row. This was a public-data exploration, not a sealed blind trial.

- Target the positive energy to take \(1s^2\,{}^1S_0\) to the one-electron \(1s\,{}^2S_{1/2}\) ground state plus a free electron at rest. Use \(Z=3,4\), not the ionic charges. Use a point nucleus of infinite mass throughout, without claiming that the ASD energies have that convention. No recoil, relativistic, radiative, isotope, or fitted corrections.
- In Hartrees the final bound electron has energy \(-Z^2/2\). Subtracting the two-electron energy gives \(I/E_h=Z^2/2-5Z/8+C\). For **screened**, \(C=(5/16)^2\); for **sheet**, \(C=(5/16)^2+9/160\). The correction lowers the two-electron energy and therefore *raises* the threshold. For **PT2**, \(C=0.157666429469\): the conventional large-\(Z\) total energy is \(-Z^2+5Z/8-0.157666429469\). This constant **replaces**, rather than augments, \((5/16)^2\) ([Turbiner & López Vieyra, arXiv:1405.5256v1, 2014, Table III](https://arxiv.org/html/1405.5256v1)). The only dimensional input is the [CODATA 2022 Hartree](https://physics.nist.gov/cgi-bin/cuu/Value?hrev), 27.211386245981 eV. No variational minimization or sign selection.
- For **each** ion, require \(|I_{\rm sheet}-R|\leq0.10\) eV and a reduction in absolute error against **each** comparator greater than \(2u\), where \(u\) is the row’s quoted uncertainty. The 0.10 eV is an exploratory accuracy goal, not spectroscopic precision; \(2u\) guards the ordering, not a statistical significance claim. One miss, tie, or missing uncertainty blocks advancement. No averaging away a failure.

**First result.** [NIST ASD v5.12, Ground States and Ionization Energies, both rows in eV](https://physics.nist.gov/cgi-bin/ASD/ie.pl?spectra=Li+II%2CBe+III&units=1&format=1&order=0&at_num_out=on&sp_name_out=on&shells_out=on&level_out=on&e_out=0&unc_out=on&biblio=on), Kramida et al. (2024), retrieved 2026-12-06. The parenthesized entries are **theoretical**, both reference L10054, [Drake (1988)](https://doi.org/10.1139/p88-100). They are not two independent experimental confirmations.

| Ion | Reference \(R\) ± \(u\), eV | Method | Prediction, eV | Prediction − \(R\), eV | Absolute error, eV |
|---|---:|---|---:|---:|---:|
| Li II | 75.6400970 ± 0.0000012 | Screened | 74.087251 | −1.552846 | 1.552846 |
| | | Sheet | 75.617891 | −0.022206 | 0.022206 |
| | | PT2 | 75.720211 | +0.080114 | 0.080114 |
| Be III | 153.896205 ± 0.000004 | Screened | 152.319986 | −1.576219 | 1.576219 |
| | | Sheet | 153.850627 | −0.045578 | 0.045578 |
| | | PT2 | 153.952946 | +0.056741 | 0.056741 |

The sheet adds the same 1.530640 eV on both rows. It removes most of the screened deficit without crossing zero; PT2 crosses zero on both. Neither matches reference precision. As a **post-score check** on the mass convention, using the same-Hamiltonian total energies in [Turbiner & López Vieyra, v3 (2015), Table 1, right column](https://arxiv.org/html/1405.5256v3) gives sheet residuals of −0.027406 and −0.045171 eV, respectively. The ranking survives; the residuals change. These are comparisons to calculations, not evidence for a particular physical origin of the correction.

**Cheapest execution and cost.** I ran the scalar calculation before any timing replay. Reproduce from one serial Python process, without a build, packages, or network:

```sh
python3 -c 'h=27.211386245981
for z,r in ((3,75.6400970),(4,153.896205)):
 b=z*z/2-5*z/8
 for a in (25/256,25/256+9/160,0.157666429469):
  p=(b+a)*h; print(z,p,p-r,abs(p-r))'
```

One fresh-interpreter replay (`-ISB`, aarch64, Python 3.14.10) reproduced all six outputs in **7.42 ms** from parent launch through captured output and reap. This is one batch wall time, not cold-cache latency or a per-method speed ranking. All three methods take the same scalar work with precomputed constants. Timing excludes source retrieval, human checking, and the historical work to derive coefficients or generate the reference. **No rigorous matched-cost, matched-accuracy SOTA point was established.**

**Next test and stop rule.** Freeze B IV (\(Z=5\)), the identical three constants, ASD edition, threshold, and per-row gate before fetching its ASD row. Preserve the first predictions, then attach the row, uncertainty, source flag, and signed residuals. The literature check above exposed nonrelativistic sequence energies, including \(Z=5\); label this continuation exploratory too. Stop the sequence on failure rather than introducing a \(1/Z\) adjustment. Beating PT2 on two rows does not establish superiority to higher-order conventional theory.

**Separate low-cost spectroscopy test:** test whether the sheet’s \(n\)-only Coulomb energy (line 4074) resolves the hydrogen \(2p\,{}^2P_{3/2}-2p\,{}^2P_{1/2}\) interval. It predicts exactly zero; the leading point-nucleus Dirac comparator predicts \((E_h/h)\alpha^2/32\) Hz. Run `python3 -c 'print(0, 6579683920499900*(7.2973525643e-3)**2/32)'` using the [pinned CODATA constants](nuclear/data/refs.toml). Compare each to the difference of those two H I fine-structure levels in ASD v5.12, converting cm\(^{-1}\) to Hz with exactly 29979245800 Hz/cm\(^{-1}\). Require absolute error ≤50 MHz; do not substitute a blended Lyman line or add a fitted splitting. This tests a specific limitation of the \(n\)-only equation, not the two-electron correction.

VERDICT: PROPOSAL


===== PLAN B (astra-B) =====
**Advance the fixed \(9/160\) correction to one more transfer test, not to a precision or efficiency claim.** It reduces the screened error on both Li II and Be III and beats the second-order comparator on both under the frozen mass convention. The margin over second order is only 11 meV on Be III, and one more published perturbation term reverses the ranking on both ions.

**What was tested.** This is **our extension of the formula, not an author prediction**. The [condensed sheet at `d2bda8d`, lines 4045–4064](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d83b861568d0b79c8ab5d3c7d25769c766/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4045-L4064) writes a symbolic \(Z\), evaluates the closure at \(Z=2\), and uses the alpha-particle reduced-mass factor for helium. The separate three-parameter minimization there is not the closure. The [previous helium comparison](nuclear/cases/He-coverage-v1/results.md) was already exposed; it motivates this scan but does not count as a third success.

Before looking up the two rows, I fixed the target edition, methods, mass convention and advancement rule in this turn: **within 0.050 eV on each ion and smaller absolute error than both alternatives on each**, robust to reference uncertainty and rounding. This is a coarse exploratory tolerance, not one derived from the evaluator’s precision. The public rows are now exposed; there is no independently witnessed blind result.

**Equations and inputs.** Take a stationary point nucleus, \(M=\infty\) for **all** methods, with no isotope rescaling, recoil, relativity, finite size or QED. The observable is positive energy to remove one electron from \(1s^2\,{}^1S_0\) to the hydrogenic \(1s\) threshold: \(I=E_{\rm one}-E_{\rm two}\), \(E_{\rm one}/E_h=-Z^2/2\). This compares simple nonrelativistic outputs to physical threshold estimates, not to exact solutions of the same Hamiltonian. Permit only \(Z=3,4\), the printed coefficients below and \(H=27.211386245981\) eV per Hartree ([CODATA 2022, `codata22.Eh_eV`](nuclear/data/refs.toml)). With \(A=Z^2/2-5Z/8\), the three predictions in eV are:

- **Screened:** \(H[(Z-5/16)^2-Z^2/2]=H[A+25/256]\).
- **Sheet extension:** \(H[A+25/256+9/160]\). The threshold rises, not falls, when the two-electron energy is lowered.
- **Second order:** \(H[A+0.15766642946915]\). The signed second-order term in the **total energy** is negative ([López Vieyra & Turbiner, v3, 2013, Table 1](https://arxiv.org/html/1309.2707v3)). It **replaces** the entire constant in the threshold polynomial; adding it to the screened result would count \(25/256\) twice.

No fitted offsets, effective masses, ion-specific coefficients, dropped rows or post-score change of tolerance.

**First result.** I ran the scalar arithmetic with `python3 -c`, then subtracted the two [NIST ASD v5.12 ground-state ionization energies](https://physics.nist.gov/cgi-bin/ASD/ie.pl?spectra=Li+II%2CBe+III&units=1&format=0&at_num_out=on&sp_name_out=on&level_out=on&e_out=0&unc_out=on&biblio=on) (2024 edition, retrieved 2026-12-06). Each method cell gives **prediction (signed error = prediction minus ASD)**, in eV.

| Ground-state threshold | ASD value ± quoted uncertainty | Screened | Sheet extension | Second order |
|---|---:|---:|---:|---:|
| Li II → Li III | 75.6400970 ± 0.0000012 | 74.087251 (−1.552846) | 75.617891 (−0.022206) | 75.720211 (+0.080114) |
| Be III → Be IV | 153.896205 ± 0.000004 | 152.319986 (−1.576219) | 153.850627 (−0.045578) | 153.952946 (+0.056741) |

The sheet raises both thresholds by exactly \(9H/160\), about 1.531 eV; both remain low. Its absolute-error advantages over second order are 0.057908 and 0.011163 eV. Neither the rankings nor the tolerance decisions change if each target moves by its quoted uncertainty plus half its last printed digit. Both ASD values are parenthesized **theoretical** entries citing the same L10054, [Drake (1988)](https://doi.org/10.1139/p88-100); these are not two independent measurements. The sheet misses by tens of meV against quoted uncertainties of a few µeV.

**Cost and decision limit.** Cheapest first step and replay, no build or target file needed:

```sh
python3 -ISB -c 'H=27.211386245981
for z in (3,4):
 b=(z-5/16)**2-z*z/2
 print(z,[H*x for x in (b,b+9/160,z*z/2-5*z/8+.15766642946915)])'
```

The first output was retained before timing. One timed fresh CPython 3.14.10 child replay of the six outputs took **7.77 ms** from launch through stdout capture and reap; serial scalar code, no affinity or cold-cache claim. That excludes source retrieval, prior coefficient derivation and grading. With published constants all three methods need the same polynomial work after constant folding. I have **no rigorous cost/accuracy SOTA point** on matched physics, hardware and precision.

There is a stronger cheap challenge than the one in the gate: as a **post-score diagnostic**, subtract \(H(0.00869903152790)/Z\) from second order (same paper, Table 1). Its residuals are **+0.001210 and −0.002437 eV**. Thus the gate buys only one falsification attempt, not preference for the sheet over conventional theory. Use the next consecutive ion, B IV, with unchanged masses, thresholds rule and constants; register that third-order comparator too before fetching the ASD row. Stop pursuing a comparative advantage if the extension misses 0.050 eV or fails to beat any registered comparator. The coefficient paper already displays nonrelativistic energies for higher \(Z\); do not call that follow-up blind.

**Separate low-cost spectroscopy test:** distinguish a mass-independent 1S–2S formula (zero D-minus-H shift) from conventional reduced-mass scaling. The complete forward command is:

```sh
python3 -c 'p=1836.152673426; d=3670.482967655
print(0., .75*3.2898419602500e15*(d-p)/((1+p)*(1+d)))'
```

Inputs are CODATA 2022 proton/electron and deuteron/electron mass ratios and \(cR_\infty\). Compare both signed Hz residuals with `hd.1s2s.shift` in the [reference ledger](nuclear/data/refs.toml), [Parthey et al. (2010)](https://doi.org/10.1103/PhysRevLett.104.233001), \(670994334606(15)\) Hz. Use a descriptive 1 GHz absolute-error gate, not a 15 Hz precision claim. This is a runnable retrospective mass-effect check: the shift itself enters the adjustment underlying \(R_\infty\).

VERDICT: PROPOSAL


===== LAST ATTACK ON A =====
**The Li II and Be III scores stand.** I checked the [NIST ASD v5.12 rows](https://physics.nist.gov/cgi-bin/ASD/ie.pl?spectra=Li+II%2CBe+III&units=1&format=1&order=0&at_num_out=on&sp_name_out=on&shells_out=on&level_out=on&e_out=0&unc_out=on&biblio=on) and replayed the arithmetic with `python3 -c`. The sheet residuals are **−22.206 and −45.578 meV**, versus PT2’s **+80.114 and +56.741 meV**. Both pass A’s stated gate by more than the row uncertainties. The [sheet, lines 4044–4064](repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex) supports calling this an extension: the expression contains \(Z\), but the worked case is helium. One further scalar test is warranted; preferring the sheet as a practical approximation is not.

1. **MINOR for the proposed test; decisive against a broader accuracy claim — one more published coefficient reverses both rankings.** [Turbiner & López Vieyra, v1, 20 May 2014, Table 3](https://arxiv.org/html/1405.5256v1) gives \(e_3=+0.008699031528\) in the total-energy expansion. Thus \(I_{\rm PT3}=I_{\rm PT2}-E_h e_3/Z\). I get residuals of **+1.210 meV for Li II and −2.437 meV for Be III**, with no fit or ion-specific inputs. That costs one more division and subtraction using published constants, not a new solver. Keep the original PT2 gate and its outcome; report PT3 as a post-score challenge now and freeze it as a comparator for B IV. Otherwise a reader may mistake a win against a particular truncation for a reason to use the formula.

2. **MINOR — the correction transfers an offset, not the variation with \(Z\).** Subtract the Li prediction from the Be prediction: screened, sheet and PT2 all give **78.232735 eV**, against the ASD difference **78.256108 eV**. None improves that **−23.373 meV** spacing error over either of the others. There is also a concrete stress test already exposed: using the infinite-mass \(Z=5\) energy in [v3, 2 June 2015, Table 1](https://arxiv.org/html/1405.5256v3), the B IV sheet residual is **−56.200 meV**, PT2 **+46.119 meV**. The PT2 ranking has *already reversed for that Hamiltonian*. This is not the B IV ASD score; I did not fetch that row. The remaining question is whether the ranking also reverses for the adopted physical threshold. That distinction matters more than another timing run.

3. **MINOR — make the next exposure order auditable.** The saved proposal contains both the rule and the scores; from that document alone I cannot verify when the 0.10 eV threshold was chosen. That is not evidence it was chosen after scoring. For B IV, preserve the actual forward outputs before the reference lookup: **259.294748 eV sheet, 259.397068 eV PT2, 259.349726 eV PT3**. For the original comparison the sheet/PT2 tie is at **259.345908 eV**; a reference above that midpoint favors PT2. No isotope substitution or change of tolerance after lookup. A short ordered record suffices; no infrastructure or heavy hardware is needed.

The separate H I doublet test is runnable: the stated constants give **10.949284 GHz** versus exactly zero from the \(n\)-only equation. Keep it labeled a test of *that equation*, not of every possible correction to it. I see no budget blocker and no basis for a matched-cost SOTA claim. The two ASD rows are theory with a common source; A is right not to count them as independent measurements.

VERDICT: NO-BLOCKING-OBJECTIONS


===== LAST ATTACK ON B =====
**No blocking objection to one more ASD lookup.** There is a blocking distinction for interpretation: the sheet earned a test against the next *physical threshold*, not another chance to establish that it is the best cheap approximation. On the latter question, the third-order comparator already wins on both ions.

I reproduced the signed errors with `python3 -c` against the [NIST ASD v5.12 rows](https://physics.nist.gov/cgi-bin/ASD/ie.pl?spectra=Li+II%2CBe+III&units=1&format=0&at_num_out=on&sp_name_out=on&level_out=on&e_out=0&unc_out=on&biblio=on). The sheet is low by **22.206 and 45.578 meV**; second order is high by **80.114 and 56.741 meV**. Both decisions survive reference rounding. The proposal also gets the attribution right: lines 4052–4054 of the [condensed sheet](repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex) retain \(Z\), but line 4064 reports helium. Extending the closure is our test, not the author’s Li or Be prediction.

1. **MINOR for the lookup; material to the decision — the matched-physics B IV test already fails.** [López Vieyra & Turbiner, v3 (2013), Table 2, right column](https://arxiv.org/html/1309.2707v3#S0.T2) gives the fixed-nucleus nonrelativistic \(Z=5\) energy as \(-22.030971580242781\,E_h\). Subtracting from the one-electron energy gives a threshold of **259.350949 eV**. Against that target the sheet is **−56.200 meV**, second order **+46.119 meV**, and third order **−1.223 meV**. Thus the sheet already misses 50 meV and loses to *both* conventional methods on the Hamiltonian it approximates. I did **not** fetch the B IV ASD row. That lookup can still answer a distinct question: is the physical threshold closer to the sheet? To beat third order it must lie below their midpoint, **259.322237 eV**, before the uncertainty guard. Even a pass would not reverse the matched-Hamiltonian result. Keep the two decisions separate.

2. **MINOR — the two-ion pass tests the offset, not the charge dependence.** All three gated formulas have exactly the same Li-to-Be spacing, as the repository’s [target-free algebra](nuclear/cases/he-sequence/algebra.md) makes clear. Moreover, the sheet and second order differ by **102.320 meV** at every \(Z\). Being within 50 meV of the sheet therefore *implies* being closer to it than to second order; the ordering is useful to report but not an additional hurdle cleared. In the nonrelativistic large-\(Z\) limit the second-order threshold error tends to zero while the sheet error tends to **−102.320 meV**. The two passes identify a useful low-\(Z\) range to probe, not an asymptotically transferable correlation law.

3. **MINOR — distinguish a reported pre-score decision from an auditable one.** The [case reference directory](nuclear/cases/he-sequence/refs/README.md) contains both ASD rows, their isotope assignments (⁷Li and ⁹Be), and hashed v5.12 snapshots. I could verify the values but not, from the saved proposal and [run metadata](log/2026/12/2026-12-06-astrapair-gan-he-sequence/run.json), when the 50 meV rule was fixed relative to first exposure. That is not evidence of tuning. Describe the ordering as self-reported unless an ordered turn record is supplied. For B IV, put the predictions, comparator list and stop rule in one saved message *before* the query. No new infrastructure is needed. The scalar run is practical on one CPU; I did not independently verify the quoted 7.77 ms, and nothing in the decision depends on it.

4. **MINOR — the H/D suggestion is a replay, not a new lead.** The [D-A5 contract](nuclear/cases/D-A5-transfer-v1/contract.md) and [one-core result](nuclear/cases/D-A5-transfer-v1/exposed_reduced_mass-v1a.md) already test the zero-shift law against reduced-mass scaling, using measured H normalization rather than \(cR_\infty\). The proposed command works: its reduced-mass residual is **+12.696 MHz**, versus **−670.994 GHz** for zero shift. Call it a normalization cross-check on the same observation. The contract also records a dependence through the adjusted mass inputs, not just through \(R_\infty\); the replay earns no fresh empirical credit.

VERDICT: NO-BLOCKING-OBJECTIONS