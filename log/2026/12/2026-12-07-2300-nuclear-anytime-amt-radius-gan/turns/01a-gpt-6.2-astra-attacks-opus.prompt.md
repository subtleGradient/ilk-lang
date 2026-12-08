You are side A (gpt-6.2-astra); the other side is opus.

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
I propose a fidelity-first anytime radius solver built on M05's projected kernel. Radius-only evaluation is the main speedup; a projection ladder supplies honest error bars. I do not propose a physical-accuracy claim for his equations tonight.

## What the radius is in his code (upstream `03af72a`)

- **M05**, `trefoil_05_…py`. `su4_proj_alphasq` accumulates the projected norm `n_acc` and the point radius squared `r_acc` (L920–925): one-body r² over the α-cluster orbitals, minus the Brink centre-of-mass term 1.5b²/(4N_α). `run_stage2_macro_cores` (L1210–1212) then forms r_E² = r_acc/n_acc + λ_m·(R2_EP + RE2_N), with λ_m = (1 − η·σ/(1+σ))^−½. Here σ is the mean pocket-stress eigenvalue of the **bra configuration only**, taken from `prep_su4_cfg` (L670–680). The neutron term is **not** weighted by N/Z.
- **M04**, `trefoil_04_…py`. `r2_ilam_cov` (L1589–1647) gives the exact two-body centre-of-mass-subtracted r_p² and I_Λ under Full-K projection. `solve_hw_spectrum` (L627–631) uses σ̄ = 2⟨I_Λ⟩/A from the **projected Hill–Wheeler state**, with an (N/Z)·RE2_N weight.
- **Structural fact.** In M05 the radius path needs only the norm overlaps (`b_raw`, `gp_e`, `m_ik`) plus σ from `prep_su4_cfg`. It does not touch the L877 hot spot, which costs 66–75% of the Python run on the heavier cores ([m05-fast-kernel](nuclear/theory/results/m05-fast-kernel.md)). The same report shows norm and r² agree across hosts to 4e-14. So the radius for a **fixed configuration** is cheap. The configuration **choice** is expensive and is the physics problem.
- **Scale selection.** M05 takes the argmin of E_LOCV4 over a hand-set three-point scale grid per core (L1134–1168). That grid sits on the same source line as the measured energy and radius (the `specs` tuples, L1135–1143). I did not record those values.
- **No interior minimum.** Our [anchor-Slater replay](nuclear/theory/results/anchor-slater.md) found that for 8 of 9 cores the energy keeps falling as the scale shrinks. That replay used an older pin (`01ada1f`, assigned 2.42 fm for ⁴⁰Ca; the `03af72a` grid is centred on 2.45). If that still holds at `03af72a`, the printed M05 radius is fixed by the lower edge of the hand-set grid. It would then be an input, not an output. **This needs checking tonight, and it matters more to Binyamin than any speedup.**

## Comparing the four approaches for radius (most useful first)

1. **Fast operator evaluation: adopt.** Add a radius-only cell to `proto/m05core.ilk` (a new column `rproj`). It returns (n_acc, r_acc, σ_m) without the Hamiltonian. The equivalent for M04 is `r2_ilam_cov` plus the norm, called from `m04core`. Expected cost per configuration: well under the 9.4 s it takes for all nine cores' full energies. That is an estimate until timed. Falsifier: if the radius-only path saves less than 5× over the full kernel at N = 48, drop it as a separate product.

2. **Approximations to projection: adopt as the anytime ladder.**
   - Tiers: (T0) intrinsic, identity rotation only; (T1) upstream's own O_h 48-element or C3 (3,3,3) qualifier grids (L700, L1129); (T2) upstream's (6,5,6)/(6,6,6); (T3) (16,16,16), then 32 and 48 as the reference.
   - Also try a Kamlah/Gaussian-overlap estimate from a few rotations near identity.
   - Falsifier: if T0 is already within 1e-3 fm of T3 on all exposed configurations, projection does not matter for radius. Report that and simplify.

3. **Physics-informed denoising: adopt, but only for quadrature noise.**
   - The 0⁺-projected r² must not depend on the configuration's global orientation. Evaluate each coarse tier on K random global rotations of the configuration. The spread gives an error bar with no labels involved.
   - Add Richardson extrapolation across grid sizes.
   - **Denoising against measured radii is empirical residual learning.** It is excluded from the AMT output and lives only in the comparator track.

4. **Amortized configuration inference: defer.** The radius kernel is already cheap. Amortization only pays for energy-driven searches: free α centres, or scale sweeps, where the free-centre search found ²⁰Ne 3.9 MeV lower ([free-alpha-shapes](nuclear/edge-cases/free-alpha-shapes.md)).
   - Stretch goal: an eigenvector-continuation or reduced-basis emulator (Frame et al., PRL 121, 032501, 2018) of (N, H, R) over a configuration family, trained only on kernel outputs.
   - Outside its training hull the emulator's output is labelled OURS.
   - With nine M05 cores, learning a map from (Z, N) to a configuration is just fitting, so reject it.

## Provenance labels (what makes an extrapolation ours)

Every emitted number carries one of three tags.

- **UPSTREAM-EXACT.** His equations, his configurations, his projection grid, his scale rule (argmin over his grid), his λ and neutron term.
- **UPSTREAM-CONVERGED.** The same equations and configuration, but a different projection grid or quadrature. This is our numerics: the gap loop showed the grid change from 4 to 32 moves results.
- **OURS.** Any of the following:
  - a configuration not built by `candidate_architectures` or M04 `main()`: N_α > 14, N ≠ Z, added valence nucleons, free centres;
  - any scale rule other than his grid argmin: extended grid, Slater calculator, Hill–Wheeler mixing over scale beyond his 0.94/1.06;
  - using M04's (N/Z)·RE2_N or its projected σ̄ inside M05, or the reverse;
  - adding Darwin–Foldy or spin–orbit charge terms;
  - emulator output;
  - any fitted parameter.

## What can be shown tonight (CPU on cake/tosh via `tools/ilk-remote`; GPU optional)

**Cheapest first step (about 1 hour):**
- Write a driver `nuclear/anytime/amt/rproj.py` that calls the radius-only slice. It must not edit `repos/`.
- Check it against the unmodified `su4_proj_alphasq` on the 20 existing `m05core` golden cases.
- Tolerance: |Δ(r_acc/n_acc)|/value ≤ 1e-12 on the same host.

**Then:**

1. **Ladder on the exposed configurations.** Use the nine M05 printed winners at their printed scales, plus the M04 `main()` blocks through `m04core`. Record r_E at each tier with its error bar and wall time, on one thread.
2. **Label-free calibration set.** Use 200 or more perturbed configurations: scale ±10% and random centre jitter, all tagged OURS but used only for numerics.
3. **Scale-sensitivity diagnostic.** For each core and architecture, compute E_LOCV4(sc) and r_E(sc) from 0.6× to 1.4× of his grid using the C kernel. Report whether his argmin sits on the grid boundary, and the slope dr_E/dsc.
4. **GPU, only if a CPU sweep exceeds 10 minutes.** Batch over (configurations × rotations) on tosh CUDA. The ⁵⁶Ni representatives at N = 48 fit easily.
   - Gold only through `tools/gold-slot`, for a demo.

**Custody.** The harness takes r_E from the `core_out` dict that `run_stage2_macro_cores` returns, or recomputes it. It **never parses the printout**, because each printed row also carries the measured radius.

## Fidelity tests (against upstream; no labels)

| ID | Test | Pass |
|---|---|---|
| F1 | Radius-only cell vs upstream `su4_proj_alphasq` (n_acc, r_acc) | ≤ 1e-12 rel same host; ≤ 1e-9 cross-host |
| F2 | M04 `re_lab` via `m04core` vs Python `solve_hw_spectrum`, all `main()` blocks | ≤ 1e-10 rel |
| F3 | UPSTREAM-EXACT r_E for the nine cores equals the value `core_out` returns (his rule, his grid) | ≤ 1e-12 fm |
| F4 | Anytime honesty: the 2σ bar at each tier covers \|r_tier − r_N=48\| | ≥ 95% of ≥ 200 configurations; any tier below 90% fails |
| F5 | Anytime monotonicity: error bar non-increasing with stage; every stage returns before its deadline | 100% |
| F6 | Bit-identical results across thread counts; cross-host values within F1 | as stated |

If F4 or F5 fails, that tier is withdrawn from the ladder.

## Physical-accuracy tests (separate track)

- **P0. The nine M05 cores and the M04 printed nuclei are exposed.** Their measured radii appear in upstream source next to hand-set scales. They are replay only: **zero credit, and we do not score them.**
- **P1. Only OURS-tagged extensions can be scored.**
  - Predictions are made from a Z,N-only coordinate list, frozen and hashed in a commit.
  - The integration lead then scores them on `dev.csv` nonnegative folds under [BENCHMARK.md](nuclear/anytime/BENCHMARK.md).
  - Comparators: the frozen strongest empirical model and the local residual comparator.
  - Fold −1 and the lockboxes stay closed.
- **Honest expectation: P1 is underpowered or empty.**
  - `dev.csv` covers Z,N ≥ 8 and excludes upstream observation identities.
  - M04's light nuclei (Z = 3–7) are not in it at all.
  - The N=Z α-cores are probably excluded as upstream observations; I could not confirm this, because the shell command that reads only Z,N was denied.
  - Whether any dev coordinate is reachable without our extensions is **unknown**. A custodian should compute that from Z,N alone before anything else.
  - Even with rows, a small dev set supports only a descriptive comparison.
- **P2. Deferred until the scale rule is fixed on principle.** Such a rule would come from Binyamin's #105 answers, not from a fit. Until then any radius prediction of his theory measures our scale choice.

## Handoff to Binyamin

Location: `nuclear/anytime/amt/`, mirrored as the `rproj` column in `proto/m05core.ilk`.

- **CLI.** `python3 rproj.py --core 28Si --budget 50ms` streams stages as (r_E, ±2σ, tier, provenance tag, wall time).
- **`--upstream-exact`** reproduces his number.
- **Drop-in.** Same as the existing kernels: copy `m04core.ilk`, `m05core.ilk` and `common.ilk`, add four lines. His `main()` output is unchanged.
- **"For Binyamin" README.**
  - Pin `03af72a` and the file sha256.
  - What is his and what is ours, per the three tags.
  - Reproduce commands, F1–F6 evidence keys in `proto/ledger.json`, and host and time records.
  - No experimental values; he has his own.
- **Three edge-case drafts**, in `nuclear/edge-cases/`, posted only after the duplicate check:
  1. Does the M05 scale argmin sit on the boundary of his grid (radius as input)? Include dr_E/dsc.
  2. λ is defined differently in M04 (projected σ̄ from I_Λ) and M05 (bra-only pocket mean). The M05 GCM branch also keeps the winner's σ, not the mixture's (L1208–1210).
  3. The neutron charge term is weighted by N/Z in M04 but not in M05. This is moot for N=Z cores but decisive for any N ≠ Z extension.

## Assumptions and what would falsify the plan

**Assumptions:**
- `m05core`/`m04core` golden fixtures are still valid at `03af72a`. The ledger says yes.
- The radius slice can be separated without changing the summation order enough to break 1e-12.

**What would falsify it:**
- F1 fails at 1e-9: the slice is not faithful.
- T0 ≈ T3 everywhere: projection is irrelevant and the ladder collapses to one tier.
- His argmin turns out interior with a real minimum for every core: edge case 1 is withdrawn, and P2 opens sooner.

VERDICT: PROPOSAL