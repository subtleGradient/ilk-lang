You are side A (astra-A); the other side is astra-B.

ROLE: synthesizer. Below is the QUESTION and both sides' final plans plus the last attacks. Write the
single plan both sides could act on: keep what survived attack, drop what did not, and where they still disagree,
choose with a reason and list the disagreement under a final heading "Open disagreements". The result must stand
alone as the deliverable. End with the line: VERDICT: SYNTHESIS

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): log/2026/12/2026-12-06-astrapair-gan-deuterium-transfer.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
# What target-excluded D transfer, if any, is feasible with the pinned inputs?

Use the seed's first milestone (`.tasks/task-nuclear-define-solved.md`): D
1S–2S and its isotope shift are **one** observation group. Decide and freeze a
small replay contract, including a reasoned abstention if there is no clean
route. Do not calculate a new residual. Known H and H–D results were already
read; the maximum possible label on existing data is retrospective, never blind.
This is not a request to discover every possible spectroscopy input in the world.

Prior: condition on measured H A6, predict D via a line ratio in which the common
Coulomb scale cancels exactly. Reduced mass alone misses omitted QED and finite
size; even a muonic radius reduction can reuse the electronic isotope shift.
At d2bda8d the written infinite-mass H energy is isotope invariant: contrast
its zero leading isotope difference with a genuine isotope-specific route; do
not invent one for upstream. Hard constraints: already-pinned published references
and exact uncertainties, single CPU, retain nulls and errors, no new mass/radius
fit or input edition selected because it improves agreement. Exclude D's line
and any radius extracted from it from solver input. Audit A5 ancestry of masses
including joint adjustments, not just their leading experimental determinations.

Read `nuclear/working-decisions.md`, `nuclear/data/refs.toml`, and
`nuclear/refs/codata22-hydrogen-theory.md`. Answer with precise input IDs
(or missing target-free determinations), permitted conditioning on A6, reference
for scoring and correlated uncertainty rule, numerical and use tolerances,
gas and wall caps, conventional and upstream verdict boundaries. Separate a
diagnostic exposed calculation from the clean registered transfer. Specify
exactly what missing evidence would reopen an abstention. Report no comparison.



===== CONTEXT FILE nuclear/working-decisions.md =====
# Working decisions — UNRATIFIED

These are the lane's provisional choices, not `tools/gan` final audits. The two
paired runs at `3c23185` ended during attacks. At the intent holder's request
Astra continued from those transcripts without a Fable reply.

## What we will claim

Source: `log/2026/12/2026-12-06-1520-gan-*/`, then Astra xhigh continuation
`ses_db2d82c39ffeYTZb4Q6L8zjdtZ`. Follow Astra on the **uncertainty of the
difference**, since testing a residual against a larger theory error would
otherwise reward less precise methods. Given a frozen use tolerance ε, signed
residual d, and margin U (twice the joint standard uncertainty of d plus
justified absolute bounds, without double counting), pass if |d|+U ≤ ε,
miss if |d|−U > ε, otherwise unresolved. Unknown U cannot certify a pass.

Keep derivation, same-model cross-check, target adjustment, exposure, accuracy,
and resource caps as separate fields for each case × method × attempt. A fit
can miss. A known-data replay can agree without predicting anything. For public
retrodiction audit all inputs, reductions, model and threshold selection;
reserve blind credit for external evidence that output preceded disclosure.
Register the contract and implementation before comparison, preserve failures,
and count shared target observations once. A git timestamp proves neither
ignorance nor independent data.

Do not resolve the proposed two- versus ten-group domain minimum by fiat:
say “passed on [enumerated cells, independent groups, precision and caps]”
and name missing or failed cells. No generic “solved” or predictive label.

H 1S–2S with CODATA-adjusted R∞ is a calibration replay. For D the isotope
shift and the sum of that shift with a measured H frequency do not supply two
tests. Even a muonic radius can depend on electronic spectroscopy through
the theory used to extract it. Trace each edition to observations before
claiming target exclusion. The public reduced-mass comparison is exposed.

## Meter calibration only

Source: `log/2026/12/2026-12-06-1522-gan-*/`, then Astra high continuation
`ses_db2d82c24ffe7sPp9Aux2HIht2`. Follow Astra's single finite-difference
ground-state workload rather than ranking three solvers: it exercises loops,
division, precision, a pivot guard and a missing-level branch on six known
inputs without requiring a physical measurement.

Count executed binary64 source additions, subtractions, products and comparisons
at 1 each, explicit FMA 2, divide/sqrt 4, exp/log/sin/cos/general real power
32. Store distinct primitive counts. Binary32 half price; ≤64-bit integer
data arithmetic/bit operations 1. Negation, abs, conversion, control, ordinary
memory, I/O and meter overhead omitted. Charge problem-specific setup/tables
separately; opaque library work has no exact total. No clock is converted to gas.
Store cold time and warm trials from unmetered execution. W0 is a retrospective
test of numerical accuracy and cost, **not** a ranking or physical prediction.
Cross-host parity and all proposed costs remain to be verified.



===== PLAN A (astra-A) =====
**Decision — register one open D cell, not a prediction.** With the pinned determinations I would authorize a reduced-mass **diagnostic**, but not certify its inputs as target-excluded. The cheapest first step is the mass-provenance check below. It stops the registered conventional run before either a QED implementation or a comparison is needed.

**Observable and data boundary.** Use the positive electronic hyperfine-centroid frequency \(\nu_X=[E_X(2S_{1/2})-E_X(1S_{1/2})]/h\). Condition once on \(H=\texttt{h.1s2s}=2\,466\,061\,413\,187\,035(10)\) Hz (Parthey 2011, A6). This supplies a measured normalization, not a successful prediction of H. Do not average in A7, import the H pilot’s adjusted \(cR_\infty\), or tune any coefficient on H or D. Reserve \(S=\texttt{hd.1s2s.shift}=670\,994\,334\,606(15)\) Hz (Parthey 2010, A5, **D minus H**) for the scorer alone. \(H+S\) is the derived D reference, not an independently measured second target. Use published standard uncertainties, not CODATA’s adjustment weight expansion of 1.7.

**Two conventional records.**

* **Exposed, executable diagnostic.** Use only A6 and the dimensionless `codata22.mp_me` \(p=1836.152673426(32)\), `codata22.md_me` \(m=3670.482967655(63)\) ([NIST, CODATA 2022](https://physics.nist.gov/cgi-bin/cuu/Value?mdsme); `refs.toml` lines 396–426). The point-nucleus Coulomb line is \((3/4)cR_\infty M/(1+M)\), \(M=m_N/m_e\). Cancel the common factor **symbolically**. Evaluate \(q=\nu_D/\nu_H-1=(m-p)/[p(m+1)]\), return \(\widehat S=Hq,\ \widehat\nu_D=H+\widehat S\). Do not recover the shift by subtracting rounded optical frequencies. This tests a genuine isotope-dependent term but omits differential relativistic recoil, radiative and nuclear-size/structure terms. Its arithmetic can be verified without claiming spectroscopic accuracy.
* **Clean registered transfer: abstain, `prediction=null`.** Trap ratios, bound-electron \(g\) measurements and HD⁺ spectroscopy help determine the masses; they are not the published mass-ratio outputs we actually have. [Mohr et al., arXiv:2409.03787v1](https://arxiv.org/html/2409.03787v1), Table XVII, puts \(A_r(e),A_r(p),A_r(d)\) in the H and D functions **in the A5 observational equation itself**; §XV.A describes the joint adjustment. Thus the ratio inputs have an A5 ancestry path, with no documented exact cancellation of its influence on \(q\). Small weight would not establish exclusion. Recombining `codata22.me_u`, `mp_u`, `md_u` from that adjustment is not a remedy. AME neutral atomic masses are not bare nucleus/electron ratios either. There is no pinned certified pair from a disjoint reduction. This already blocks even a clean *leading-order* conventional replay.

**Why adding radii does not rescue it.** Reject `codata22.rd`, `codata22.rp`, `codata22.rd2_rp2`, `hd.rd2_rp2.parthey2010` and `rd2_rp2.electronic` as target descendants. `mud.lamb` is a different measurement, but its conversion to a radius needs nuclear theory. There is a concrete counterexample to the independence note on `rd2_rp2.muonic`: the [Pachucki et al. review, arXiv:2212.13782v5](https://arxiv.org/html/2212.13782v5), μD two-photon-exchange section, takes a mean including the pionless-EFT result of [Lensky et al., arXiv:2206.14756v2](https://arxiv.org/abs/2206.14756v2), whose longitudinal coupling is extracted using the electronic H–D shift. That term enters the nuclear correction behind `mud.rd_pachucki2024`; CODATA Table XV uses the corresponding \(E_{\rm NS}(d)=1.7503(200)\) meV. Neither `codata22.rd_muonic_only` nor dropping just the A5 row from the final fit removes an upstream theory input. Do not transfer that finding indiscriminately to `mud.rd` (Pohl 2016, \(2.12562(78)\) fm): its older polarizability reduction requires its **own** ancestry check. No switching editions by agreement, and no new fit to `mup.lamb`/`mud.lamb`.

**Upstream record.** At `d2bda8d`, *Cheat Sheet – Condensed*, lines 4027–4039, \(E_n=-Z^2\alpha^2m_ec^2/(2n^2)\) has no isotope argument at fixed \(Z=1\). Applied identically it gives ratio one, leading shift zero **algebraically**. Record that literal implication separately from `isotope_specific_method=null`. Substituting reduced mass or borrowing the CODATA nuclear terms would be a new method, not an upstream derivation.

**Replay gates (proposed v1, fixed here).**

1. Freeze manifest, solver, separate checker and their hashes before opening any scoring payload. Pass only allowlisted numeric fields to the worker, not the TOML file with target-bearing notes. For the scalar diagnostic verify equal input masses give exactly zero shift; check shift within **0.01 Hz** and D line within **1 Hz** against exact rational evaluation of the same printed inputs. This is a numerical test, not a physical reference.
2. Freeze **10 kHz absolute** as the use tolerance for locating the isotope-shifted centroid, not a claim of measurement-resolution accuracy. In any eligible later replay score once on \(d=Hq-S\); the D-line residual is identically the same. For \(x=(H,\theta,S)\), use \(J=(q,H\nabla_\theta q,-1)\), \(u_d^2=J\Sigma_xJ^\mathsf T\), validating linearization or bounding its remainder. This retains mass, anchor, reference and theory correlations; A6’s coefficient is \(q\), not two independent optical-line errors. For full QED include correlated *prior* level errors B1,B2,B17,B18 (CODATA Tables XII–XIII), not fitted offsets or independent level quadratures. Do not use full-QED prior errors as a bound on physics omitted from Coulomb theory. Bound unknown covariance conservatively or mark unresolved. With \(U=2u_d+\) justified nonduplicated absolute bounds (including numerical error), pass if \(|d|+U\le10\) kHz, miss if \(|d|-U>10\) kHz, otherwise unresolved. No scoring the clean null.
3. Single CPU/core on `tosh`, no accelerator, network or fitting. Per scalar solver attempt cap **1,000 source gas**, **1 s cold** and **1 s each of five warm invocations**, per `working-decisions.md` weights. Count setup separately and include problem-specific arithmetic in the cap; independent rational checker outside solver gas, **5 s** checker wall cap. Log primitive counts, actual times, host/build, all nulls, exceptions, timeouts and overages. These are budgets, not measurements.

**Reopening condition.** For the mass-only method require published \(m_p/m_e,m_d/m_e\) or an equivalent published combination fixing \(q\), with exact quoted uncertainties, reduction lineage excluding the D target group at every stage, and covariance or defensible bounds. For a precision transfer additionally require audited target-free size and nuclear-structure determinations, other constants and conversion scales entering the dimensionless corrections, and a checked isotope-specific correction budget including any omitted terms. For upstream require a cited frozen isotope-dependent energy law, its inputs and state-to-line map. A new determination means a new registered version, not replacement of a failed row. Even a later pass on this group would be **retrospective, conditional on A6**, never blind or evidence for two wins. No comparison was run.

VERDICT: PROPOSAL


===== PLAN B (astra-B) =====
**Decision — register an abstention for the physical transfer.** With the pinned inputs I would authorize a reduced-mass diagnostic and an upstream null control, but not a target-excluded numerical prediction of the D centroid. The first blocker is the provenance of the mass ratios, before any choice of radius. This is a finding about these inputs, not about the feasibility of isotope spectroscopy.

**One observation group, `D-1S2S | H-A6`.** Use the positive \(2S_{1/2}-1S_{1/2}\) hyperfine-centroid interval in Hz. Condition once on \(H=\)`ref.h.1s2s`, \(2\,466\,061\,413\,187\,035(10)\) Hz (Parthey 2011, CODATA A6); this sets the frequency scale, not a success on H. No A7 average. The scorer alone receives \(S=\)`ref.hd.1s2s.shift`, \(670\,994\,334\,606(15)\) Hz, **D minus H** (Parthey 2010, A5). \(H+S\) is a derived reference, not a separately measured absolute D line. Score the shift once. Use the published standard uncertainties, not CODATA's 1.7 expansion for its global adjustment.

**Executable diagnostic, not the clean transfer.** Let \(P=m_p/m_e,\ Q=m_d/m_e\) be bare-nucleus ratios. In the two-body point-Coulomb model the common factor \((3/4)cR_\infty\) cancels *before* numerical evaluation. With \(R=\mu_D/\mu_H\), compute
\[
t=R-1=\frac{Q-P}{P(Q+1)},\qquad \widehat S=Ht,\qquad \widehat D=H+\widehat S .
\]
This form avoids subtracting two optical frequencies. The only diagnostic inputs besides A6 are `ref.codata22.mp_me` \(=1836.152673426(32)\) and `ref.codata22.md_me` \(=3670.482967655(63)\), dimensionless, from `nuclear/data/refs.toml`. No Hartree, radius, empirical shift correction or fitted scale. Label it **exposed, leading-order, adjusted inputs** even if the arithmetic is perfect.

**Why the clean allowlist stops at A6.**

* CODATA 2022 ([Mohr et al., arXiv:2409.03787v1](https://arxiv.org/abs/2409.03787v1), Tables XI, XVII, XXV and §XV.A) does not supply those two entries as standalone trap determinations. Traps, bound-electron \(g\) measurements and molecular HD⁺ spectroscopy constrain the masses; **the A5 observational equation in the same least-squares adjustment also contains \(A_r(e), A_r(p), A_r(d)\)** through the level functions. The two recommended ratios are functions of those adjusted quantities. Neither an A5-excluded solution for the pair nor proof of exactly zero target influence on \(t\) is pinned. I do not infer an influence magnitude from that dependency path. Recombining `me_u`, `mp_u`, `md_u` does not sever it. Neutral AME atomic masses are not the two nucleus/electron ratios either.
* A6 normalization removes a common multiplicative scale, not isotope-dependent relativistic recoil, radiative terms, charge size or polarizability. In `nuclear/refs/codata22-hydrogen-theory.md` see Eqs. (30)–(32), (35), (50), (53)–(55). A higher-precision route needs corrections in consistent units: e.g., for lines \(K b_X+c_X\) with independently supplied additive Hz corrections, elimination of \(K\) gives \(R(H-c_H)+c_D\), not \(RH\). Audit any residual length or energy scales inside \(c_X\).
* Reject `codata22.rp`, `codata22.rd`, `codata22.rd2_rp2`, `hd.rd2_rp2.parthey2010`, `rd2_rp2.electronic` and `d.rstr`. Removing A5 at the *last* adjustment is not sufficient. In particular, `mud.lamb` is C3, a measured \(202.8785(34)\) meV; it is **not** a charge radius. [Pachucki et al., arXiv:2212.13782v5](https://arxiv.org/html/2212.13782v5), §V.1.2 Eq. (108), averages four two-photon-exchange determinations including Eq. (99). [Lensky et al., arXiv:2206.14756v2](https://arxiv.org/abs/2206.14756v2) explicitly use the H–D shift to determine the low-energy constant. That is a path from the target through the reduction into `mud.rd_pachucki2024` and `rd2_rp2.muonic`, notwithstanding the latter's independence note. The same theory enters C22's muonic treatment; `codata22.rd_muonic_only` is not a cure. The original `mud.rd` (Pohl 2016) has a different reduction: I have not established its complete ancestry and would neither attribute the later EFT fit to it nor select it as a fallback.

**Frozen checks.** For the scalar replay adopt an absolute **1 kHz use tolerance on the shift** (a kHz-resolution centroid-transfer use, not a claim of 15 Hz spectroscopy), and **1 Hz maximum numerical error** on each reported frequency against exact rational arithmetic on the printed diagnostic inputs. Test equal masses for exactly zero shift and a synthetic \(Q>P>0\) for positive shift; reject nonfinite or nonpositive inputs. Cap each production evaluation at 1,000 source gas including problem-specific setup under `nuclear/working-decisions.md`, one CPU thread, 2 s cold process wall time; record primitive counts, cold and five warm times separately. The exact-arithmetic checker is separate, 2 s wall cap, no claimed exact library gas. These are proposed limits, not measurements.

For any eligible scored replay use \(d=\widehat S-S=\widehat D-(H+S)\). Propagate \(u_d^2=J\Sigma J^\mathsf T\) for that *single difference*: the A6 derivative in the diagnostic is \(t\), not \(R\); the A5 derivative is \(-1\). Include mass-pair, measurement and theory correlations. Do not treat an unlisted A5–A6 correlation as proved zero; conservatively bound unknown covariance by Cauchy–Schwarz if marginal uncertainties suffice. For a full C22 level calculation propagate the **prior** B1,B2,B17,B18 block from Tables XII–XIII with the signed transition/ratio Jacobian, not four independent errors or fitted level offsets. Do not use that block as an allowance for physics deliberately omitted from the diagnostic. With \(U=2u_d+\) justified nonduplicated absolute bounds (including numerical error), pass if \(|d|+U\le1000\) Hz, miss if \(|d|-U>1000\) Hz, else unresolved; no pass with unknown margin or failed provenance, fidelity or cost gate.

**Cheapest first step and reopening evidence.** Make a solver-only input manifest with ID, edition, value, uncertainty, parents and inclusion decision. Test that its clean mass slots are empty and it cannot read A5 or derived D data. Preserve `null` outputs, exclusions, errors and cap failures. Reopen the leading-order transfer only for a *published* pair of target-free mass ratios or equivalent determinations, with uncertainties, reduction ancestry and covariance or conservative bound; no local refit. Reopen precision scoring only with an additional fixed correction prescription, target-free radii or equivalent structure inputs including reduction coefficients, audited auxiliary constants and a bounded remainder/uncertainty budget. Register source, manifest and checker before scoring; new evidence means a new version, not replacement by the edition closest to A5.

At `d2bda8d`, *Cheat Sheet - Condensed.tex*:4027–4039 uses \(m_e\), not \(\mu_X\). At equal \(Z\) its written leading difference is identically zero (\(R=1\)); retain that null separately from **no upstream isotope-specific route**. Only a cited upstream mass/structure-dependent line rule would reopen that cell. No borrowed conventional correction, blind credit, second observation group or comparison here.

VERDICT: PROPOSAL


===== LAST ATTACK ON A =====
**The abstention survives.** The decisive check is the A5 observational equation, not the list of leading mass experiments. In [Mohr et al., arXiv:2409.03787v1, Table XVII and §XV.A](https://arxiv.org/html/2409.03787v1), the functions for H and D in the A5 row contain the adjusted electron and respective nuclear masses (`nuclear/refs/codata22-hydrogen-theory.md:943–960,983–1006`). This establishes a path through the adjustment, **not** the numerical influence of A5 on either printed ratio. No pinned evidence shows that this path cancels in \((m-p)/[p(m+1)]\). Canceling the common Coulomb scale is correct but does not cancel that path. No sensitivity estimate or new fit is needed to withhold target-exclusion credit.

The upstream distinction also holds. At [d2bda8d, *Cheat Sheet – Condensed*, lines 4027–4039](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d83b861568d0b79c8ab5d3c7d25769c766/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4027-L4039), the energy contains \(P_cV_\tau=m_ec^2\), not an isotope-specific mass. Zero leading shift is a consequence of that written law; it is not a missing numerical result. The missing item is a law for the isotope dependence.

**MINOR — Make the reopening test harder to misapply.** “Dropped A5” and “excluded D 1S–2S” are different tests even apart from muonic theory. CODATA Table XI rows **A3 and A4** explicitly contain \(-\tfrac14\nu_D(1S\!-\!2S)\); `d.rstr` descends from the **earlier Huber measurement** of the same shift (`refs.toml:2764–2778`). Neither a leave-A5-out label nor a pre-Parthey date suffices. For the muonic path, [Pachucki et al. v5, §V.1](https://arxiv.org/html/2212.13782v5) actually takes the mean of four TPE estimates, and [Lensky et al. v2](https://arxiv.org/abs/2206.14756v2) explicitly identifies the isotope shift as input to its coupling. The objection to the independence note at `refs.toml:1018` is substantiated. Keep the two reductions distinct: Pachucki Table I prints \(E_{\rm QED}(d)=228.7740(3)\) meV; Mohr Table XV prints \(228.7440(3)\) meV. They share the quoted nuclear term, not every coefficient. This is a reason to retain edition IDs, not to choose between the radii.

**MINOR — Freeze the uncertainty fallback and the claim attached to 10 kHz.** “Bound unknown covariance conservatively or mark unresolved” still leaves a choice for a future scorer. Use the published joint covariance where documented; for blocks with unknown cross-correlations, sum their propagated standard uncertainties as an upper bound by Cauchy–Schwarz. If a necessary marginal uncertainty or model-error bound is itself unavailable, record `unresolved`. In particular, Table XIII lists \(r(A6,A7)\), not \(r(A5,A6)\); do not substitute it. The proposed A6 coefficient \(q\) is correct. Label 10 kHz a **proposed coarse-use requirement selected after exposure**, not a demonstrated user need or an independently selected threshold. The practical distinction matters: CODATA Eq. (55) alone gives a D transition contribution of \(21.78(1-1/8)\) kHz from two-photon polarizability. Its magnitude exceeds the proposed tolerance. That term is **not** a lower bound on the net error—other terms can cancel it—but it rules out treating omitted structure as negligible without a budget.

**MINOR — Distinguish a runnable specification from a receipt.** The scalar expression and two outputs take nine source gas before guards and setup; binary64 spacing at A6 is 0.5 Hz, so the 1 Hz absolute-line numerical check is sensible. `tools/README.md:9–15` identifies an adequate single-core host. I did not verify `tosh` availability or timing. Start the wall clock on the remote host, not before SSH and sync; retain timeouts. For the clean null, record gas and wall **not applicable**, not zero-cost passes. Keep the diagnostic tagged both *exposed* and *uses jointly adjusted inputs*: a successful rational check would certify only the implementation.

None of these issues changes what is safe to do now: register one open observation group, permit the isolated arithmetic diagnostic, and do not score the null. No target comparison was made.

VERDICT: NO-BLOCKING-OBJECTIONS


===== LAST ATTACK ON B =====
**The abstention survives.** The strongest objection to it is that the mass ratios come from trap and molecular measurements, not from the optical isotope shift. That identifies their principal constraints but does not establish target exclusion. In [CODATA 2022, arXiv:2409.03787v1, Table XVII](https://arxiv.org/html/2409.03787v1), A5 depends on both \(\Gamma_H\) and \(\Gamma_D\), which contain the adjusted electron and nuclear relative masses (`nuclear/refs/codata22-hydrogen-theory.md:947–960`). Neither `ref.codata22.mp_me` nor `ref.codata22.md_me` is identified as a separate target-free determination. This is enough to withhold clean credit; it is **not** evidence for a particular size of contamination. B gets that distinction right.

**MINOR — sharpen the reopening test to cover the line, not just A5.** A plausible future supplier could truthfully say “we dropped A5” while retaining A3 and A4. Each of those observations explicitly contains \(-\tfrac14\nu_D(1S\!-\!2S)\) (C22 Table XI; local transcription lines 855–857). Require that the published input pair’s ancestry exclude *observations containing the target interval*, not merely the A5 row and radii derived from that row. Apply the same rule inside reductions: [Lensky et al., v2, 16 Nov 2022](https://arxiv.org/abs/2206.14756v2) explicitly extract their low-energy constant using the H–D isotope shift. B is right not to clear a radius on the strength of the word “muonic.” This clarification doesn’t change today’s empty clean mass slots.

**MINOR — distinguish reopening a calculation from reopening a credible 1 kHz pass.** Even perfect new masses do nothing about the omitted terms. For scale, C22 Eq. (55) alone contributes \(+(7/8)\,21.78=19.0575\) kHz to the D interval, before other terms; that is neither a net correction nor a residual. Even *after* implementing the full central theory, the printed B1/B2/B17/B18 covariance gives about **0.343 kHz standard uncertainty** for weights \((+1,-1,-1,+1)\) in kHz units (Python quadratic-form check; unit line ratio for this budget illustration only). The real checker needs the actual signed Jacobian. Mass evidence can reopen the leading-order calculation. Audited corrections can reopen scoring. Neither should promise that the joint margin fits inside 1 kHz, and the threshold must not move if it does not.

**MINOR — test the solver boundary on the actual artifact.** `refs.toml:970` contains the derived absolute D frequency in free text. A CLI that parses the whole catalog and merely hides the A5 key from its arithmetic routine could pass a key-access test while still receiving the target. Export a small allowlisted value/unit/uncertainty file *before* starting the solver; keep the ancestry and exclusion ledger outside that process. A useful acceptance test is to remove the full catalog and scorer inputs from the solver’s runtime and require identical diagnostic output and an identical clean `null`. Keep that `null` distinct from the upstream **numeric zero**: the checked `Cheat Sheet - Condensed.tex:4027–4039` uses \(P_cV_\tau=m_ec^2\) with no isotope argument in the line rule.

I see no hardware blocker for the proposed scalar diagnostic: binary64 spacing at A6 is 0.5 Hz, so the 1 Hz implementation check is meaningful, and the stable shift formula avoids optical-frequency subtraction. I did not measure the cold wall time or certify the gas count. The stakeholder risk is reporting an arithmetic check as the D milestone; B’s separation of diagnostic, upstream control, and absent clean result prevents that. A6 is conditioning, A5 is the sole scoring reference, and nothing here warrants a physical comparison.

VERDICT: NO-BLOCKING-OBJECTIONS