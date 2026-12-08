You are side B (astra-B); the other side is astra-A.

ROLE: attacker. Below is the QUESTION and the OTHER SIDE'S current plan. Attack it, quads-prep style:
1. Falsification: facts, files or published measurements that contradict it (check them; cite them).
2. Stress test: what-ifs and edge cases that break it (be creative, then judge which are real).
3. Practical and stakeholder audit: will it actually run on the available hardware and budget, and will the intent
   holder accept it? Name unstated fears or trust objections if they would sink it.
Rank objections as BLOCKING (the plan is wrong or unsafe to act on until fixed) or MINOR. Say what the plan gets
right too, briefly. End with exactly one line: VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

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



===== OTHER SIDE'S PLAN =====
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