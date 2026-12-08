---
id: task-nuclear-m04-fast-kernel
level: low
status: done
blocked_by: []
---

# A fast compiled kernel for M04's Full-K GCM

M04 at `03af72a` takes about 36 min and 6.2 GiB for one full run on cake (see the
[final-M05 audit](../nuclear/theory/results/m05-final-audit.md), M04 section). It is the engine
for Binyamin's ¹¹B/¹¹C Full-K work (#110), the A=14 states and the Hoyle block, and his stated
bottleneck is slow CPUs. Repeat the M05 success ([m05-fast-kernel](../nuclear/theory/results/m05-fast-kernel.md),
`proto/m05core.ilk`):

- profile M04's main stages on cake with one BLAS thread
- find the dominant lines (measure them; don't guess)
- port the hot kernel to a C ILK package (`proto/m04core.ilk`) with a Python drop-in
- **fidelity:** < 1e-9 relative on the A=7, ¹²C, ¹⁴C and ¹⁴N blocks, plus printed output identical
  to the upstream `main()` apart from elapsed time
- **speed:** full M04 wall time and peak memory, Python vs C, on cake and tosh

Note anything to offer Binyamin as a drop-in in a "For Binyamin" section.

Done when fidelity passes, a speed receipt is committed, and the drop-in instructions are written.

## Evidence

Results: [m04-fast-kernel](../nuclear/theory/results/m04-fast-kernel.md). Package:
[m04core](../proto/m04core.ilk/README.md). Upstream M04 at `03af72a`, sha256 `7d8d41dd…582f`, unmodified.

- **Profile** (cake, one BLAS thread, 2418 s, 6.2 GiB): `slater_ie_covariant` with its callees 88%, mostly the
  three-body Gaussian lines (L1187/8, L1204/9, L1326/31). Gordon 5.8%, `q2_slater_batch` 3.4%.
- **Ported:** five functions (the four Hamiltonian kernels and `q2_slater_batch`). M05's vector `exp` and thread pool
  are included from `m05core.ilk`, not copied; `m05core` and `common.ilk` are unchanged.
- **Fidelity:** `ilk check proto/m04core.ilk` passes all 19 `m04core:*` records (cake c99; tosh c99 and
  x86_64_v3). All 165 matrices solved by a full run agree with the same host's Python to ≤ 8.8e-12, the A = 7, ¹²C,
  ¹⁴C and ¹⁴N blocks included; B(E2) to ≤ 1.0e-10. One thread and all threads are bit-identical.
- **Deviation from "output identical apart from elapsed time":** every physics number is identical, but the
  rounding residuals `U(N_q)`, `Herm`, `Q2_CM` and `Recip` (all about 1e-12 or smaller) differ. The unmodified
  Python differs from itself between cake and tosh in those same lines, so we judged the criterion met in substance
  and did not route those checks around the C.
- **Speed**, full `main()`, shared hosts:

  | host | Python | C 1 thread | C all CPUs | peak memory |
  |---|---|---|---|---|
  | cake | 2462 s | 111 s | 40 s | 6.8 GiB → 151 MiB |
  | tosh | 7906 s | 164 s | 80 s | 2.9 GiB → 117 MiB |

- **Drop-in:** "For Binyamin" in the results; `m04-fast-kernel-work/dropin.sh` follows it on both hosts.
- **Commands:** listed under "Hosts and commands" in the results.
- **Commits:** `git log --grep 'm04' lane/nuclear` (from `ab227b7`).
- **Found on the way** (draft, not posted):
  [AMT B(E2) basis dependence](../nuclear/edge-cases/m04-be2-amt-basis.md).
- **Proposed follow-up:** move M05's vector `exp` and thread pool to `proto/common.ilk` and repoint both packages;
  give the pool persistent threads.
- gold was not checked.
