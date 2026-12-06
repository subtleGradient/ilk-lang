You are side A (astra-A); the other side is astra-B.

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