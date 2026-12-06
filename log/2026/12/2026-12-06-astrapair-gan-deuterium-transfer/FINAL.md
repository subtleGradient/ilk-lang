# GAN result: What target-excluded D transfer, if any, is feasible with the pinned inputs?

Sides: A = openai/gpt-6.2-astra, B = openai/gpt-6.2-astra (effort high). Rounds: 1; plans converged; final audit by astra-B: no blocking objections.

**Decision: leave the D 1S–2S transfer open.** A6 can set the frequency scale, but the pinned inputs do not establish a target-free isotope factor. Register `clean_prediction=null`, with reason `no certified target-free mass combination`. Permit the conventional reduced-mass calculation as an exposed arithmetic diagnostic. Keep the upstream zero leading shift as a separate algebraic control. Neither is a physical pass or miss.

### One observation group: D 1S–2S conditional on H A6

Use the positive electronic hyperfine-centroid interval \(\nu_X=[E_X(2S_{1/2})-E_X(1S_{1/2})]/h\). Freeze these roles from `nuclear/data/refs.toml`; parentheses denote published standard uncertainty in the last digits.

| Role | Input ID and edition | Value |
|---|---|---:|
| Measured normalization \(H\) | `ref.h.1s2s`, Parthey 2011, A6 | \(2\,466\,061\,413\,187\,035(10)\) Hz |
| Scorer only: \(S=\nu_D-\nu_H\) | `ref.hd.1s2s.shift`, Parthey 2010, A5 | \(670\,994\,334\,606(15)\) Hz |
| Diagnostic only: \(P=m_p/m_e\) | `ref.codata22.mp_me`, CODATA 2022 | \(1836.152673426(32)\) |
| Diagnostic only: \(Q=m_d/m_e\) | `ref.codata22.md_me`, CODATA 2022 | \(3670.482967655(63)\) |

Condition once on A6; do not average in A7, import adjusted \(R_\infty\), or fit a coefficient. \(H+S\) is the derived D reference, not a second measurement. Use the published uncertainties, not the 1.7 weight expansion used in the CODATA adjustment. Any eventual score on these known data is **retrospective and conditional on A6**, never blind.

### What each method supplies

**Conventional diagnostic.** The point-Coulomb line for bare nucleus/electron mass ratio \(M\) is \((3/4)cR_\infty M/(M+1)\). Cancel the common scale symbolically and evaluate
\[
q=\frac{\nu_D}{\nu_H}-1=\frac{Q-P}{P(Q+1)},\qquad
\widehat S=Hq,\qquad \widehat\nu_D=H+\widehat S .
\]
This is a genuine isotope-dependent term. Compute the shift directly, not by subtracting rounded optical frequencies. Its implementation can be checked; it omits differential relativistic recoil, radiative and nuclear-size/structure contributions.

**Clean conventional transfer.** Stop at mass provenance. Trap frequency ratios, bound-electron \(g\) measurements and HD⁺ spectroscopy constrain the masses, but the pinned ratios are **outputs of a joint adjustment**, not standalone determinations from those experiments. In [Mohr et al., arXiv:2409.03787v1, Table XVII and §XV.A](https://arxiv.org/html/2409.03787v1), the A5 equation itself contains \(A_r(e),A_r(p),A_r(d)\) through its H and D level functions (`nuclear/refs/codata22-hydrogen-theory.md:943–960`). This establishes a dependency path, not its magnitude. No pinned evidence proves exact cancellation in \(q\). Recombining `ref.codata22.me_u`, `mp_u`, and `md_u` from the same adjustment cannot establish independence; neutral atomic masses are not bare-nucleus/electron ratios.

Radii do not repair this gap. Exclude `ref.codata22.{rp,rd,rd2_rp2}`, `ref.hd.rd2_rp2.parthey2010`, `ref.rd2_rp2.electronic`, and `ref.d.rstr`; the last uses an earlier measurement of the same shift. `ref.mud.lamb` is a measured muonic interval, not a radius. The reduction in [Pachucki et al., arXiv:2212.13782v5, §V.1.2, Eq. (108)](https://arxiv.org/html/2212.13782v5) averages four two-photon-exchange determinations, including one whose coupling [Lensky et al., v2 (2022)](https://arxiv.org/abs/2206.14756v2) extract using the electronic H–D shift. That path excludes `ref.mud.rd_pachucki2024` and `ref.rd2_rp2.muonic` despite the latter’s catalog note. CODATA uses the corresponding nuclear term; `ref.codata22.rd_muonic_only` does not remove it. The original `ref.mud.rd` (Pohl 2016) has a different, not fully audited reduction: neither attribute the later fit to it nor approve it as a fallback.

**Upstream.** At `d2bda8d`, *Cheat Sheet - Condensed.tex*:4027–4039 gives \(E_n=-Z^2\alpha^2P_cV_\tau/(2n^2)\), with \(P_cV_\tau=m_ec^2\). At fixed \(Z=1\) the written line has no isotope argument: its ratio is one and its leading shift is **zero**, not unknown. Record `leading_shift=0 Hz` separately from `isotope_specific_method=null`. Substituting reduced mass would change the method.

### Replay and scoring gates

1. **Isolate inputs.** Before any comparison, register hashes of the implementation, checker, manifest and ancestry ledger. Export only allowlisted IDs, decimal values, units and uncertainties to the solver. Keep the full catalog outside its runtime: line 970 contains the derived D frequency in free text. Require identical diagnostic output and clean null with the catalog and scorer payload absent. No network, fitting or edition selection by agreement.
2. **Check arithmetic and cost.** Reject nonpositive or nonfinite inputs. Equal masses must give exactly zero shift; synthetic \(Q>P>0\) must give positive shift. Against exact rational arithmetic on the printed inputs require absolute errors ≤0.01 Hz on \(\widehat S\) and ≤1 Hz on \(\widehat\nu_D\). On one CPU core/thread of `tosh`, cap each scalar evaluation at **1,000 source gas** under `nuclear/working-decisions.md`, counting problem-specific setup separately but inside the cap. Record primitive counts and unmetered wall times: **2 s cold and 2 s each of five warm invocations**, timed on host, excluding SSH/sync. Independent rational checker: **5 s**, no exact library-gas claim. These are ceilings, not receipts. Retain host/build, nulls, exceptions, timeouts and overages. Clean-null solver cost is **not applicable**, not a zero-cost pass.
3. **Score only an eligible physical replay.** Freeze the shift use tolerance at **1,000 Hz absolute**. Score once on \(d=\widehat S-S=\widehat\nu_D-(H+S)\). Propagate the uncertainty of **that difference**: for \(Hq(\theta)-S\), \(J=(q,H\nabla q,-1)\), \(u_d^2=J\Sigma J^\mathsf T\). Use the actual Jacobian for a corrected law. Include documented mass, theory and measurement covariances; for unknown cross-block correlations sum propagated block standard uncertainties as an upper bound. Do not substitute the A6–A7 correlation for A5–A6. For full CODATA theory propagate the **prior** B1,B2,B17,B18 level-error block (Tables XII–XIII), not fitted offsets or four independent errors. It does not bound omitted Coulomb-model physics. With \(U=2u_d+\) justified, nonduplicated absolute bounds including numerical and linearization error, pass if \(|d|+U\le1000\) Hz, miss if \(|d|-U>1000\) Hz, otherwise unresolved. Missing necessary uncertainties or remainder bounds preclude certification. Keep physical accuracy, provenance, numerical checks and cost as separate fields; do not score the null.

**Reopening evidence.** A published mass pair or equivalent combination fixing \(q\), with exact uncertainties, covariance or a conservative bound, and reduction ancestry excluding the target group reopens the *leading calculation only*. Check every parent: even a leave-A5-out adjustment can retain A3/A4, each containing \(-\nu_D(1S–2S)/4\) (Table XI). Precision scoring additionally requires an isotope-specific correction prescription, audited target-free radii or equivalent structure inputs, auxiliary scales, and a bounded remainder. If corrections \(c_X\) are additive in Hz, transfer as \((1+q)(H-c_H)+c_D\), not \((1+q)H\). Upstream requires its own cited isotope-dependent energy law, inputs and state-to-line map. Register new evidence as a new version; retain this abstention.

### Open disagreements

The proposed use thresholds were 1 and 10 kHz. Freeze **1 kHz** to test a kHz-resolution transfer rather than a coarser line-location claim; neither threshold is an independently established user need, and both were proposed after exposure. Use the tighter shift arithmetic check because the direct shift formula avoids optical-frequency subtraction, and the longer wall ceilings to separate startup overhead from scalar cost. Do not relax these choices after scoring. There is no disagreement on the abstention. No target comparison was run.

VERDICT: SYNTHESIS
