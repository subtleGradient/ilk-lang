# Frozen search-convergence rule for free M05 α centres

Frozen after seeing the first eight exposed ¹⁶O, ²⁰Ne, ²⁴Mg and ²⁸Si starts, and
before any forecast or additional ²⁸Si start. This is an algorithm-development
decision, not a blind validation on those four cores. The already-launched
single ³²S and ³⁶Ar starts are **exploratory only**. They cannot validate a
core. They may supply seed zero when their full independent panels are run.

1. **Starts and objective.** Use the unchanged generator, seed-index convention,
   Cartesian BFGS and grid continuation of [`alpha_shape_gen.py`](../machines/alpha_shape_gen.py)
   at `cd211ee` (subsequent CLI changes only select the checked kernel and
   restart range). Seed 0 starts on a symmetric lattice cut; distinct positive
   indices use independent NumPy generators seeded by `[105, n, index]`,
   where `n` is the α count. All starts are generated from scratch, including
   scale and individual displacements. No perturbation of an earlier fitted
   minimum counts as an independent restart. Minimize M05 `E_LOCV4`; no
   measured observables enter.
2. **Local convergence.** Keep the existing two successful free fits on
   successive orders, with energy agreement <0.1 MeV and radius agreement
   <0.001 fm, followed by an independent finer-grid evaluation at the
   same points with the same bounds. A single start can provide a checked
   trial energy, never a global-convergence verdict.
3. **Tighter check before comparing basins.** At those same optimized points
   require successive Euler-order evaluations to agree to **0.002 MeV** and
   **0.001 fm** (inclusive). The final order must be at least 28 for `n ≤ 7`,
   40 for `8 ≤ n ≤ 12`, and 48 otherwise. Use the fit and finer-check pair
   already recorded, then continue as necessary along `20,28,40,48,56,64`,
   never backwards. Use the finest accepted energy and radius. If a promoted
   energy differs from the local fit by >0.1 MeV or the radius by >0.001 fm,
   the local fit is unresolved; do not merely relabel it converged. Failed
   or unchecked starts and inadequate quadrature at the ceiling make the core
   unresolved.
4. **Basin and independent confirmation.** Order the endpoints by increasing
   energy (ties by start index). A start reproduces the best basin if it
   is within **0.01 MeV** of the best, its radius differs by ≤0.01 fm, and
   one site permutation matches every pairwise distance to 0.02 of the RMS
   pair separation after normalizing each shape
   ([shape test](../machines/alpha_shape_gen_replay.py)). The gap to the
   next basin is the lowest energy among endpoints that do not match the best
   by these rules, minus the best energy. Report “no second basin observed” if
   all match; that does not establish a physical excitation gap.
5. **Budget and stopping.** Run the first eight starts (indices 0–7), then
   blocks of four contiguous new indices, with a **hard ceiling of `4*n`
   starts**. At a completed checkpoint only, stop as *restart-confirmed*
   if all attempted starts passed local and fine checks, the best basin
   has **at least three independent starts** (at least two randomly displaced),
   and at least **four more starts** have been tried since its *first* member.
   Otherwise continue. Host order is irrelevant: use ascending indices for
   every checkpoint. At the ceiling, or if the run cannot be afforded or
   a start has an unrecoverable numerical failure, terminate as *unresolved*.
   Report the best checked energy as a variational upper bound on the minimum
   of this numerical objective, together with the best/second-basin gap,
   membership counts and resources. It is **not** a predicted binding energy
   or charge radius. Even “restart-confirmed” is empirical, not a proof of
   a mathematical global minimum.
6. **Validation and forecast release.** Apply this rule to every exposed
   core and compare with its tournament result. In particular, start 7 alone
   in ²⁸Si is not confirmation: extend that panel under this rule. Report wall
   time, host, threads and start count per α count. Decide the affordable
   target panel *in the forecast preregistration*, from exposed timings
   alone; do not benchmark the targets to decide. For every included target,
   a failed rule yields an explicit `unresolved` row with no scored model
   number, and missing coverage counts against a full-panel verdict. Do not
   open measured values for unresolved targets or omitted nuclei.

The forecast preregistration, model outputs and scores must still be committed
separately, in that order, after [exposed validation](alpha-shape-gen-replay.md).
