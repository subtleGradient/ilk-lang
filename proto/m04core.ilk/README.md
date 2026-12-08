# m04core: M04's Full-K GCM kernels in C

Compiled replacements for five functions of Binyamin's
[trefoil_04_part2_quantum_gcm_z3_to_z7.py](../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py)
(upstream `03af72a` and `22b2b43`): `slater_ie_covariant`, `delta_t_box_unified`, `delta_t_gordon_perp`, `r2_ilam_cov` and
`q2_slater_batch`. The physics and formulas are Binyamin's. The arrangement of the arithmetic is ours. Agreement
with that Python is fidelity, not physical accuracy.

Results, fidelity and speed: [m04-fast-kernel.md](../../nuclear/theory/results/m04-fast-kernel.md).

## Use it

Copy `m04core.ilk/` **and** `common.ilk/` side by side (the vector `exp` and the thread pool live in
`common.ilk`; `m05core.ilk` is no longer needed). Then:

```python
sys.path.insert(0, "m04core.ilk")
import m04core
m04core.install(m04)      # m04 = the upstream module; inside the script itself: sys.modules[__name__]
```

```sh
python3 proto/m04core.ilk/m04core.py replay [REFERENCE.txt]   # upstream 03af72a main() with the kernels; diff a printout
```

- It needs NumPy and a C compiler with GNU vector extensions (gcc or clang) and pthreads. Linux and macOS are
  tested; Windows is not, and MSVC will not build it. SciPy is needed by the upstream module, not by the binding.
- The binding compiles on first use into `~/.cache/m04core` (`M04CORE_CACHE`), so there is no build step.
- `M04CORE_THREADS=N` caps the thread count (default: one per online CPU; small calls use fewer).
  `M04CORE_TIER=c99|x86_64_v3` forces a tier. Results do not depend on the thread count.
- A call with more than 8 protons or 8 neutrons falls back to the upstream Python.
- `install()` and `Kernels` do not check the upstream file's hash, so they work against any checkout of it.
  They are only known to match the `03af72a` and `22b2b43` functions.

## The two pins

The binding picks per call, from the configuration the module's `prep_config` built. `22b2b43` appends the proton
weight matrices as `cfg[13]` (ΔW_½) and `cfg[14]` (ΔW_1).

| function | `03af72a` | `22b2b43` |
|---|---|---|
| `q2_slater_batch` | column `q2` | column `q2cov`: covariant AMT weighting and the added CM terms (#115) |
| `delta_t_box_unified` | column `box` | column `box`; the binding's `df_mats` shields the core eigenvalues only |
| `slater`, `gordon`, `r2` | | the same columns; `slater_ie_covariant`'s three-body term was rewritten upstream but is the same function on the checked calls |

Both pins are read through [upstream_pin.py](../../nuclear/theory/machines/upstream_pin.py). `22b2b43`'s posted
`trefoil_04_Output.txt` predates its M04 code, so the reference printout is our pure-Python run,
[m04-py.txt](../../nuclear/theory/results/upstream-22b2b43-work/m04-py.txt):

```sh
python3 proto/m04core.ilk/m04core.py replay --pin 22b2b43 nuclear/theory/results/upstream-22b2b43-work/m04-py.txt
```

## Status: the 22b2b43 port is paused (2026-12-08)

The orchestrator paused this work after the cake check.

- **Checked:** `ilk align`, and the full `ilk check proto/m04core.ilk` on cake (darwin-arm64, 3 kernel threads, BLAS
  on 1): all 10 cells pass, 50 s wall, 6.3 GiB peak memory. Worst relative difference from the `22b2b43` Python:
  `slater` 1.3e-11, `box` 1.8e-14, `gordon` 3.5e-15, `r2` 1.5e-14, `q2cov` 2.2e-13.
- **Left:**
  - `ilk check` on tosh. The attempt exited 127 before `ilk` started, because tosh has no `/usr/bin/time`; run it
    without that wrapper. The `linux-x86_64` records in the ledger predate this change.
  - The `22b2b43` `main()` replay against our Python printout (the command above) has **not** been run, so
    "prints the same" is not yet shown. Nor has a `03af72a` replay since this change.
  - Replay timing, and an update of the [impact note](../../nuclear/theory/results/upstream-22b2b43-impact.md),
    which still calls the `q2` change proposed.
  - `replay04.py` and `funcs04.py` now name the `22b2b43` pin explicitly; neither was rerun.

## Layout

| path | what |
|---|---|
| `spec.ilk` | columns `vsincos`, `csvd` and the six kernels, their laws and evidence; `vexp`, `parfor` from `common.ilk` (`@uses`) |
| `impl/c99/_m04.h` | job struct, complex linear algebra (Jacobi SVD), pair points, minors |
| `impl/c99/_m04vec.h` | the six kernels and vector `sincos`, instantiated per vector width |
| `impl/c99/*.c` | 2-lane cells (NEON, SSE2) |
| `impl/x86_64_v3/*.c` | the same source at 4 lanes with AVX2, no FMA (`csvd`, `q2` and `q2cov` use the c99 cell) |
| `hooks.py` | the golden harness: the upstream Python is the reference |
| `m04core.py` | the binding, the drop-in, and the list of every kernel call `main()` makes |

The `c99` tier uses GNU vector extensions, so it is not strictly C99; the name is ILK's base-tier name.

## What differs from the Python

- **Cofactors** are used in the singular-vector basis of each species' overlap, still division-free. No third-order
  cofactor tensor (7⁶ per rotation for ¹⁴N) is formed whole.
- **Pair points.** Packet pairs with the same bra and ket (position, width) share one point. Four-centre integrals
  and three-body Gaussians are computed once per unordered pair of points. When protons and neutrons occupy the
  same packets (¹²C, ¹⁴N) they share these too.
- **Like particles** use the (i,k) ↔ (j,l) symmetry.
- **Gaussian sums** are contracted with their weight vectors first.
- **Gordon term.** (m×u)·(m×v) = (m·m)(u·v) − (m·v)(u·m), so each pair of points needs two weighted exponential sums
  instead of one cross product per quadrature node (30 or 50).
- **`exp`** is `common.ilk`'s table-and-polynomial exp (first written for M05) (results below e⁻⁷⁰⁸ are zero); **`sin`, `cos`** are the fdlibm
  polynomials, vectorized.
- **Rotated geometry** comes from the upstream `batch_euler_states`. The box term's admittance differences
  (`df_mats`, a nested function upstream) are restated in the binding, once per pin.

## Check

```sh
python3 ilk/ilk.py align proto/m04core.ilk
tools/ilk-remote tosh --lane NAME -- env OPENBLAS_NUM_THREADS=1 ilk check proto/m04core.ilk
tools/ilk-remote cake --lane NAME -- ilk check proto/m04core.ilk
```

The golden check spends its time in the Python reference (half a minute on cake, 2 min on tosh).
No `ilk build` is published: the binding compiles from source.
