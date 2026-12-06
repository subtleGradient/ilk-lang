You are side B (astra-B); the other side is astra-A.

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