# Diffusion seeds for the M05 α-centre search: leave-one-count-out test

**Verdict: loss, reported as one.** A small score-based generative model was trained only on our
own search endpoints. Its proposals start far lower in energy than frozen-v2 seeds, and at ¹⁶O–²⁴Mg (n=4–6) they reach the
confirmed basin at the same rate. Compared with v2's own starts, it cuts evals per basin hit
only at ³²S (n=8: 2,124 vs 5,037). A **no-learning comparator** gets nearly all of that gain:
screen 128 frozen-v2 seeds at grid 10 and keep the best 4 diverse ones, the same budget the
diffusion arm used. It scores 2,422 evals per hit at n=8 and beats diffusion at n=4, 5, 6 and 7. The
benefit comes from *screening many cheap starts by M05 energy*, not from the learned prior. With
4 starts per arm, the n=8 diffusion-vs-screen difference (2,124 vs 2,422) is within start-to-start
scatter (1,778–2,856 vs 1,932–3,120).

Provenance: all energies are M05 `03af72a` E_LOCV4 (MeV) from the qualified compiled kernel
(UPSTREAM-EXACT numerics). The seed generator, comparator and accounting are OURS. No
experimental data, forecast targets or counts ≥9 were read.

## What was built

The model, [`diffseed.py`](diffseed.py), is pure NumPy. The score is −∇U_σ(x) with
U_σ = Σ_b θ_b(σ) B_b(x). B_b are invariant pair sums: 15 Gaussian RBFs from 0 to 7 fm, plus
Σr and Σr². Triplet sums add two bonds around a centre with cos^ℓ of the bond angle, for three
radial shells and ℓ=0…3. The score is exactly permutation-, rotation- and translation-equivariant
(gradient error 1e-9, invariance error 6e-14; `selftest`). θ is linear, so denoising score matching
is a closed-form weighted ridge fit at each of 16 noise levels (σ = 4 → 0.05 fm).
Sampling is annealed Langevin in the CoM-free subspace (80 steps per level), followed by a
Tweedie denoise.

Training data is the fit endpoints (points + E_LOCV4) of every v1/v2 search jsonl in
`nuclear/theory/results/alpha-shape-gen-*` for the training counts, about 200–234 configurations.
Weights are Boltzmann (T = 2 MeV) within each count, and each count gets equal total weight.
Count conditioning (none or linear in n) and the ridge were chosen by **inner**
leave-one-count-out on denoising loss, so the held-out count was never read. "none" was
chosen for n=4–7 and "linear" for n=8.

For each held-out n ∈ {4…8}, the model was trained on the other four counts and drew 128
samples. All 128 were screened at Euler order 10, and the 4 lowest with pair-distance
signatures differing by more than 0.15 fm RMS were kept. The 128 screening evals are charged to
the search cost (32 per start).

Each start then ran the **unchanged frozen-v2 protocol**: `alpha_shape_gen.main --method v2`, orders
10…56, BFGS with FD gradients and the same acceptance rule. The seed function was swapped for
the proposal, and the frozen pool fine check followed. A basin hit is the frozen same-basin test
against the v2 confirmed best: 0.01 MeV, 0.01 fm r_ch, `same_shape`.

For the comparator, `screen` evaluates v2 seeds 0–127 at order 10 and keeps the 4 best diverse
ones. Search and accounting are identical. A v2 seed can't use any lower-count information.

Evals per start = BFGS nfev at each order, plus the protocol's evaluate() at that order and the
next, plus fine checks, plus the screening share. "rep-evals" weight each eval by the native
rotation-board size at its order, a hardware-neutral proxy for kernel cost. The v2 baseline is
recounted the same way from its receipts.

## Results (held-out count; v2 = the 8 frozen-v2 starts already on file)

| n | basin E | pre-opt best: diff / screen / v2 (8) | hits: diff / screen / v2 | evals per hit: diff / screen / v2 (v2 first 4) | rep-evals per hit (M): diff / screen / v2 |
|---:|---:|---|---|---|---|
| 4 | −132.601 | −132.40 / −132.46 / −131.82 | 4/4 / 4/4 / 8/8 | **246** / 202 / 176 (163) | 0.39 / 0.29 / 0.32 |
| 5 | −165.762 | −163.80 / −160.17 / −155.24 | 4/4 / 4/4 / 8/8 | **640** / 587 / 565 (483) | 1.19 / 1.02 / 1.01 |
| 6 | −200.646 | −197.04 / −193.63 / −193.63 | 4/4 / 4/4 / 8/8 | **1066** / 955 / 942 (1054) | 2.05 / 2.15 / 1.92 |
| 7 | −245.422 | −238.15 / −235.38 / −231.02 | 2/4 / 3/4 / 5/8 | **3035** / 1718 / 2094 (2502) | 5.99 / 2.60 / 3.10 |
| 8 | −285.358 | −275.06 / −276.95 / −264.42 | 4/4 / 4/4 / 3/8 | **2124** / 2422 / 5037 (6653) | 5.38 / 5.45 / 7.02 |

- **(a) Pre-optimization energy.** The best diffusion proposal beats the best of the 8 v2 seeds at every held-out
  count, by 0.6–10.6 MeV. It beats the equal-budget v2 screen at n=5–7 and loses at n=4 and 8.
  The median *raw* diffusion sample is no better than a v2 seed (n=8: −241.3 vs −237.1;
  n=4–5 worse), so screening matters even for the model.
- **(b) Evals to the confirmed basin.** v2 hits 8/8 at n=4–6, so there is no headroom there, and
  closer starts did not shorten the BFGS ladder: per-start evals are set by FD gradients over 7
  orders, not by the initial distance. Hit rate is where seeding can help (n=7, 8). The screen
  matches or beats diffusion at both. No run found a basin below the v2 confirmed one.
  Diffusion and screen endpoints at n=7 also reproduce v2's second basin (−241.174) exactly.
- **Wall time.** It is not comparable across arms because the hosts and contention differed. Per-start search wall time:
  tosh 2 threads, n=4–6: 20–1,019 s. cake 1 thread under other lanes' load, n=7–8:
  724–9,578 s. Peak RSS was 89–185 MiB. Fitting and sampling took 1.5–3 min per held-out count on tosh
  with NumPy. Per-start rows are in [`diffseed_runs/report.json`](diffseed_runs/report.json).

## Caveats

- Four starts per arm per count is small. Only the n=7 diff vs screen gap (2/4 vs 3/4) and the
  n=8 v2 hit rate (3/8) involve discrete outcomes, and both are fragile at this sample size.
- Kernel identity: every search jsonl header carries the compiled library and binding SHA-256,
  checked against the qualified receipts (`alpha-shape-gen-fast-{tosh,cake}-refactor.json`) before
  any eval. Mid-run, another worker's uncommitted m05core edits appeared in the shared worktree.
  The guard refused them, and later jobs overlaid the committed m05core in this lane only. Code
  for all runs is as in the first diffseed commit (`5f6f994` after the history rewrite; the
  `screen` subcommand was added before its runs).

## Next best step

Seeding isn't the bottleneck; FD-gradient BFGS over the order ladder is, and the
fastsearch adjoint and GPU gradient addresses that directly. If seeding is revisited, the cheap
win is the **screen**: score thousands of v2 seeds with the GPU M05 energy (about 4.7k/s ¹⁶O),
confirm in double, and keep the best few. It needs no model. A diffusion model earns its place
only if it beats that screen at equal GPU budget on a count with real basin competition
(n=8, ³⁶Ar n=9 now confirmed). A retry would train on the new v3 and ³⁶Ar trajectories and use
≥8 starts per arm.
