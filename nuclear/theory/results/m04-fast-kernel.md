# A compiled kernel for M04's Full-K GCM

Task: [fast M04 kernel](../../../.tasks/task-nuclear-m04-fast-kernel.md). Package:
[m04core](../../../proto/m04core.ilk/README.md). Reference: upstream `03af72a`,
[trefoil_04_part2_quantum_gcm_z3_to_z7.py](../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py),
sha256 `7d8d41dd…582f`, imported unmodified. Method and shared code follow the [M05 kernel](m05-fast-kernel.md).

The physics is Binyamin's. The C is ours: the same sums, arranged differently. **Everything below is fidelity and
speed. Nothing here is a prediction or a test against measurement.** Only the configurations upstream's `main()`
builds were computed.

## Summary

- **Fidelity.** Every one of the 165 matrices that a full `main()` solves agrees with the Python to **8.8e-12** or
  better on both hosts, the A = 7, ¹²C, ¹⁴C and ¹⁴N blocks included; the task's limit is 1e-9. The B(E2) results
  agree to 1.0e-10.
- **Printout.** Identical to the same host's Python run apart from the times **and the rounding residuals
  on two lines (cake) or three (tosh)** (`U(N_q)`, `Herm`, `Q2_CM`, `Recip`, all of order 1e-12 or smaller). See [below](#the-printout).
- **Speed**, one full `main()`:

  | host | Python | C, 1 thread | C, all CPUs | peak memory, Python → C |
  |---|---|---|---|---|
  | cake (M4) | 2462 s | 111 s (22×) | 40 s (62×) | 6.8 GiB → 151 MiB |
  | tosh (i7-7700K) | 7906 s | 164 s (48×) | 80 s (99×) | 2.9 GiB → 117 MiB |

- **Drop-in.** Two folders and four added lines; tested on both hosts.
- **Found on the way:** upstream's `AMT_sqrt` B(E2) depends on the choice of orbital basis
  ([draft edge case](../../edge-cases/m04-be2-amt-basis.md), not posted).

## Where the Python spends its time

One full `main()` of the unmodified file on cake, one BLAS thread, with a timer around each function
([data](m04-fast-kernel-work/profile-funcs-cake.json), [script](m04-fast-kernel-work/profile.py)): 2418 s wall,
6.2 GiB peak.

| function, with what it calls | s | share |
|---|---|---|
| `slater_ie_covariant` (13,416 kernel calls in all; 3,155 of them this one) | 2132 | 88% |
| `delta_t_gordon_perp` | 140 | 5.8% |
| `q2_slater_batch` (B(E2)) | 81 | 3.4% |
| `r2_ilam_cov` | 42 | 1.7% |
| `delta_t_box_unified` | 22 | 0.9% |

Of `slater_ie_covariant`'s time, 856 s is the 168 ¹⁴N calls, 406 s ¹³C and 395 s + 28 s ¹⁴C.

Line-level profile of single calls ([raw](m04-fast-kernel-work/profile-lines-cake.txt)), ¹⁴N (7p 7n, 72 rotations,
4.8 s):

| lines | what | share |
|---|---|---|
| L1331, L1326 (`same_3b`) | same-species three-body Gaussians, (rotations × 7⁴ × 7²), complex | 26% |
| L1209, L1204 (`fast_pn_spec`) | proton–neutron three-body Gaussians, same shape | 26% |
| L1187, L1188 (`spec_int`) | spectator three-body Gaussians | 24% |
| L284 (`c3_full_svd`) | the third-order cofactor tensor, (rotations × 7⁶) | 7% |
| L599 (`batch_4center_mw`) | two-body four-centre integrals | 4% |

So three-body Gaussians are about three quarters of the large calls. In `delta_t_gordon_perp`, four lines of
cross products (L1568–1571) are 72–77%.

## What the C does differently

The list is in the [package README](../../../proto/m04core.ilk/README.md#what-differs-from-the-python). The parts
that matter:

- **The three-body Gaussians are shared.** Upstream evaluates them separately in `spec_int`, `fast_pn_spec` and
  `same_3b`. All three are Gaussians from the centre of two packet pairs to a third pair, with different weights.
  The C evaluates each (centre, third) once. Packet pairs with the same positions and widths count once, so in
  ¹²C and ¹⁴N, where protons and neutrons sit in the same packets, this is about 8× fewer exponentials than for
  distinct species.
- **No large cofactor tensor.** Cofactors are applied in the singular-vector basis. This and the sharing take peak
  memory from 6.2 GiB to under 0.2 GiB.
- **The Gordon term** needs two quadrature sums per pair of points instead of a cross product at 30 or 50 nodes.

## Fidelity

### Kernel by kernel

`ilk check proto/m04core.ilk`, evidence keys `m04core:*` in [ledger.json](../../../proto/ledger.json). The reference
is the upstream function called in the same process on arguments recorded from `main()`. The tolerance is 1e-9
times the array's largest magnitude (for V_LS and for Q₂ components that vanish by symmetry, floored at 1e-6 of
the call's Hamiltonian or amplitude).

| column | golden calls | max relative difference, cake (NEON) | tosh (SSE2) | tosh (AVX2) |
|---|---|---|---|---|
| `slater` | 19 | 1.3e-11 | 1.3e-11 | 1.3e-11 |
| `box` | 12 | 2.3e-14 | 2.8e-14 | 2.8e-14 |
| `gordon` | 8 | 3.5e-15 | 4.2e-15 | 4.2e-15 |
| `r2` | 13 | 2.0e-14 | 2.9e-14 | 2.9e-14 |
| `q2` | 6 | 2.2e-13 | 1.9e-13 | (uses SSE2) |

Primitive columns: `vsincos` within 2.3e-16 absolute, and `csvd` (the complex SVD behind the minors, including
rank-deficient matrices) within 5e-14. `csvd` caught a real bug in our first version: on singular matrices V lost
unitarity through underflow. The golden calls had not shown it. The `exp` is M05's, checked there (column `vexp`).

### Every block matrix of a full run

[`fullrun.py`](m04-fast-kernel-work/fullrun.py) records each matrix and result passed through
`solve_hw_spectrum` (33 solves, 165 matrices) and the B(E2) results, for the Python and for the C on the same
host; [`compare.py`](m04-fast-kernel-work/compare.py) gives the largest relative difference. The task asks for
< 1e-9 on the A = 7, ¹²C, ¹⁴C and ¹⁴N blocks.

<!-- tables:fidelity -->

| block | solves | cake c: matrices / energy | cake c-1t: matrices / energy | tosh c: matrices / energy | tosh c-1t: matrices / energy |
|---|---|---|---|---|---|
| 4He | 1 | 5.2e-14 / 5.2e-14 | 5.2e-14 / 5.2e-14 | 5.5e-14 / 5.5e-14 | 5.5e-14 / 5.5e-14 |
| 8Be | 7 | 6.3e-12 / 1.3e-13 | 6.3e-12 / 1.3e-13 | 8.8e-12 / 1.8e-13 | 8.8e-12 / 1.8e-13 |
| 2H | 1 | 1.1e-13 / 1.9e-13 | 1.1e-13 / 1.9e-13 | 1.1e-13 / 7.1e-14 | 1.1e-13 / 7.1e-14 |
| 3H | 1 | 3.4e-13 / 1.7e-13 | 3.4e-13 / 1.7e-13 | 3.4e-13 / 5.7e-14 | 3.4e-13 / 5.7e-14 |
| 3He | 1 | 9.3e-13 / 1.7e-14 | 9.3e-13 / 1.7e-14 | 7.0e-13 / 1.4e-13 | 7.0e-13 / 1.4e-13 |
| 7Li | 2 | 4.8e-12 / 8.3e-14 | 4.8e-12 / 8.3e-14 | 1.1e-12 / 5.3e-14 | 1.1e-12 / 5.3e-14 |
| 7Be | 2 | 1.7e-12 / 3.4e-14 | 1.7e-12 / 3.4e-14 | 2.4e-12 / 5.3e-14 | 2.4e-12 / 5.3e-14 |
| 6Li | 3 | 7.7e-13 / 4.7e-13 | 7.7e-13 / 4.7e-13 | 1.0e-12 / 1.7e-12 | 1.0e-12 / 1.7e-12 |
| 9Be | 1 | 5.0e-13 / 3.8e-14 | 5.0e-13 / 3.8e-14 | 3.0e-13 / 1.1e-13 | 3.0e-13 / 1.1e-13 |
| 10B | 3 | 9.2e-13 / 1.5e-13 | 9.2e-13 / 1.5e-13 | 9.3e-13 / 4.1e-13 | 9.3e-13 / 4.1e-13 |
| 12C | 6 | 8.7e-12 / 3.6e-12 | 8.7e-12 / 3.6e-12 | 6.4e-12 / 9.5e-12 | 6.4e-12 / 9.5e-12 |
| 13C | 1 | 6.1e-13 / 1.6e-13 | 6.1e-13 / 1.6e-13 | 5.4e-13 / 1.9e-13 | 5.4e-13 / 1.9e-13 |
| 14C | 1 | 4.2e-13 / 6.3e-14 | 4.2e-13 / 6.3e-14 | 5.1e-13 / 1.8e-13 | 5.1e-13 / 1.8e-13 |
| 14N | 3 | 3.0e-13 / 2.1e-13 | 3.0e-13 / 2.1e-13 | 2.1e-13 / 1.5e-13 | 2.1e-13 / 1.5e-13 |
| B(E2) results | | 7.4e-11 | 7.4e-11 | 1.0e-10 | 1.0e-10 |

<!-- /tables -->

- **Threads.** One thread and all threads give bit-identical matrices, results and printouts on both hosts
  ([`bits.py`](m04-fast-kernel-work/bits.py)).

### The printout

The task asks for output identical to upstream's apart from elapsed time. **That holds for every physics number,
but not for the rounding residuals.** These lines differ, C against Python on one host
([cake](m04-fast-kernel-work/runs/cake/compare-c.json), [tosh](m04-fast-kernel-work/runs/tosh/compare-c.json)):

| residual (differences of nearly equal numbers) | cake Python | cake C | tosh Python | tosh C |
|---|---|---|---|---|
| `U(N_q)`, MeV | 2.92e-13 | 7.74e-13 | 4.41e-13 | 3.84e-13 |
| `Herm`, MeV | 1.93e-13 | 1.11e-12 | 7.93e-13 | 4.28e-13 |
| `Q2_CM` | 2.41e-14 | 7.99e-15 | 4.43e-15 | 7.11e-15 |
| `Recip`, ¹²C | 1.51e-14 | 1.51e-14 | 1.07e-14 | 3.46e-14 |
| `Recip`, ⁶Li | 1.08e-13 | 1.95e-14 | 7.28e-14 | 7.99e-14 |

The unmodified Python differs from itself between cake and tosh in the same lines, so no port that reorders
arithmetic can reproduce them. We kept the C kernels in those checks: they test the kernels' own orbital
invariance and Hermiticity. No other line differs, on either host.

## Speed

[`fullrun.py`](m04-fast-kernel-work/fullrun.py): one process per run, one run each, timing the whole of `main()`
(engine setup and solves included). Python has one BLAS thread. C "all CPUs" lets each kernel call use up to one
thread per CPU. Every run, Python or C, also copies the solved matrices out for the comparison. **Both
hosts were shared with other workers' jobs**; the load column is the 1-minute load when the run started. Stage
columns are seconds in each of `main()`'s four printed stages.

<!-- tables:speed -->

#### cake (Apple M4, 10 CPUs)

| run | wall s | CPU s | speed-up | peak RSS MiB | stage 1 | stage 2 | stage 3 | stage 4 | load before |
|---|---|---|---|---|---|---|---|---|---|
| upstream Python, 1 BLAS thread | 2462.1 | 2453 | — | 6982 | 18.3 | 273.1 | 290.6 | 1880.1 | 17 |
| C kernels, 1 thread (c99) | 111.4 | 111 | 22× | 115 | 0.4 | 6.9 | 4.7 | 99.4 | 8 |
| C kernels, all CPUs (c99) | 40.0 | 180 | 62× | 151 | 0.4 | 7.0 | 4.1 | 28.5 | 8 |

#### tosh (Intel(R) Core(TM) i7-7700K CPU @ 4.20GHz, 8 CPUs)

| run | wall s | CPU s | speed-up | peak RSS MiB | stage 1 | stage 2 | stage 3 | stage 4 | load before |
|---|---|---|---|---|---|---|---|---|---|
| upstream Python, 1 BLAS thread | 7905.9 | 7835 | — | 3009 | 78.7 | 1136.1 | 1081.9 | 5609.2 | 9 |
| C kernels, 1 thread (x86_64_v3) | 164.2 | 164 | 48× | 96 | 0.7 | 22.5 | 8.6 | 132.4 | 4 |
| C kernels, all CPUs (x86_64_v3) | 79.8 | 228 | 99× | 117 | 0.9 | 14.9 | 6.3 | 57.7 | 5 |

<!-- /tables -->

- **Load matters for the all-CPU numbers.** On tosh (4 cores, 8 threads) the recorded C run took 80 s starting at load 5,
  while the later drop-in and replay runs of the same `main()` took 158 s and 140 s at a higher load (9.5 for the
  replay). The one-thread column is the steadier comparison.

Self time by kernel in the same runs:

<!-- tables:functions -->

| function (self time, s) | cake py | cake c-1t | cake c | tosh py | tosh c-1t | tosh c |
|---|---|---|---|---|---|---|
| `slater_ie_covariant` | 1858.9 | 99.0 | 25.4 | 5741.7 | 130.7 | 51.6 |
| `delta_t_gordon_perp` | 136.6 | 1.6 | 1.6 | 679.1 | 4.9 | 3.5 |
| `q2_slater_batch` | 86.0 | 2.0 | 2.0 | 204.9 | 5.8 | 3.9 |
| `delta_t_box_unified` | 19.2 | 2.7 | 4.7 | 64.2 | 7.0 | 8.3 |
| `r2_ilam_cov` | 10.6 | 3.6 | 3.5 | 30.2 | 7.6 | 6.1 |
| Python helpers of those (`batch_4center_mw`, `c3_full_svd`, `det_and_minors`) | 348.0 | 0.0 | 0.0 | 1175.4 | 0.0 | 0.0 |
| everything else | 2.8 | 2.4 | 2.8 | 10.4 | 8.3 | 6.4 |

<!-- /tables -->

- **AVX2 tier.** On tosh the 4-lane tier is 1.4–1.8× faster than the base tier on three large `slater` calls, one
  thread ([`tier-tosh.txt`](m04-fast-kernel-work/tier-tosh.txt)).
- **Where the C spends its time** (¹⁴N call, cake, temporary timers, not committed): three-body Gaussians 61%,
  third-order cofactor densities 16%, four-centre integrals 11%, the quadruple loop 10%.

## For Binyamin

1. **A drop-in is available.** Copy the folders `proto/m04core.ilk/` and `proto/m05core.ilk/` beside the script
   and change its last lines to:

   ```python
   if __name__ == "__main__":
       import sys
       sys.path.insert(0, "m04core.ilk")
       import m04core
       m04core.install(sys.modules[__name__])
       main()
   ```

   It needs gcc or clang and compiles itself on first use. Linux and macOS are tested; Windows is not, and MSVC
   will not build it. [`dropin.sh`](m04-fast-kernel-work/dropin.sh) follows exactly these steps in an empty
   directory.
2. **From another script** (for example #110's ¹¹B/¹¹C work): `m04core.install(module)` replaces
   `slater_ie_covariant`, `delta_t_box_unified`, `delta_t_gordon_perp`, `r2_ilam_cov` and `q2_slater_batch` on the
   imported module, with the same arguments and returns. Up to 8 protons and 8 neutrons; larger calls fall back to
   the Python. If a copy of the script changes any of those five functions, the C will not follow.
3. **Python-only changes that would help, none of them timed:**
   - In `pair_l2`, use (m×u)·(m×v) = (m·m)(u·v) − (m·v)(u·m). With m = dm/den, only Σ_t w_t·ja_t/den and
     Σ_t w_t·ja_t/den² are needed per quadruple; no cross product per quadrature node.
   - `spec_int`, `fast_pn_spec` and `same_3b` can share one Gaussian array per (centre, third pair).
   - Smaller rotation chunks than 72 or 98 would lower the 6.2 GiB peak.
4. **One physics question** came out of the port: the `AMT_sqrt` B(E2) depends on the arbitrary orbital basis
   ([draft edge case](../../edge-cases/m04-be2-amt-basis.md)).

## Limits

- Fidelity to the Python is not physical accuracy. Faster code changes nothing about the
  [audit's M04 findings](m05-final-audit.md#m04-at-03af72a).
- The kernels match the `03af72a` functions. If upstream changes them, the golden check will fail on the new file
  hash and the C must be updated by hand.
- The binding restates `df_mats` (nested inside `delta_t_box_unified`) and the quadrature of
  `delta_t_gordon_perp`; the rest of the surrounding code (`prep_config`, `orb_f_mats`, the solves, the B(E2)
  sums, `batch_euler_states`) is the Python.
- gold was not checked and is not a target.
- **Proposed follow-up (general work):** M05's vector `exp` and thread pool, which m04core includes from
  `m05core.ilk`, name no model. Moving them to `proto/common.ilk` and repointing both packages would be cleaner.
  The thread pool starts its threads anew on every call, which a persistent pool would avoid for M04's many small
  calls.

## Hosts and commands

| host | what | notes |
|---|---|---|
| cake | Apple M4, 10 CPUs, macOS, Python 3.14.10, NumPy 2.5.4 (Accelerate), Apple clang 21 | tier `c99` (NEON) |
| tosh | i7-7700K, 8 CPUs, Linux, Python 3.12.16, NumPy 2.5.5 | tiers `x86_64_v3` (used) and `c99` |

Wall time and peak memory of every full run are in the speed tables. From the repository root, on a host, with
`W=nuclear/theory/results/m04-fast-kernel-work` and `D` an output directory:

```sh
tools/ilk-remote HOST --lane NAME -- ilk check proto/m04core.ilk          # fidelity, kernel by kernel
ilk-python $W/profile.py funcs D/funcs.json                              # the Python's function profile
ilk-python $W/profile.py lines slater:2987 gordon:508                    # line profile of single calls
ilk-python $W/fullrun.py py D && ilk-python $W/fullrun.py c D            # a full run each way
M04CORE_THREADS=1 ilk-python $W/fullrun.py c D                           # C on one thread
ilk-python $W/compare.py D/py D/c && ilk-python $W/bits.py D/c D/c-1t     # block fidelity, thread identity
bash $W/dropin.sh D/py.txt                                               # the drop-in instructions
ilk-python $W/q2-basis.py                                                # the basis dependence of AMT_sqrt
python3 $W/report.py --write                                             # rebuild the tables here
```

The run records are in [`runs/`](m04-fast-kernel-work/runs). Their matrix dumps (`*.npz`) are not tracked.
