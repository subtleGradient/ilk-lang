<!-- openai/gpt-6.2-astra#xhigh · attack · ses_db0932c2dffeGETv16vKgXUw0y · 347 s -->

**The octupole geometry passes its coarse accuracy test, but screening makes both predictions worse. The mirror calculation is worth building only after freezing which Hamiltonian it solves. The deuteron test is feasible, but a closed-form control already passes its proposed accuracy gates.**

### BLOCKING — The mirror calculation does not yet specify one reproducible Hamiltonian

At `d2bda8d`, M04:872–931 projects **`slater_kernel_mw`**. The covariant inclusion–exclusion kernel is a different function, **`slater_ie_covariant`** (M04:1860–1865), and the box-inertia correction is another operation. This distinction matters specifically for mirror differences: the upstream breathing calculation uses the four-body branch for ⁷Li and the three-body branch for ⁷Be (M04:3217–3238, 3273–3278). Replaying that difference successfully would not validate a charge-symmetry calculation. “Audit which terms” after choosing a kernel leaves the main physics decision open.

Freeze the same named kernel, inclusion–exclusion order, box prescription and norm cutoff for both partners. Require \(|D|<1\) keV with equal nucleon masses and a charge-symmetric bank before introducing physical symmetry breaking. Merely zeroing `VCoul_erf` is not that test: M00:471–505 puts short-range Coulomb *inside* the pp channels as well as adding the separate Coulomb vector. Also disclose that the neutron-rich legs at A=13 and 14 were already inspected against experiment (NG:1228). The mirror **difference** is a new target; these are not six unseen masses.

**Cost risk:** `temp.py`:2232–2243 has five A=13 packets. Adding both proposed radial scalings gives 15 packets, hence 120 rather than 15 packet pairs. If all three Euler grids are doubled, that is **64×** the base kernel work per mirror (M04:879–892, 912–920). The 1,975-second suite replay is real, but not a timing of that refinement. Time a representative pair on cake/tosh and extrapolate *before* the full run. Exceeding the cap is a cost failure, not a falsification of charge physics.

### BLOCKING — The E3 test can already be scored; do not rank it as an open screening opportunity

The published **downward** strengths are **103(17)** for ¹²C ([Bijker et al., 2023, Table 2](https://arxiv.org/html/2309.16586v1)) and **205(10)** for ¹⁶O ([Bijker & Iachello, 2014, Table 1](https://arxiv.org/html/1403.6773v2)), both in \(e^2\mathrm{fm}^6\). No factor-of-seven conversion is needed for these tables.

| | ¹²C | ¹⁶O | Mean absolute log error |
|---|---:|---:|---:|
| Proposed screened | 68.8 | 154.7 | 0.343 |
| Same geometry, unscreened | 83.6 | 188.2 | **0.147** |

Both pass ×2; unscreened is closer on **both**. This is a useful result, not grounds to discard the geometry. Record it as a completed two-card benchmark, reject the screening advantage **for this prescription**, and do not change the length or the transferred stress to rescue it. At fixed multipolarity the screening is exactly degenerate with a length rescaling: \(T_3^2=0.8222\) has the same effect as reducing \(d\) by just 3.2%. Two such strengths cannot independently identify screening and size.

### BLOCKING for a usefulness claim — Both remaining gates admit much cheaper explanations

- **Mirrors:** On the three proposed pairs the uniform sphere has about **0.846 MeV RMS** against `nuclear/atlas/ground-states.csv`. Subtract just \((Z_>-Z_<)\delta\) from that sphere, fixing the single offset solely on the development pair ⁷Li/⁷Be (\(\delta=0.614\) MeV). RMS becomes **0.088 MeV**, with errors \(+0.057,-0.014,-0.141\) MeV in the plan’s order. This is a **post-hoc empirical counterexample**, not a derived law or blind victory. It shows why beating the uncorrected sphere at 0.35 MeV would be interesting for a no-new-fit Hamiltonian, but insufficient to recommend an hours-long practical calculator. Keep both controls and reserve another mirror family before claiming transfer.
- **Deuteron:** The Gaussian lacks the known bound-state tail. I checked an analytic control \(u=N(e^{-ar}-e^{-br})\), with \(a=0.23161\ \mathrm{fm}^{-1}\) from \(E_d\) and \(b=1.0360\ \mathrm{fm}^{-1}\) from the model’s own point-proton mean square displacement, \(2.208^2-0.8195^2+0.11699\ \mathrm{fm}^2\). Fold with the dipole \([1+q^2(0.9090^2-0.11699)/12]^{-2}\) to match the proposed dressed nucleon slope. The integral is analytic: \(\int_0^\infty e^{-cr}j_0(kr)\,dr=\arctan(k/c)/k\). It gives **0.600 and 0.438** against **0.627 and 0.474**, and **7.1% median relative error** on all eight [Abbott et al. Table 1 points, v2, 2000](https://arxiv.org/html/nucl-ex/0002003v2). No Abbott point fixed either length. This too is a diagnostic control, not a blinded discovery. Require the actual wavefunction to improve on it before crediting the calculated *shape*.

**MINOR — Correct the deuteron interface and slope check.** M03:304–312 normalizes \(u,w\), but M03:436–443 **does not return them**. Expose the pre-dressing arrays. The cake M01 replay, line 24, gives induced proton radii 0.8195 bare and 0.9090 dressed; M03:67–68 uses the former. Thus the proposed fold implies a deuteron radius of **2.243 fm**, not the replay’s 2.208. Check \(-6\,dG_C/dq^2\) against the chosen convention as well as \(G_C(0)=1\). I did not run the projected mirror solver or the deuteron fold; the control numbers above are arithmetic, not timings or outputs of those machines.

**What survives:** retire the chart-wide mass attempts; the uncollapsed v2 lattice still gives 270.6 MeV RMS. Keep the correction that “0/271 closer than Schmidt” is not “271 wrong signs.” Ask #106 for the executable bulk response. The best immediate expenditure is the deuteron extraction with the stronger control, then the symmetry-null and timing pilot for mirrors. The stakeholder risk is calling a factor-of-two geometry match, or a reasonably shaped bound-state tail, evidence that the continuum terms did the work.

VERDICT: BLOCKING
