<!-- openai/gpt-6.2-astra#high · revise · ses_db2d0b318ffeRsmYslHDeVfR1M · 65 s -->

**Objection ledger**

1. **Conceded; fixed in the receipt.** `nuclear/policy/score.py:126–136` scores accuracy independently of the cross-check. Report the output’s agreement with the observation separately from whether that output can be attributed to the model. Preserve dependency and exposure as separate fields despite the scorer’s precedence at lines 54–62.
2. **Conceded; fixed in the solver gate.** Specify rank inequalities, finite pivots, midpoint return and rejection of undefined convergence ratios. Require both per-level and interval checks; neither substitutes for the other.
3. **Conceded.** The caps are budgets, not measurements. Define the timed workload, forbid warm result reuse, and withhold metered delivery certification pending `.tasks/task-nuclear-ilk-gas.md`. Neither host was benchmarked here.
4. **Conceded.** Label every use verdict **“public replay; pilot-selected 1 GHz budget.”** The threshold has no independent instrument validation; the lane had already discussed the discrepancy (`nuclear/upstream/changes-cb149d3-to-d2bda8d.md:273–278`). Freezing it now prevents movement, not prior exposure.

**Freeze contract: H-centroid-v1**

**One observation.** Score isolated electronic ¹H in its rest frame, zero external field, \(Z=1\). Use the \(1S_{1/2}\to2S_{1/2}\) excitation, with each level averaged over hyperfine components using normalized \(2F+1\) weights. Report the positive ordinary frequency \(\nu=(E_2-E_1)/h\), not angular frequency, a component frequency or the single-photon laser frequency. Signed residual \(d=\nu_{\rm out}-\nu_{\rm obs}\), in Hz.

The scorer alone reads `[ref.h.1s2s]`, `nuclear/data/refs.toml:924–938`: **2 466 061 413 187 035 Hz**, standard uncertainty **10 Hz**. [Parthey et al., arXiv:1107.3101v1, 15 July 2011](https://arxiv.org/abs/1107.3101v1), PRL **107**, 203001, identifies the centroid and the Cs fountain/comb reference. CODATA 2022 Table XI A6 (`nuclear/refs/codata22-hydrogen-theory.md:838–859`) is the same observation in kHz: multiply value and uncertainty by 1000. No A7 averaging, isotope transfer or second observation.

**Permitted physical inputs.** Use the printed decimals from these two CODATA 2022 rows (Mohr et al., RMP **97**, 025002, 2025):

- `[ref.codata22.cRinf]`, `refs.toml:124–138`: \(C=cR_\infty=3.2898419602500(36)\times10^{15}\) Hz. Exact SI \(c\); adjusted \(R_\infty\) depends on electronic H/D spectroscopy **including A6**, muonic H/D Lamb shifts and theory, bound-state QED and other adjusted constants.
- `[ref.codata22.mp_me]`, lines 396–410, **finite-mass methods only**: \(q=m_p/m_e=1836.152673426(32)\), \(p=q/(1+q)\). Proton, not neutral-atom mass. Dependencies include Penning-trap mass ratios, spin-precession/cyclotron ratios and bound-electron \(g\)-factor theory, binding energies and HD⁺ spectroscopy/theory.

Use \(\alpha^2m_ec^2/h=2C\) as a unit identity, not an independent datum. No separately rounded Hartree, fitted offset or lookup of level energies in any producer.

| Record | Equation and output |
|---|---|
| Reduced-mass analytic | Nonrelativistic point Coulomb: \(E_n/h=-Cp/n^2\); report \(3Cp/4\). |
| Reduced-mass radial | Solve \(Hu=-u''/2-u/x=\lambda u\) for \(u=rR,\ell=0\) in reduced Bohr radii and reduced Hartrees. Report \(2Cp(\lambda_2-\lambda_1)\); no analytic eigenvalues in the solver. |
| Upstream infinite mass | [`Continuum Mechanics/Cheat Sheet - Condensed.tex` at d2bda8d83b861568d0b79c8ab5d3c7d25769c766](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d83b861568d0b79c8ab5d3c7d25769c766/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4027-L4039), lines 744–746, 4027–4031, 4036–4039: \(v_n=Z\alpha c/n,\ m_ev_nr_n=n\hbar,\ r_n=n^2a_0/Z,\ E_n=-Z^2\alpha^2P_cV_\tau/(2n^2)\), with \(P_cV_\tau=m_ec^2\). For H, \(\Delta E=(3/8)\alpha^2m_ec^2\); report **\(3C/4\)**. No \(p\), rounded joule illustration or substitution of the adjacent ground-state binding formula. This evaluates a conditional formula using an external scale. |
| Historical abstention | `cb149d3ba7d35b41749ba769be4ae56bf76b13db`: no normalized absolute-frequency route identified. `nuclear/upstream/inventory-cb149d3.md:46` identifies proportionalities and a conditional pressure-scaling theorem. Preserve null output, not zero, a miss or the later formula. |

**Numerical fidelity gate.** Binary64, Dirichlet \(u(0)=u(L)=0\); use every combination \(L=48,96\) and \(s=1/32,1/64,1/128\). Interior sites \(i=1,\dots,L/s-1\), diagonal \(D_i=s^{-2}-1/(is)\), off-diagonal \(b=-1/(2s^2)\). Count negative Sturm pivots at trial energy \(t\): first \(D_1-t\), then \(D_i-t-b^2/P_{i-1}\); reject nonfinite arithmetic, replace each pivot of magnitude below \(10^{-100}\) by \(-10^{-100}\) before counting and reuse. For **each** rank \(k=1,2\), bisect from \([a,b']=[-1,0]\), maintaining \(N(a)<k\le N(b')\); return midpoint after 40 halvings. Require distinct ordered negative levels, not exactly two negative states.

For each box and rank, the two successive raw mesh changes must be nonzero, same sign, coarse/fine ratio in \([3,5]\). For each rank the finest raw change on doubling \(L\) must be below \(10^{-9}\) reduced Hartree. Save all levels. At \(L=96\) return \((4\lambda_{1/128}-\lambda_{1/64})/3\) for each rank. Require each within \(5\times10^{-9}\) reduced Hartree of \(-1/(2k^2)\) **and** the interval within **10 MHz** of exact reduced-mass frequency. Require each scalar output within **2 Hz** of its own exact-rational oracle. Undefined checks fail closed; no grid substitutions.

**Use gate.** Set \(\epsilon=10^9\) Hz. For exact model frequency \(f\) in the table use
\[
U=2\left[10\ {\rm Hz}+\sum_{x\ {\rm allowed}}|\partial_x f|u(x)\right]+|\nu_{\rm out}-f|.
\]
Use exact printed inputs for the oracle and exact binary output for its discrepancy; round bounds outward. The sum conservatively bounds first-order standard uncertainty of the difference without assuming independent CODATA inputs or an independent A6. The last term bounds numerical deviation once; do not correct the output. Relativity, omitted recoil, radiative and proton-structure effects are model omissions, **not** numerical uncertainty. No higher-order variant in this freeze. Pass if \(|d|+U\le\epsilon\); miss if \(|d|-U>\epsilon\); otherwise unresolved, including unknown margin. No 10 Hz matching requirement.

**Execution and reporting.** Hash manifest, implementation, scorer and build settings before comparison. Run `python3 -B -m unittest discover -s nuclear/policy -v` and synthetic sign, kHz conversion and dummy-target agreement tests, including a failed second-level check that forbids model attribution. Wrong observable, units or unauthorized inputs: noncomparable. Failed fidelity: retain raw output comparison if defined, attribution false. No normalized route: abstain.

On **each of cake and tosh**, one CPU thread, no fast math or contraction: **30 s wall and \(10^9\) source gas per method per full evaluation**. Cold is fresh-process execution on-host excluding build/sync; five warm trials each repeat setup and all required grids without cached results. Time uninstrumented; meter matching execution separately under `working-decisions.md:44–49`, retaining primitive counts and including itemized problem-specific setup in the cap. External oracle/scorer separate. Log opaque calls, versions, dimensions, counts and time; unknown gas cannot pass a gas cap or support cost ranking. Overrun is a delivery failure, not a spectral miss. Missing host or pending meter evidence is unverified.

Retain every attempt, host/build, inputs, checks, raw comparison, attribution eligibility, caps, `dependency=target-adjusted` and `exposure=lookup/replay` for the three outputs. Report one shared observation, no blind credit. No new spectroscopy residual was computed.

VERDICT: REVISED
