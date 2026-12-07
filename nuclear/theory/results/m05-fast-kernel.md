# A compiled kernel for the M05 Stage 2 O(3) projection

Task: [fast M05 kernel](../../../.tasks/task-nuclear-m05-fast-kernel.md). Package:
[m05core](../../../proto/m05core.ilk/README.md). Reference: upstream `03af72a`,
[trefoil_05_supernucleon_periodic_ladder.py](../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_05_supernucleon_periodic_ladder.py),
sha256 `f49585c1…94ff`, imported unmodified. Context: the [final-M05 audit](m05-final-audit.md).

The physics is Binyamin's. The C is ours: the same sums, arranged differently. **Everything below is fidelity,
speed and numerical convergence. Nothing here is a prediction or a test against measurement.** No nucleus outside
M05's nine cores was computed.

## Summary

- **Fidelity.** The C kernel agrees with the Python to better than 5e-12 relative on all nine cores at (6,6,6)
  and (16,16,16), and on two bra ≠ ket (GCM) pairs. The representative counts are identical.
- **Speed.** All nine cores at N = 48 on cake: Python 1224 s, C on one thread 45.8 s (27×), C on all CPUs 9.4 s
  (130×). Peak memory falls from 3.4 GB to 170 MB.
- **Converged.** All nine at N = 48 reproduce the audit's numbers. This takes about 10 s on cake.
- **Drop-in.** With one line, the upstream `main()` runs on the kernel and prints the author's output exactly.

## Where the Python spends its time

Line-level profile of the unmodified function on cake ([raw](m05-fast-kernel-work/profile-cake.txt),
[script](m05-fast-kernel-work/profile.py)). The task guessed the determinants and the Hamiltonian kernel. It is
mostly one line of the Hamiltonian kernel.

| case | `k_all5 +=` (L877) | exchange contractions `ex_sub` (L889–899) | dedup key and SVD (L728–740) |
|---|---|---|---|
| ¹⁶O, N = 16 | 14% | < 6% | 49% |
| ²⁸Si, N = 6 | 72% | 8% | < 4% |
| ⁴⁰Ca, N = 6 | 75% | 15% | < 4% |
| ⁵⁶Ni, N = 6 | 66% | 28% | < 4% |

- **L877** builds a (quadruples × N_α² × 5) array in five passes. For ⁵⁶Ni that is about 38,000 × 196 × 5 doubles
  (300 MB) per rotation.
- **`ex_sub`** forms the full (quadruples × N_α²)(N_α² × N_α²) product and then reads one entry per row from each
  of four columns.

## Fidelity

`ilk check proto/m05core.ilk`, evidence keys `m05core:*` in [ledger.json](../../../proto/ledger.json). The
tolerance is 1e-9 relative on each of the four accumulators (norm, H_C3, H_LOCV4, r²). The reference is the
upstream function, called in the same process.

| cell | host | cases | result | max relative difference |
|---|---|---|---|---|
| `proj` c99 | cake (M4, NumPy on Accelerate) | 20 | PASS | 4.7e-12 |
| `proj` c99 | tosh (i7-7700K) | 20 | PASS | 1.5e-12 |
| `proj` x86_64_v3 (AVX2) | tosh | 20 | PASS | 1.4e-12 |
| `vexp` (the kernel's exp) | both | 16 | PASS | within 4.5e-16 relative |
| `svd` (det and singular values) | both | 12 | PASS | within 1e-10 relative |

The 20 `proj` cases are the nine printed winners on (6,6,6) and (16,16,16), plus ¹⁶O and ²⁸Si bra ≠ ket pairs.
The N = 32 and N = 48 timing runs below also compare against Python; the largest difference there is 1.3e-12.

Gold was not checked: it is not a target for this kernel.

## Speed

[`bench.py`](m05-fast-kernel-work/bench.py) `speed`: one process per run, one run each, timing only the projection
call (not engine setup or grid construction). Cores are the nine printed winners at their printed scales. Raw:
[`speed-cake.json`](m05-fast-kernel-work/speed-cake.json),
[`speed-tosh.json`](m05-fast-kernel-work/speed-tosh.json).

**Both hosts were shared with other workers' jobs, with load averages above the CPU count.** The "all CPUs"
columns are therefore pessimistic. The one-thread columns are the steadier comparison. Python was left at its
default thread settings; its CPU time is within a few percent of its wall time, so it ran on about one core.

<!-- tables:speed -->

## Gas (operation counts)

Dominant terms only, derived from the C kernel's own counters (rows, centres, lanes). Nothing was instrumented in
Python, and the rotation screen is excluded from both. The formulas are `gas()` in
[`report.py`](m05-fast-kernel-work/report.py).

<!-- tables:gas -->

The measured speedup is smaller than the multiply-add ratio at large N_α. After the rearrangement the C cost is
mostly `exp`, and that count falls by only about 3×.

## Converged runs

All nine cores with the C kernel on `euler_grid_o3(48,48,48)` (221,184 rotations), with N = 40 beside it. Two
sets: the printed winners, and the audit's variational winners (scale minimised,
[audit §3](m05-final-audit.md)). Energies in MeV, radii in fm.

<!-- tables:converged -->

- **Agreement with the audit.** These match the audit's Python values to the digits it prints, for example
  ⁵²Fe −479.274 against −479.27 and ⁵⁶Ni −510.292 against −510.29.
- **Convergence.** N = 40 → 48 changes E_LOCV4 by ≤ 0.002 MeV except for ⁵⁶Ni (0.05 MeV printed, 0.01
  variational). ⁵⁶Ni is the one core where a still finer grid might show in the second decimal.

## Drop-in replay of `main()`

`python3 proto/m05core.ilk/m05core.py replay` runs the upstream `main()` with only `su4_proj_alphasq` replaced.
The printout equals `trefoil_05_Output.txt` except for the elapsed-time line (the author's capture also ends with an
exit-code line)
([`replay-cake.txt`](m05-fast-kernel-work/replay-cake.txt)).

| cake, `main()` | wall s |
|---|---|
| upstream Python (two runs, load 36–40) | 52.3, 51.3 |
| with the kernel (load 40–49) | 54.3, 46.0, 16.7 |

- The kernel takes **0.8 s** of the run (99 calls) in both runs that timed it. The 54.3 s run did not time it,
  and its file was overwritten by the 46.0 s run.
- The rest of `main()` is other upstream code. Its wall time varied from 16 to 54 s under changing load, so we
  claim no ratio for the whole program. The 16.7 s run had `VECLIB_MAXIMUM_THREADS=1`
  ([`replay-1blas-cake.txt`](m05-fast-kernel-work/replay-1blas-cake.txt)).
- The `main()` grids are small ((6,6,6) and below), so the projection is not its cost on a fast machine. The
  kernel matters for converged grids.

## Hosts, wall time, memory

<!-- tables:hosts -->

## For Binyamin

1. **A drop-in is available.** Put `proto/m05core.ilk/` beside the script, then:

   ```python
   import m05core
   m05core.install(sys.modules[__name__])   # before main()
   ```

   It needs gcc or clang and compiles itself on first use. Linux and macOS are tested; Windows is not, and MSVC
   will not build it. At N = 48 all nine printed cores take about 10 s on an M4 mini instead of about 20 minutes.
2. **Converged defaults are now cheap.** The audit's suggestion (N ≥ 40, and minimise the scale) costs seconds per
   core with the kernel.
3. **Two Python-only changes would help without any C.** We have not timed either.
   - In `ex_sub`, compute only the four entries per row that are read, not `km_sub @ m_ex_mat`.
   - The pocket matrix depends on (i,j,k,l) only through the centre of {i,j} and {k,l}, so rows that share a
     centre can share it. This cuts the L877 work by about 3.5× at N_α = 14.

## Limits

- Fidelity to the Python is not physical accuracy. A faster kernel does not change anything the audit found
  about the cores.
- Only `su4_proj_alphasq` is ported. `prep_su4_cfg`, the engine and Stages 3–4 are still the Python.
- The kernel matches the 03af72a function. If upstream changes `su4_proj_alphasq`, the golden check will fail on
  the new file hash, and the C must be updated by hand.
