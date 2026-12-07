<!-- openai/gpt-6.2-astra#xhigh · attack · ses_db089e96bffexTObMiwUvZepYw · 307 s -->

**Authorize the deuteron fold as a short falsification test, not yet as a working calculator.** Two issues affect the decision: its success gate can award a win over a weaker analytic model while losing to a stronger one of identical cost, and the mirror calculation’s numerical tolerance is larger than the advantage it is supposed to detect.

### BLOCKING — #1’s 7.14% gate does not isolate a gain from the calculated wavefunction

I reproduced the 7.14% median absolute relative error on the eight [Abbott et al. extractions, Table 1, v2 (2000)](https://arxiv.org/html/nucl-ex/0002003v2). Keeping **exactly the proposed Hulthén wavefunction**, I get:

| Nucleon charge factor multiplying the Hulthén integral | Median error |
|---|---:|
| Proposed dipole, \((1+q^2s/12)^{-2}\) | 7.14% |
| Monopole, \((1+q^2s/6)^{-1}\), **identical normalization and slope** | **4.85%** |
| Empirical \(G_E^p+G_E^n\), [Kelly (2004)](https://doi.org/10.1103/PhysRevC.70.068202) as implemented in M01:2069–2080 | **4.90%** |

Here \(s=0.9090^2-0.11699\ \mathrm{fm}^2\). I used the analytic identity \(\int_0^\infty e^{-kr}j_0(qr/2)\,dr=2\arctan[q/(2k)]/q\). The monopole introduces no new length or fit; Kelly is an empirical comparator, not a parameter-free prediction. These are **post-hoc controls**, not blind successes. But they establish a counterexample: a 6% result could pass the proposed comparison without buying accuracy. Retain the original score and add **Hulthén × the identical M01 Sachs factors** to isolate the value of solving M03. Report every residual: the 10% gates on Abbott’s first two points permit deviations of 5.7 and 5.9 quoted standard uncertainties.

There is also a source discrepancy worth recording before the run. NG:861 at `d2bda8d` claims a bare \(P_D=5.04\%\) and \(Q_d=0.2858\ \mathrm{fm}^2\). The [cake M00 replay, line 5](nuclear/upstream/replay/cb149d3/cake/trefoil_00_build_step12_bank.out) prints **0.00% and 0.0098** for the bank used here; M00:396–420 and M03:294–312 construct the same bare radial eigenproblem. M03:325–334 obtains 3.72% only by constructing a *different* \(w\). Use the proposed bare arrays, print their actual \(P_D\), and do not credit a monopole hit to NG’s claimed tensor admixture. At \(P_D<0.005\%\), removing \(w^2\) and renormalizing the same \(u^2\) changes the point form factor by less than \(10^{-4}\), since \(|j_0|\le1\).

Finally, 2.243 fm is a correct **implementation** target, not a successful low-\(q\) prediction: [CODATA 2022](https://physics.nist.gov/cgi-bin/cuu/Value?rd) gives 2.12778(27) fm, so the model’s squared-radius slope is 11.1% too large. This does **not** determine its finite-\(q\) score; I did not run that fold.

### BLOCKING for deployment — #3 cannot resolve its practical comparator at 50 keV

From the [AME census](nuclear/atlas/ground-states.csv), I reproduce interpolation errors of **20.48 and 7.25 keV**, or **13.86 keV MAE**, before electronic corrections. A last refinement that changes \(D\) by 40 keV passes the proposed convergence test yet can reverse the practical verdict. Keep 50 keV for the 0.30-MeV *physics pilot*. For a usefulness claim, require the solver MAE **plus its numerical uncertainty** to beat the electronically consistent interpolation MAE. Include sensitivity to the norm cuts: `temp.py`:610–620 discards small diagonal norms and normalized overlap eigenvalues below 0.002. Added outer packets do not test the tail if the solver discards their directions. Log the retained ranks and repeat with relaxed cuts.

The four-hour cap is sensible; a packet-pair timing needs to reflect the actual refinement. At the doubled grid, `temp.py`:173–178,1649–1685 gives **4,608 orientations** per packet pair, in tiles of 72. Even **ten** packets per partner mean 7,040 tiles for one physical mirror comparison, allowing **2.05 seconds per tile** before symmetry checks or other refinements. At \(A=14\), one complex `72 × 8⁶` array in the same-species calculation is 288 MiB, with several intermediates (`temp.py`:1311–1346). These are operation counts, not measured runtimes. Time both diagonal and off-diagonal tiles and record peak memory on cake/tosh. Also use the documented trimmed source: the pinned `temp.py` contains non-Python console text starting at 2477; the [replay receipt](nuclear/upstream/replay/cb149d3/cake/temp.receipt.txt) records the cut. A budget stop is not evidence against mirror symmetry.

### MINOR — #2 is a fair test of a specified extension, not of a unique upstream charge operator

M03:937–954 contracts the point-proton mean-square radius by \(1-\langle\Lambda\rangle\). NG:820–823 instead says the pocket wavefunction already gives **laboratory** coordinates and writes the radius without that extra contraction. The revision correctly labels its finite-\(q\) extension ours. Keep the M03 version primary and report the no-contraction version as a fixed diagnostic, not a replacement if the primary misses. Likewise, using dressed nucleon factors for deuterium but bare ones for the trinucleons tests two prescriptions, not transfer of one charge operator across \(A\). I verified the [Beck publication (1987)](https://doi.org/10.1103/PhysRevLett.59.1537), not a usable point table; the half-day data gate should stand.

**What the revision gets right:** it retires carbon E3 without moving the goalposts, distinguishes a failed chart-wide construction from an impossibility theorem, and does not claim a speedup against an expensive solver when an analytic control will do. The main trust risk now is calling these few-card benchmarks evidence of a transferable calculator. A positive pilot earns a frozen transfer test, not that conclusion.

VERDICT: BLOCKING
