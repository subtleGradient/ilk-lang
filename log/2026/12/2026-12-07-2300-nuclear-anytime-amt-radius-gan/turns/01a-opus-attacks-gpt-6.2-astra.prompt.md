You are side B (opus); the other side is gpt-6.2-astra.

ROLE: attacker. Below is the QUESTION and the OTHER SIDE'S current plan. Attack it, quads-prep style:
1. Falsification: facts, files or published measurements that contradict it (check them; cite them).
2. Stress test: what-ifs and edge cases that break it (be creative, then judge which are real).
3. Practical and stakeholder audit: will it actually run on the available hardware and budget, and will the intent
   holder accept it? Name unstated fears or trust objections if they would sink it.
Rank objections as BLOCKING (the plan is wrong or unsafe to act on until fixed) or MINOR. Say what the plan gets
right too, briefly. End with exactly one line: VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): /tmp/opencode/nuclear-anytime-amt-radius-gan.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
User correction: a contribution to Binyamin is the point. Design an anytime nuclear charge-radius solver grounded directly in his asymmetric-tensor M05 and/or M04 equations. Compare fast operator evaluation, approximations to projection, amortized configuration inference, physics-informed denoising. What can be demonstrated on CPU/GPU tonight with known exposed configurations; which assumptions make an extrapolation ours, not his? Specify separate fidelity to upstream and physical accuracy tests. Empirical radius predictors only comparators; no other observables or weapons applications. Do not read experimental labels or protected forecast targets/lockboxes. Propose a useful reproducible handoff for the author.


===== OTHER SIDE'S PLAN =====
**Build a radius-only path for Binyamin’s M05 Stage 2, with his full kernel as the reference.** The useful first API is `radius(configuration, budget)`, not `radius(Z,N)`. Given an exposed configuration, it should return a charge radius in fm, the projection actually completed, and what remains unchecked. Given only an isotope outside the supported configuration set, it should return `configuration required`. That distinction lets Binyamin use the contribution on his next configuration without endorsing our rule for inventing one.

### What to compute

Pin upstream `03af72a` using the SHA-checked loader in [`m05core.py`](proto/m05core.ilk/m05core.py). For the equal-width, pure-alpha configurations only, retain Binyamin’s `prep_su4_cfg`, embedded bank, \(b=1.43\) fm and finite-charge constants. Specialize [`su4_proj_alphasq`](repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_05_supernucleon_periodic_ladder.py), lines 719–744, 765–773 and 920–926. For each retained rotation/parity representative, let \(B\) be the raw packet overlap, \(s_i\) the singular values of its orthonormal-orbital transform, \(G\) the source’s back-transformed inverse transpose, and \(m_{ik}\) the bra/rotated-ket midpoint. Accumulate
\[
 d=w_{\rm rep}(\prod_i s_i)^4,\quad
 N\mathrel{+}=d,\quad
 R\mathrel{+}=d\left[\frac{\sum_{ik}G_{ik}B_{ik}(|m_{ik}|^2+3b^2/2)}{n_\alpha}
                    -\frac{3b^2}{2(4n_\alpha)}\right].
\]
For a single configuration, return \(\sqrt{R/N+\lambda(R2\_EP+RE2\_N)}\), with \(\bar\Sigma=(cfg[11]+cfg[12])/2\) and \(\lambda=[1-{\tt ETA\_CAV\_PKT}\bar\Sigma/(1+\bar\Sigma)]^{-1/2}\). This retains exchange, CM subtraction and the upstream charge dressing. **No Hamiltonian contractions are needed once the state is supplied.** They *are* needed to choose a variational winner or determine mixing coefficients. In optional two-configuration GCM, use the upstream norm truncation and LOCV4 ground vector, \(c^TRc\), and the original winner’s dressing as in lines 1190–1212; do not average the two radii.

### An anytime experiment that can fail tonight

1. **Cheapest first step: one CPU fixture.** Use `m05core.setup()` and `case("16O@6")`: tetrahedron, scale 1.60 fm. Call the unmodified reference directly, retain only \(N,R\), representative count and derived radius. Repeat for `20Ne@6` (architecture **index 1**, scale 1.70; do not infer the winner from a comment). Compare a NumPy radius-only implementation before writing device code. Preserve the singular-value and relative-weight screens, seven-decimal representative keys and summed weights. Chunking requires a **grid-wide** maximum weight and deduplication, not independent per-chunk cutoffs. Gate: identical representative counts, same-host relative errors below \(10^{-9}\) in nonzero \(N,R\), radius difference below \(10^{-8}\) fm. Expand to `golden_cases()` including the two off-diagonal pairs; test the pair kernels, not a square root of an off-diagonal ratio.

2. **Approximate the projection, not the charge law.** First emit identity-orientation radius labelled *unprojected preview*. Next do a complete coarse parity/Euler grid, then the source’s finalist grid (e.g. \(6,5,6\) for Ne), then higher orders through 48 if budget permits. Checkpoint only completed grids; on timeout return the last complete answer. Cache configuration preparation and identical rotations, not whole-grid results masquerading as fresh computation. Radius need not approach its limit monotonically. For a provisional “stable to 0.001 fm” flag, require two successive changes and an independently reoriented high-order check below that threshold. Test the flag against withheld finer-grid calculations; one false stable case withdraws it. The flag is a numerical diagnostic, not a rigorous bound or a physical uncertainty. Same-grid replay and agreement with a finer integral are different tests.

3. **Benchmark against the fast CPU code, not just Python.** The [existing benchmark](nuclear/theory/results/m05-fast-kernel.md) already reports all nine exposed winners at Euler order 48 in 9.44 s on cake and 37.1 s on tosh with the compiled **full** projection, excluding setup. Those are prior measurements, not tonight’s results. Start on cake CPU. On tosh GPU, try a batched overlap/midpoint and contraction kernel across rotations and configurations; initially keep sensitive screening, representative selection and final reduction in host FP64. Verify actual device execution and log transfers. Compare with CPU-only specialization at batch one and all nine, with identical grids, cold setup, warm median and slowest of five runs, peak memory, and time to first radius. Keep GPU optional unless it passes fidelity and improves end-to-end time at a stated batch size. A CPU win or GPU precision failure is a useful result. No need to occupy gold.

4. **Compare learned approaches only where there is a decision to learn.** For amortized inference, a small ranker could propose topology and scale from upstream candidate descriptors and coarse kernel traces. Train only on solver-generated choices; hold out entire core/architecture families, not neighbouring scales. Rerank proposals with Binyamin’s full LOCV4 objective; compare winning-state recall, radius deviation and total time against exhaustive enumeration and the existing coarse qualifier. Nine exposed winners support a pilot, not a chart-wide inference claim. For physics-informed denoising, try predicting the *coarse-to-fine numerical correction* on synthetic rotations/scales, enforcing rigid-motion and identical-packet permutation invariance. Compare against simply buying one more quadrature grid at equal latency. Do not train on experimental residuals, smooth away real isotope structure, or call the denoised output projected. Drop either method if no held-family advantage. Neither is needed for the first deliverable.

**Where upstream ends.** Fixed configuration replay is his equation conditional on his inputs. A denser grid changes numerical resolution; changing the shape dictionary, scale prior, widths, channel selection or extrapolation to neutron-rich systems changes the state prescription. Those are ours unless he specifies them. For a light non-alpha extension, use M04’s own `r2_ilam_cov` and `solve_hw_spectrum` with a supplied full-\(K\) basis: its charge term includes \(N_n/N_p\) and its dressing comes from the state’s \(I_\Lambda\). The [M04 compiled package](proto/m04core.ilk/README.md) already supports that operator. Do not splice its dressing into M05 or claim a radius without a state.

**Physical accuracy is a separate, deferred test.** Freeze configuration provenance, radii, abstentions, comparator versions and scoring rules before an independent custodian compares against authorized measurements. Report coverage, signed bias, MAE and worst absolute radius error in fm on identical supported cases, separating exposed replay from genuinely new author-supplied configurations. An empirical radius predictor is a comparator only. No physical pass tonight. The upstream source interleaves comparison literals with configuration code; treat those cases as exposed, use none of those literals as inputs or thresholds, and do not run the all-observable mains or open forecast/lockbox data.

**Handoff:** send a standalone `radius_only.py`, two label-free example configurations, a `--self-test` against the pinned Python function, and a JSONL accuracy-versus-time trace with revision/hash, compiler, device, grid, cutoffs, \(N,R,\lambda\), radius, timings and failures. Include the minimal command and two-row reproduction table directly in the author’s issue, not only a link. Ask him for one new configuration and his intended state-selection rule. That makes the next test a contribution he can run and dispute. I inspected source and recorded benchmark documentation; I did not execute a solver or verify new timings.

VERDICT: PROPOSAL