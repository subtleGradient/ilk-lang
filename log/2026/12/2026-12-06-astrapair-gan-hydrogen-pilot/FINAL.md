# GAN result: Freeze a fair first hydrogen line replay before the lane runs the comparison

Sides: A = openai/gpt-6.2-astra, B = openai/gpt-6.2-astra (effort high). Rounds: 2; plans converged; final audit by astra-B: no blocking objections.

# Freeze contract: `H-A6-replay-v1`

**Decision:** Compare three implementations on **one public ¹H observation**. First test whether each implementation computes its stated model; only then ask how closely its output locates the measured line. Label every use verdict **“public replay; pilot-selected 1 GHz budget.”** The target and an approximate discrepancy were already known (`nuclear/upstream/changes-cb149d3-to-d2bda8d.md:273–278`). The budget is not an instrument requirement. No new spectroscopy residual was calculated for this freeze.

### Observation and inputs

Use isolated neutral ¹H at rest, zero external field, \(Z=1\). The observable is the positive ordinary frequency \((E_{2S_{1/2}}-E_{1S_{1/2}})/h\), with each level averaged over its hyperfine components using normalized \(2F+1\) weights. Do not use a component, angular frequency, or single probe-photon frequency.

Only the scorer reads `[ref.h.1s2s]`, `nuclear/data/refs.toml:924–938`: **2 466 061 413 187 035 Hz**, standard uncertainty **10 Hz**. [Parthey et al., 15 July 2011, arXiv:1107.3101v1](https://arxiv.org/abs/1107.3101v1), PRL **107**, 203001, explicitly report the centroid, with the probe linked by frequency comb to a Cs fountain. CODATA 2022 Table XI A6 is the same observation: **2 466 061 413 187.035(10) kHz**; multiply both value and uncertainty by exactly 1000 (`nuclear/refs/codata22-hydrogen-theory.md:851–859`). No A7 averaging or isotope transfer.

Allow only these printed CODATA 2022 rows; archive their full dependency lists:

- [`ref.codata22.cRinf`](https://physics.nist.gov/cgi-bin/cuu/Value?rydchz), `refs.toml:124–138`: \(K=cR_\infty=3.2898419602500(36)\times10^{15}\) Hz. SI \(c\) is exact; adjusted \(R_\infty\) uses electronic H/D spectroscopy **including A6**, muonic H/D Lamb shifts, bound-state theory and other adjusted constants.
- [`ref.codata22.mp_me`](https://physics.nist.gov/cgi-bin/cuu/Value?mpsme), lines 396–410, **finite-mass methods only**: \(M=m_p/m_e=1836.152673426(32)\), \(q=M/(M+1)\). Use the bare proton. Dependencies include trap ratios, spin-precession/cyclotron ratios and bound-electron \(g\)-factor theory, binding energies, and HD⁺ spectroscopy/theory.

### Methods and attribution

| Record | Frozen calculation |
|---|---|
| **C — analytic, reduced mass** | Nonrelativistic point Coulomb: \(E_n/h=-Kq/n^2\). Return \(3Kq/4\) Hz. |
| **F — radial, reduced mass** | Independently compute two dimensionless S eigenvalues in reduced Hartrees. Return \(2Kq(\hat e_2-\hat e_1)\) Hz. No analytic level substitution. |
| **U — upstream, infinite mass** | Return \(3K/4\) Hz using \(\alpha^2m_ec^2/h=2K\). This is an externally normalized evaluation of the upstream equation, not a derivation of \(K\). **No \(q\).** |
| **Historical abstention** | `cb149d3ba7d35b41749ba769be4ae56bf76b13db`: `output=null`, no normalized absolute-frequency route identified. The proportionalities and conditional pressure theorem are documented in `nuclear/upstream/inventory-cb149d3.md:38–46`. Neither a miss nor the U implementation. |

For U, pin [`Continuum Mechanics/Cheat Sheet - Condensed.tex`, d2bda8d83b861568d0b79c8ab5d3c7d25769c766](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d83b861568d0b79c8ab5d3c7d25769c766/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4027-L4039). Line 4028 assumes \(v_1=Z\alpha c,\ m_ev_nr_n=n\hbar,\ m_ev_n^2r_n=Z\alpha\hbar c,\ P_cV_\tau=m_ec^2\). Line 4030 gives \(v_n=Z\alpha c/n,\ r_n=n^2a_0/Z,\ E_n=-Z^2\alpha^2P_cV_\tau/(2n^2)\). Lines 4036–4039 give the H excitation directly: \(\Delta E=(3/4-3/8)\alpha^2P_cV_\tau\); divide joules by \(h\) for Hz. Do not use the rounded joule illustration or line 4031’s ground-state binding formula.

### Numerical fidelity — without A6

Use strict binary64, round-to-nearest, no fast math or contraction. For F solve \(-u''/2-u/x=eu\), \(u=rR\), in reduced Bohr lengths, with \(u(0)=u(L)=0\). Run \(L=48\) at \(s=1/32,1/64,1/128\), then \(L=64\) at \(s=1/128\). For \(1\le i<L/s\), set \(D_i=s^{-2}-1/(is)\), off-diagonal \(b=-1/(2s^2)\).

Count negative pivots at \(t\): \(P_1=D_1-t,\ P_i=D_i-t-b^2/P_{i-1}\). Reject nonfinite arithmetic; replace \(|P_i|<10^{-100}\) by \(-10^{-100}\) before counting and reuse; log hits. Require counts 0 and 2 at \([-1,-1/16]\). Bisect separately for ranks \(n=1,2\), moving the lower endpoint iff count \(<n\). After 38 halvings require endpoint counts \(n-1,n\); return midpoint.

For **each rank**, successive raw mesh changes at \(L=48\) must be nonzero, like-signed, coarse/fine ratio in \([3,5]\); finest-grid box change must be \(\le10^{-9}\) reduced Hartree. Return \(\hat e_n=(4e_{\rm fine}-e_{\rm middle})/3\) at \(L=48\). Require ordered negative levels, each extrapolate within \(10^{-8}\) reduced Hartree of \(-1/(2n^2)\), and F’s frequency within **10 MHz** of \(3Kq/4\). Separately require F’s serialized frequency within **4 Hz** of exact conversion of its *serialized extrapolates*. For C and U require **4 Hz** against their own exact formulas. Use rational printed inputs and lossless output bits. Undefined checks fail; no mesh retries.

### Spectroscopy and delivery decisions

For returned frequency \(p\), retain **signed** \(d=p-\nu_{\rm A6}\). Let \(S=3Kq/4\) for C/F or \(3K/4\) for U. Record \(B=|p-S|\) separately and use
\[
U_d=B+2\left[10\ {\rm Hz}+\sum_x|\partial_x S|u_x\right]
\]
over that model’s allowed inputs. This bounds first-order uncertainty without assuming independent adjusted inputs or an independent A6; \(B\) counts numerical discrepancy once, without correcting \(p\). Relativity, higher recoil, radiative and proton-structure effects, and U’s omitted leading finite-mass effect are **missing physics**, not integration uncertainty. No higher-order variant in v1.

With \(\epsilon=10^9\) Hz, pass if \(|d|+U_d\le\epsilon\); miss if \(|d|-U_d>\epsilon\); otherwise unresolved, including unknown margin. Use exact rational Hz; for `nuclear/policy/score.py` scale all four quantities to common-denominator integer counts. Wrong observable, units or unauthorized inputs: noncomparable. Failed fidelity: preserve the raw difference if meaningful, **no model-attributed verdict**. Test both decision boundaries, kHz conversion, reversed gap, dropped \(q\), half-frequency and failed second rank on synthetic data before joining A6.

Hash contract, inputs, source, checker, runner and flags before comparison. After the `task-nuclear-ilk-gas` blocker clears, run on **cake and tosh**, one CPU thread: **10 s wall and \(5\times10^7\) source gas per method per full evaluation**, including setup and every required grid. Time one fresh-process cold and five warm full recomputations without cached solutions; each must meet the cap. Exclude build, sync and external checker. Meter separately under `nuclear/working-decisions.md:44–51`; retain setup/kernel primitive counts and require identical timed/metered output bits. Log opaque computational calls, dimensions, versions, counts and time: unknown gas cannot pass or support ranking. Overrun is a delivery failure, not a spectral miss.

Fetch unique attempt receipts with `tools/ilk-remote --fetch PATH HOST -- CMD`; verify receipt identity and hashes locally. Retain all attempts, brackets, levels, outputs, checks, bounds, host/build, times and counts. Missing host or receipt means unverified. Neither host was benchmarked here. Report derivation, fidelity, accuracy, delivery, `dependency=target-adjusted` and `exposure=lookup/replay` separately under **one observation**.

### Open disagreements

- Use the shared \(K\) scale rather than separately rounded SI factors for U: identical physical equation, fewer inputs, explicit exposure.
- Use the four-grid workload and tighter delivery caps rather than six grids and looser caps: it tests mesh and box changes for both ranks at lower cost. Feasibility remains to be measured, not presumed.
- Preserve raw output agreement after a fidelity failure, but withhold model attribution: a wrong implementation can agree with a measurement.

VERDICT: SYNTHESIS
