# Frozen v3 search: v2 starts with faster numerics

**Why change it?** The [v2 rule](alpha-shape-gen-search-rule-v2.md) uses
finite-difference gradients, which cost \(3(N_\alpha-1)+1\) M05 energies each.
³⁶Ar took 2,014 s per start on cake, and the first ⁴⁰Ca start ran for 4 h on
tosh without finishing (see the [v2 replay](alpha-shape-gen-v2-replay.md)). At
that cost the forecast counts are out of reach. The [fast search](../../anytime/fastsearch.md)
(commits `53acd2b`, `4450d68`, `96dd072`) changes only the numerics. Its 32
exposed starts (4, 5, 6 and 8 α, seeds 0–7) all land within 0.001 MeV of their
v2 endpoints and run 16–32× faster. That benchmark motivates v3. It is not v3
validation, because those endpoints never went through the frozen pool.

v3 changes **how each local fit is computed**. The objective, the starts, the
ladder, acceptance, confirmation and stopping stay the same. No forecast
nucleus has been generated, timed or looked up. Keep the v1 and v2 rules and
receipts as they are, and never mix starts from different methods in one
confirmation.

## What stays as in v2

- Seeds, the three families (index mod 4: vertex, compact, vertex, mixed) and
  the RNG keys come from [`alpha_shape_gen_v2.py`](../machines/alpha_shape_gen_v2.py)
  unchanged.
- The objective is the unmodified M05 `03af72a` \(E_\mathrm{LOCV4}\) on free
  internal Cartesian coordinates.
- Each start uses the same isotropic Euler ladder: 10, 14, 20, 28, 40, 48, 56.
  BFGS runs at `gtol` 0.05 MeV/fm with at most 100 iterations per order.
- A fit is accepted with v2's tests: agreement with the previous order within
  0.1 MeV and 0.001 fm, and with the next finer order within the same
  tolerances.
- The pooled fine-grid check ([`alpha_shape_gen_pool.py`](../machines/alpha_shape_gen_pool.py)
  `--verify`) uses the same orders (minimum 28/40/48 by count, up to 64), the
  0.002 MeV Euler test and the 0.01 MeV / 0.01 fm / shape same-basin test. It
  runs in double on a build with a qualified receipt.
- The budget is unchanged: eight starts, then blocks of four, a `4*n` cap and
  ascending indices. Confirmation is unchanged: at least three agreeing starts
  from at least two families, with at least four starts tried after the first
  member. Unresolved and cost-stop semantics are unchanged.

## What changes (numerics only)

1. **Gradient.** v3 uses one of two engines:
   - *CPU:* the exact reverse-mode derivative of the m05core projection
     ([`fastsearch_adj.c`](../../anytime/fastsearch_adj.c)), in double.
   - *GPU:* central differences at h = 0.02 fm of the FP32 batched energy
     ([`fastsearch_gpu.py`](../../anytime/fastsearch_gpu.py) at `96dd072`;
     CUDA on tosh, Metal on cake).

   `auto` takes the engine from the fixed table in [`fastsearch_run.py`](../../anytime/fastsearch_run.py).
   Each level records the engine it used.
2. **Carried inverse Hessian.** Each order starts BFGS from the previous
   order's inverse Hessian when it is positive definite ("warm" mode).
3. **Lazy finer energy.** The next order's energy is computed only when the
   other acceptance conditions already hold. v2 computed it at every order and
   discarded it otherwise, so this changes no decision.
4. **GPU stall.** FP32 noise can stop the line search early. A level counts as
   converged when the largest gradient component is at most 0.05 MeV/fm. If
   not, BFGS restarts once from that point with a fresh Hessian.
5. **Double certificate (new guard).** An accepted fit's exact double gradient
   on its own order must be at most 0.05 MeV/fm. Otherwise the start is a
   local failure, as in v2.
6. **Concurrency.** Starts in a block may run at the same time, on any
   qualified host.

The "fast" mode's long-axis frame and unequal Euler orders are **not** part of
v3. They change the quadrature at optimization levels, not just the numerics.

## Validation before any forecast

Run v3 to its frozen stop on every exposed count it can afford: 4–10, 13
and 14 α. Report per count: v3 best, memberships and families, second-basin gap,
and Δ against the confirmed v2 best, the lowest observed v1 energy and the
audit mesh. Also report host, engine, concurrency, search wall time (summed
over starts and as block wall clock), fine-check time and peak memory.

v3 passes where v2 is confirmed (4–9 α) only if its confirmed best is no more
than **0.01 MeV above the v2 best** and the counts are restart-confirmed.
For 10, 13 and 14 α no v2 checkpoint exists, so they are **replay-only**:
report against v1 and the audit mesh, and say "no v2 comparison".

A v3 failure is reported as a failure. It is not refitted. Affordable forecast
counts are decided **only in a later, separate preregistration**, from these
exposed v3 timings and before any target run.
