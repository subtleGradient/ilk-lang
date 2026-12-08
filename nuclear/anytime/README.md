# Anytime: the morning demo

From the repository root:

```sh
python3 nuclear/anytime/morning.py
```

It prints the summary and writes `nuclear/anytime/out/morning.html` (one file, no scripts, no network; open it in
a browser). It reads committed receipts only, needs just the Python standard library and takes about a second, so
it runs on gold. It recomputes no physics and fits nothing.

The page, in order:

1. **Binyamin's M05**: the radius-only projection against his full calculation (fidelity, speedups, the
   speed-against-fidelity curve), then the GPU preview.
2. **Tonight's other lanes**: any receipt (`.json`, `.jsonl`, `.md`, `.csv`, `.txt`, `.log`) in this folder whose
   name starts with `gpu_proj`, `scale_`, `fastsearch` or `diffseed`. Absent ones read "pending"; raw run directories are
   only counted. GPU projection receipts get their own tables, the rest are shown as written. Rerun to pick up
   new ones; remote results must be fetched into the worktree first.
3. **Empirical comparators**, which are *not* AMT: gold, tosh and cake cross-validation, the single final-dev
   score, and the frozen model's nuclide chart.

Speedups are against the unmodified upstream Python, not against the compiled
[m05core kernel](../../proto/m05core.ilk/README.md), which computes the full energies as well and was not timed on
these radius queries. The page compares no M05 radius with a measured one.

## Behind the numbers

- [amt_chart.md](amt_chart.md): first-draft E and r_E per (Z, N) from Binyamin's equations, with provenance tags
- [amt_radius.md](amt_radius.md): the radius-only projection and its check
- [tosh_amt.md](tosh_amt.md): the GPU preview
- [BENCHMARK.md](BENCHMARK.md): the empirical comparison rules
- [cake_radius.md](cake_radius.md): the diffusion comparator
- [README-data.md](README-data.md): the development radii and their folds
