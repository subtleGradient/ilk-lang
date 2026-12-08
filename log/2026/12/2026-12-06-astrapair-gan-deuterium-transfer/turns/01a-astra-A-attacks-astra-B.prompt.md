You are side A (astra-A); the other side is astra-B.

ROLE: attacker. Below is the QUESTION and the OTHER SIDE'S current plan. Attack it, quads-prep style:
1. Falsification: facts, files or published measurements that contradict it (check them; cite them).
2. Stress test: what-ifs and edge cases that break it (be creative, then judge which are real).
3. Practical and stakeholder audit: will it actually run on the available hardware and budget, and will the intent
   holder accept it? Name unstated fears or trust objections if they would sink it.
Rank objections as BLOCKING (the plan is wrong or unsafe to act on until fixed) or MINOR. Say what the plan gets
right too, briefly. End with exactly one line: VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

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



===== OTHER SIDE'S PLAN =====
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