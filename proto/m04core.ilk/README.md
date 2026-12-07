# m04core: M04's Full-K GCM kernels in C

Compiled replacements for five functions of Binyamin's
[trefoil_04_part2_quantum_gcm_z3_to_z7.py](../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py)
(upstream `03af72a`): `slater_ie_covariant`, `delta_t_box_unified`, `delta_t_gordon_perp`, `r2_ilam_cov` and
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
python3 proto/m04core.ilk/m04core.py replay [REFERENCE.txt]   # upstream main() with the kernels; diff a printout
```

- It needs NumPy and a C compiler with GNU vector extensions (gcc or clang) and pthreads. Linux and macOS are
  tested; Windows is not, and MSVC will not build it. SciPy is needed by the upstream module, not by the binding.
- The binding compiles on first use into `~/.cache/m04core` (`M04CORE_CACHE`), so there is no build step.
- `M04CORE_THREADS=N` caps the thread count (default: one per online CPU; small calls use fewer).
  `M04CORE_TIER=c99|x86_64_v3` forces a tier. Results do not depend on the thread count.
- A call with more than 8 protons or 8 neutrons falls back to the upstream Python.
- `install()` and `Kernels` do not check the upstream file's hash, so they work against any checkout of it.
  They are only known to match the `03af72a` functions.

## Layout

| path | what |
|---|---|
| `spec.ilk` | columns `vsincos`, `csvd` and the five kernels, their laws and evidence; `vexp`, `parfor` from `common.ilk` (`@uses`) |
| `impl/c99/_m04.h` | job struct, complex linear algebra (Jacobi SVD), pair points, minors |
| `impl/c99/_m04vec.h` | the five kernels and vector `sincos`, instantiated per vector width |
| `impl/c99/*.c` | 2-lane cells (NEON, SSE2) |
| `impl/x86_64_v3/*.c` | the same source at 4 lanes with AVX2, no FMA (`csvd` and `q2` use the c99 cell) |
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
  (`df_mats`, a nested function upstream) are restated in the binding.

## Check

```sh
python3 ilk/ilk.py align proto/m04core.ilk
tools/ilk-remote tosh --lane NAME -- env OPENBLAS_NUM_THREADS=1 ilk check proto/m04core.ilk
tools/ilk-remote cake --lane NAME -- ilk check proto/m04core.ilk
```

The golden check spends its time in the Python reference (half a minute on cake, 2 min on tosh).
No `ilk build` is published: the binding compiles from source.
