# M05 angular projection on GPUs, batched over configurations × rotations

Binyamin: your Stage 2A projection now runs on a GTX 1080 and an Apple M4 GPU, both in FP32. Charge radius and
the C3 and LOCV4 energies are reproduced on your final Euler grids. The physics is yours
([companion Module 05](../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_05_supernucleon_periodic_ladder.py),
pinned `03af72a`); the arrangement of the arithmetic is ours.

**Provenance: OURS-numerics, label-free.** Everything here is fidelity and speed. No measured radius or energy was
read, and nothing is fitted. The inputs are 1,152 jitters of the nine exposed winners (128 each): scale factor
U(0.95, 1.05) and an independent N(0, 0.15 fm) kick per centre coordinate, seed 20261207. They are trial states,
not minima or predictions.

## Results

| quantity | target | tosh GTX 1080 FP32 | cake M4 FP32 |
|---|---|---|---|
| max \|charge radius error\| (1,152 configurations) | < 1e-4 fm | **2.2e-7 fm** | **1.8e-7 fm** |
| max \|E_LOCV4 error\| (1,152 configurations) | < 0.01 MeV | **4.0e-4 MeV** | **5.1e-4 MeV** |
| max \|E_C3 error\| | < 0.01 MeV | 4.7e-4 MeV | 5.5e-4 MeV |
| radius, all 1,152 | | 34,000 configurations/s | 53,000 configurations/s |
| energy, all 1,152, GPU stage only | | 5.9 s | 6.3 s |
| energy, all 1,152, including host preparation | | 9.5 s | 8.7 s |

For comparison, the compiled CPU kernel ([m05core](../../proto/m05core.ilk/README.md)) would need about 1,720 s
for the same 1,152 energies on one tosh thread. That thread was measured on a loaded machine (load 9–14 on 8
hardware threads), so treat CPU ratios as rough and favourable to the GPU. CUDA FP64 radius is also available:
9e-16 fm from the CPU, at 16,700 configurations/s.

References: radius against [amt_radius.py](amt_radius.py) (itself within 2e-15 fm of upstream); energy against
m05core in double. On one jittered configuration each of ¹⁶O, ²⁰Ne, ²⁴Mg and ²⁸Si, m05core agrees with your
unmodified Python to 7e-11 MeV ([check receipt](gpu_proj_check.json)).

### Throughput per core, configurations per second at the final grid

| core | N_α | rotations | radius 1080 FP32 / FP64 | radius M4 | energy 1080: GPU / with host prep | energy M4: GPU / with host prep | CPU C energy, 1 thread |
|---|---|---|---|---|---|---|---|
| ¹⁶O | 4 | 432 | 376k / 140k | 195k | 4750 / 600 | 4560 / 620 | 48 |
| ²⁰Ne | 5 | 360 | 232k / 100k | 139k | 2780 / 690 | 3120 / 670 | 21 |
| ²⁴Mg | 6 | 360 | 131k / 65k | 127k | 1410 / 520 | 1770 / 390 | 8.3 |
| ²⁸Si | 7 | 360 | 78k / 43k | 112k | 850 / 380 | 960 / 310 | 4.3 |
| ³²S | 8 | 432 | 52k / 24k | 76k | 440 / 250 | 440 / 320 | 1.9 |
| ³⁶Ar | 9 | 360 | 37k / 20k | 68k | 290 / 180 | 290 / 220 | 1.0 |
| ⁴⁰Ca | 10 | 432 | 30k / 15k | 57k | 146 / 100 | 140 / 86 | 0.50 |
| ⁵²Fe | 13 | 432 | 13k / 6.6k | 24k | 44 / 33 | 40 / 37 | 0.14 |
| ⁵⁶Ni | 14 | 432 | 12k / 5.9k | 18k | 121 / 60 | 106 / 82 | 0.40 |

⁵⁶Ni is faster than ⁵²Fe because far fewer of its rotations pass your overlap-weight screen (about 83 per
configuration, against 358).

Timing scope:

- **Radius:** median of warm launch plus synchronisation, 128 configurations per batch, including the σ
  charge-size calculation on the GPU. Excludes kernel compilation, upload and readback.
- **Energy, GPU:** one pass of 128 configurations after a warm-up. The tosh figure includes upload and reading
  the intermediate state back; the cake figure excludes Metal process start and compilation.
- **Energy, with host prep:** adds your `prep_su4_cfg` (Python, one thread), our record building and, on cake,
  process start.
- **Load:** both hosts were shared with other workers' CPU jobs. The GPUs were otherwise idle apart from tosh's
  desktop.

## Finite-difference gradients (what a shape search would use)

Central differences of E_LOCV4 over all centre coordinates, FP32 on the 1080, against double on the CPU at
h = 1e-3 fm, for one jittered configuration each:

| step h (fm) | 0.1 | 0.03 | 0.01 | 0.003 | 0.001 |
|---|---|---|---|---|---|
| ³²S max error (MeV/fm) | 0.053 | 0.0054 | **0.0030** | 0.0089 | 0.035 |
| ⁴⁰Ca max error (MeV/fm) | 0.059 | 0.0043 | **0.0040** | 0.016 | 0.047 |

The rms gradient is 3.2 and 4.7 MeV/fm. **Use h = 0.01–0.03 fm.** Below that FP32 rounding noise dominates, so a
CPU-style tiny step would be wrong. A full gradient, including host preparation, took 0.19 s for ³²S (CPU, two
threads: 17.7 s) and 0.57 s for ⁴⁰Ca (CPU: 80 s).

## What made FP32 work

- **Raw-basis algebra.** With `G = B⁻ᵀ` (B the Gaussian overlap between bra and rotated ket centres), every
  orbital-basis contraction of the Hamiltonian kernel rewrites without the orthonormaliser. It survives only in
  two per-configuration matrices, built in double on the host.
- **Tabulated potentials.** Your 28-Gaussian sums cancel about 4,000-fold (weights near 1e5, sums near 10), so
  summing them directly in FP32 gives errors of 1e-4 to 1e-3 in each functional. We did not run the whole
  energy that way. The 11 functionals are instead tabulated in double as cubic pieces in dm² (step 0.125 fm²).
- **Log-determinants.** Overlap weights are formed from `log|det B|`, so det⁴ cannot underflow. The constant
  `det(c)` cancels in every ratio.
- **Double accumulation.** The final weighted sum over rotations is in double on the host (energy), or a
  compensated FP32 sum on the GPU (radius).
- **No fast math.** On Metal it gave no speedup and up to about twice the error in the 4-per-core trial.

## Limits

- Diagonal (bra = ket) configurations only: no GCM pairs.
- 4 to 14 alpha centres tried, at b = 1.43 fm. Closer or much more collapsed centres than these jitters make B
  worse conditioned and have **not** been tested in FP32. Check a sample against the CPU before trusting a new
  region, and confirm any search winner in double.
- No symmetry deduplication of rotations: a symmetric winner is cheaper on the CPU than these ratios suggest.
- Energy preparation is still your Python `prep_su4_cfg` on the host. For small cores it is most of the time.
- The final grid is a finite quadrature. These errors are relative to that grid, not to exact projection.

## Reproduce

Code: [driver (radius)](gpu_proj.py), [driver (energy)](gpu_proj_energy.py), [checks](gpu_proj_check.py), kernel
bodies shared by CUDA and Metal ([radius](gpu_proj_radius.h), [energy](gpu_proj_energy.h)),
[CUDA/NVRTC binding](gpu_proj_nv.py), Metal hosts ([radius](gpu_proj_metal.m),
[energy](gpu_proj_energy_metal.m)). Receipts: radius [tosh](gpu_proj_tosh.json), [cake](gpu_proj_cake.json);
energy [tosh](gpu_proj_energy_tosh.json), [cake](gpu_proj_energy_cake.json),
[tosh fast-math, 16 per core](gpu_proj_energy_tosh_fast.json); [checks](gpu_proj_check.json). References:
`gpu_proj_ref.npz`, `gpu_proj_energy_ref.npz` (computed on tosh).

tosh has no CUDA compiler. The kernels are compiled at run time by NVRTC from the PyPI wheel, in a venv of their
own, made once:

```sh
ssh tosh 'uv venv ~/ilk-lanes/.venv-gpuproj && uv pip install -p ~/ilk-lanes/.venv-gpuproj numpy scipy nvidia-cuda-nvrtc-cu12'
```

Then, from the repository root (`R=nuclear/anytime`; on cake use `metal` and the cake output names):

```sh
RUN="tools/ilk-remote tosh --lane gpuproj --no-merge"
$RUN --fetch $R/gpu_proj_ref.npz -- $R/gpu_proj_run.sh $R/gpu_proj.py ref $R/gpu_proj_ref.npz
$RUN --fetch $R/gpu_proj_tosh.json -- $R/gpu_proj_run.sh $R/gpu_proj.py cuda $R/gpu_proj_ref.npz $R/gpu_proj_tosh.json
# energy reference: about 20 minutes, start it with --detach
$RUN --detach -- $R/gpu_proj_run.sh $R/gpu_proj_energy.py ref $R/gpu_proj_energy_ref.npz 128
$RUN --fetch $R/gpu_proj_energy_tosh.json -- $R/gpu_proj_run.sh $R/gpu_proj_energy.py cuda $R/gpu_proj_energy_ref.npz $R/gpu_proj_energy_tosh.json 128
$RUN --fetch $R/gpu_proj_check.json -- $R/gpu_proj_run.sh $R/gpu_proj_check.py $R/gpu_proj_check.json
```

## Next

1. Feed the alpha-shape search from batched GPU gradients and line searches (h = 0.02 fm), running many starts
   at once so that batches stay full. Confirm winners with m05core in double.
2. Move preparation into C or onto the GPU. It now limits small cores.
3. Tune the GPU kernels. The energy kernel is a direct port: five exponentials per midpoint, and the whole
   intermediate state is copied back on tosh.
