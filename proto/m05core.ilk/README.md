# m05core: the M05 Stage 2 O(3) projection in C

A compiled replacement for `su4_proj_alphasq` in Binyamin's
[trefoil_05_supernucleon_periodic_ladder.py](../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_05_supernucleon_periodic_ladder.py)
(upstream `03af72a`). The physics and formulas are Binyamin's. The arrangement of the arithmetic is ours.
Agreement with that Python is fidelity, not physical accuracy.

Results, speed and the converged runs: [m05-fast-kernel.md](../../nuclear/theory/results/m05-fast-kernel.md).

## Use it

```python
import m05core            # this folder on sys.path
m05core.install(m05)      # m05 = the imported upstream module; m05.su4_proj_alphasq is now the C kernel
```

```sh
python3 proto/m05core.ilk/m05core.py replay    # upstream main() with the kernel, diffed against trefoil_05_Output.txt
```

- It needs the folder `common.ilk/` beside `m05core.ilk/`: the vector `exp` and the thread pool live there.
  Copy both.
- It needs NumPy and a C compiler with GNU vector extensions (gcc or clang) and pthreads. SciPy is needed by the
  upstream module, not by the binding. Linux and macOS; not Windows with MSVC.
- The binding compiles on first use into `~/.cache/m05core` (`M05CORE_CACHE`), so there is no build step.
- `M05CORE_THREADS=N` sets the thread count (default: one per online CPU). `M05CORE_TIER=c99|x86_64_v3` forces a
  tier. Results do not depend on the thread count.
- `setup()` and `case()` in the binding load the upstream file from this repo and check its sha256. `install()`
  and `Kernel` do not, so they work against any checkout of the upstream file.

## Radius only: column `rproj`

```python
n_acc, r_acc, sig_m = m05core.rproj(cfg_u, cfg_v, rm, w0)   # no Hamiltonian
point_ms = r_acc / n_acc                                     # charge radius: M05 lines 1210-1212 with sig_m
```

Only `pts`, the width, `c` and (bra) the two mean pocket eigenvalues of a configuration are read.

```python
cfg = m05prep.radius_prep()(eng, centres)                    # column rprep: only what the radius reads
n_acc, r_acc, sig_m = m05core.rproj(cfg, cfg, rm, w0)
```

`rprep` replaces `prep_su4_cfg` for the radius: the two mean pocket eigenvalues are traces over the distinct
midpoints, so it needs no eigendecomposition of the pocket matrices and no 4-index transform. Its `c` has the
Python's `c cᵀ` but not its column basis: do not pass a `rprep` configuration to `proj`.
Its binding is a module of its own, `m05prep.py`, because a search qualification pins `m05core.py` by hash.

- **Default: every rotation, no SVD.** The one-body density factor is `B⁻ᵀ` (B the raw overlaps), so one LU per
  rotation is enough, run one rotation per vector lane. The author's screen is kept; an SVD runs only when the
  determinant cannot certify `σ_min > 1e-11`.
- **`RadiusKernel().run(..., dedup=True)`: the author's arrangement,** with `proj`'s screen, deduplication and
  `gp_e`. It equals `proj`'s first and fourth accumulators bit for bit. From (6,6,6) up it is 2 to 20 times slower,
  because the screen's SVDs cost more than the radius.
- **Where the two differ.** The author's class key rounds four sums to 7 decimals and sometimes merges rotations
  that are not equivalent (²⁰Ne and ²⁸Si on (16,16,16), ²⁸Si at 0.6 s on (6,6,6)): up to 1.8e-8 in `n_acc`,
  `r_acc`, and 2.2e-9 in their ratio. The default matches the unmerged sum to 1e-12; `dedup=True` matches the
  Python to 1e-12.

Timings: [m05-rproj.md](../../nuclear/theory/results/m05-rproj.md).

## Layout

| path | what |
|---|---|
| `spec.ilk` | columns `svd`, `proj`, `rproj`, `rprep`, their laws and evidence; `vexp`, `parfor` from `common.ilk` (`@uses`) |
| `impl/c99/_proj.h` | job struct, linear algebra, rotation screen and deduplication |
| `impl/c99/_vec.h` | the per-rotation Hamiltonian kernel, instantiated per vector width |
| `impl/c99/_rproj.h`, `_rvec.h` | `rproj`'s driver and its one-rotation-per-lane kernel |
| `impl/c99/_rprep.h`, `_rprepvec.h` | `rprep` and its midpoint kernel table |
| [`../common.ilk/impl/c99/`](../common.ilk/impl/c99/README.md) | `_vexp.h` (vector types and `exp`), `_par.h` (persistent thread pool) |
| `impl/c99/*.c` | 2-lane cells (NEON, SSE2) |
| `impl/x86_64_v3/*.c` | the same source at 4 lanes with AVX2, no FMA |
| `hooks.py` | the golden harness: the upstream Python is the reference |
| `m05core.py` | the binding and the drop-in; its sha256 is pinned by the alpha-shape search qualification |
| `m05prep.py` | the binding of `rprep` |

The `c99` tier uses GNU vector extensions, so it is not strictly C99; the name is ILK's base-tier name.

## What differs from the Python

- The pocket matrix depends on a quadruple (i,j,k,l) only through the centre of {i,j} and {k,l}. It is built once
  per centre.
- The Python forms the full exchange product (quadruples × N_α² × N_α²) four times and reads four entries per
  row. The C forms only those entries. This is most of the gain.
- The 28-Gaussian sums are contracted with their weight vectors before use.
- `exp` is a 64-entry table with a 5th-order polynomial (1 ulp, checked by column `vexp`); results below e⁻⁷⁰⁸
  are zero.
- Threads come from a pool that stays for the life of the library. A forked child starts its own; Python 3.12+
  warns about `fork()` in a process that has threads, which now includes one that has called a kernel.
- The singular values come from a one-sided Jacobi SVD. The screen takes the determinant from LU.
- Rotations are deduplicated with the author's key (four sums rounded to 7 decimals), rounding with `llrint`
  rather than Python's `round`. All 20 golden cases give the same representative count.

## Check

```sh
python3 ilk/ilk.py align proto/m05core.ilk
tools/ilk-remote tosh --lane NAME -- ilk check proto/m05core.ilk
tools/ilk-remote cake --lane NAME -- ilk check proto/m05core.ilk
```

The `proj` golden check spends its time in the Python reference (about 2 min on cake, 9 min on tosh).
No `ilk build` is published: the binding compiles from source.
