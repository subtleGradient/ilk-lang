<!-- openai/gpt-6.2-astra#xhigh · attack · ses_db089e939ffelYGCwoY5kQqvmw · 397 s -->

**Keep the deuteron first, move the trinucleon charge calculation to second, and leave mirrors as a timing pilot.** I found a published conventional deuteron wavefunction that beats the proposed 7.14% control without a new eigensolve, and a primary experimental table that clears the trinucleon data gate. The remaining blockers concern what a passing test would establish.

### BLOCKING for a deuteron usefulness claim — the conventional control is substantially stronger than 7.14%

[Machleidt, CD-Bonn, arXiv:nucl-th/0006014v1 (2000), Appendix D, Eqs. 167–175 and Table 20](https://arxiv.org/html/nucl-th/0006014v1) tabulates an 11-term representation of **both** deuteron radial amplitudes. I evaluated that table, enforcing its short-distance coefficient constraints, and integrated the plan’s \(j_0(qr/2)\) operator with its **unchanged slope-matched dipole nucleon factor**. No Abbott point set a coefficient. Midpoint quadrature on 0–50 fm gave normalization 0.9999998 and point radius 1.9660 fm; halving the step from 0.05 to 0.025 fm did not change the displayed predictions.

| | \(G_C(0.86)\) | \(G_C(1.15)\) | Median relative error, eight points |
|---|---:|---:|---:|
| Plan’s analytic tail + dipole | 0.5997 | 0.4383 | 7.14% |
| CD-Bonn table + **same dipole** | 0.6263 | 0.4679 | **0.96%** |
| [Abbott et al., Table 1, v2 (2000)](https://arxiv.org/html/nucl-ex/0002003v2) | 0.627(11) | 0.474(8) | — |

This is a practical control, **not** a parameter-count victory or a blind discovery: CD-Bonn was fitted extensively to nucleon scattering, the nuclear radii are not matched, and I used the plan’s nucleon fold. It does show that the user need not pay for another conventional solver to get an accurate comparison. Freeze a crossed comparison: M03 versus CD-Bonn wavefunctions, each with the dipole and with identical M01 factors. Retain the same-radius tail for the narrower shape question. Beating the tail but losing to the published table is a useful physics result, not a practical advantage.

Also report the known low-\(q\) failure alongside any finite-\(q\) success. The proposed slope check enforces 2.24276 fm against [CODATA 2022’s 2.12778(27) fm](https://physics.nist.gov/cgi-bin/cuu/Value?rd): **11.1% high in mean-square radius**. Passing the 0.5% internal check validates the implementation, not that slope. I did not run the M03–M01 fold.

### BLOCKING for the trinucleon interpretation — the data exist, but the text and code specify different coordinates

[Collard et al., HEPL-336 (October 1964), Table II, p. 28](https://www.osti.gov/servlets/purl/4621238), published in [*Phys. Rev.* 138, B57 (1965)](https://doi.org/10.1103/PhysRev.138.B57), gives separated charge form factors **with uncertainties for both nuclei**. There are ten rows from \(q^2=1\) through \(6\ \mathrm{fm}^{-2}\), inside the proposed \(q\) interval. For example, at \(q^2=4\), \(F_{\rm ch}=0.175(4)\) for ³H and \(0.1326(15)\) for ³He. These are extractions at individual transfers, not samples of a fitted density curve. Verify the transcription against the scan—the OCR mangles decimal points. Failure to recover a Beck table is no reason to cancel. Freeze Collard as the benchmark and reserve Beck as an independent experiment if recoverable.

At `d2bda8d`, **NG:814,820–823** says the pocket-Hamiltonian wavefunction is already in laboratory coordinates: use \(\langle x_p^2\rangle_{\rm CM}\) directly. **M03:937–954** instead multiplies the point-proton second moment by \(1-\langle\Lambda\rangle\). Moreover, M03:727–735,946–947 constructs a **proton-weighted** response. Applying that same length contraction to the neutron density inside \(j_0\) is not fixed by the radius: since \(G_E^n(0)=0\), the choice first affects that contribution at order \(q^4\). The proposed slope test cannot detect it.

Preregister the literal NG laboratory-coordinate operator and the M03-based contracted variant separately, with the same bare nucleon factors; name the primary before calculating residuals. Score both on each isotope. Do not publish whichever wins as “the theory’s prediction.” This is cheap compared with constructing the Gaussian matrix elements and directly tests whether the contraction buys anything.

### BLOCKING for mirror promotion, not for the timing pilot — convergence is looser than the advantage sought

The allowed refinement shift, 0.10 MeV, exceeds the **entire 0.088 MeV RMS** of the offset-sphere control. On A=13 and 14, I also reproduce errors of **20.5 and 7.2 keV** by interpolating \(D/|N-Z|\) between the non-target A=12 and 15 rows of `nuclear/atlas/ground-states.csv`, before electronic corrections. This uses neighboring measurements; it is a practical comparator, not a mass-independent derivation.

Keep 0.10 MeV for deciding whether a coarse physics test can proceed. For a claimed practical win, require the improvement over the control to survive the full numerical error range. Budget the pilot in actual work units: under the ledger’s 15-packet combined refinement, doubling the M04:872–892 default grids means \(2\times120\times14^2\times20\times2=1{,}881{,}600\) angle/parity evaluations for the two partners alone. At chunk 24 that permits **92 ms per chunk** on a serial tile schedule before consuming the two hours, even without the null and other checks. Measure aggregate throughput and peak memory on cake or tosh; I have not timed it. A cost stop is not evidence against mirror physics.

**What holds up:** the common mirror Hamiltonian and charge-symmetry null repair the earlier conceptual problem. Closing E3 without a screening claim is warranted. Retiring the chart-wide block machines is also warranted: the [v2 lattice-only result](nuclear/theory/results/block-bond-v2.md) was already 270.6 MeV RMS before continuous collapse. The trust risk is not a failed pilot; it is calling agreement on one deuteron curve, two charge distributions, or three mass differences a transferable calculator without showing which part of the theory improved the prediction.

VERDICT: BLOCKING
