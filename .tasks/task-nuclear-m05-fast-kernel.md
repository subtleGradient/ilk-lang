---
id: task-nuclear-m05-fast-kernel
level: low
status: done
blocked_by: []
---

# A fast compiled kernel for M05 Stage 2 O(3) projection

Binyamin's bottleneck is slow Python on slow CPUs. M05 cores need Euler grids of N ≈ 28–48 to
converge (see the [audit](../nuclear/theory/results/m05-final-audit.md)), and that is expensive
in NumPy. Profile M05 Stage 2 at `03af72a` on cake, find the hot loop (probably the rotated-overlap
determinants and the Hamiltonian kernel over the Euler grid), and port it to C (ILK c99 tier
preferred; see `proto/hlike.ilk` and [`nuclear/ilk-machines/README.md`](../nuclear/ilk-machines/README.md)), with a Python binding.

- **Fidelity:** < 1e-9 relative to the Python kernel on all nine cores at grids (6,6,6) and (16,16,16).
- **Speed:** wall time and gas versus Python at N = 32 and 48 on cake and tosh.

Done when the kernel passes fidelity, a speed receipt is committed, and a converged (N = 48) run
of all nine cores is reported with its timing. Note in the results anything to offer Binyamin as
a drop-in.

## Evidence

Done 2026-12-07 (lane `m05-fast`). Full write-up: [m05-fast-kernel.md](../nuclear/theory/results/m05-fast-kernel.md).
Package: [m05core](../proto/m05core.ilk/README.md).

- **Where.** ILK package `proto/m05core.ilk` (c99 tier, x86_64_v3 tier, Python drop-in `m05core.py`). ILK has no
  f64 array type, so the real projections are checked by the package's `golden` hook on a `ptr` column; `vexp` and
  `svd` use the ordinary cell checker with binary64 packed into i32 words.
- **Hot loop.** Not the determinants: the pocket-matrix assembly (upstream L877) is 66–75% of the Python on the
  larger cores.
- **Fidelity** (`ilk check proto/m05core.ilk`, ledger `m05core:*`): PASS on cake (darwin-arm64) and tosh
  (linux-x86_64, both tiers), nine cores at (6,6,6) and (16,16,16) plus two bra≠ket pairs; maximum relative
  difference 4.7e-12 (limit 1e-9); representative counts equal.
- **Speed**, all nine cores, N = 48, loaded hosts: cake Python 1224 s, C 45.8 s on one thread, 9.4 s on all CPUs;
  tosh Python 4107 s (one BLAS thread), C 118 s, 37.1 s. N = 32: cake 593 / 18.7 / 4.0 s; tosh 1498 / 47.9 / 15.8 s.
  Peak memory at N = 48: Python 3.4 GB (cake), C 170 MB. Gas counts are derived, not instrumented.
- **Converged N = 48**, all nine cores, printed and variational winners: 9.6 s and 12.5 s on cake, 37.7 s and
  50.5 s on tosh; E_LOCV4 within 0.015 MeV of the audit's Python values.
- **Drop-in replay** on cake: upstream `main()` output identical except the elapsed-time line.
- **Commands.** `tools/ilk-remote {cake,tosh} --lane m05-fast -- ilk check proto/m05core.ilk`; `bench.py speed`,
  `bench.py converged`, `report.py --write` in `nuclear/theory/results/m05-fast-kernel-work/`.
- **Commits.** `219889c`, `76e8b27`, `f973b29`, `030511e`, `fa4c37b`, `65f9fda`, and the closing commit.
- **Remote lanes** `m05-fast` and `m05-fast-prof` removed from cake and tosh.
- **Not done.** No `ilk build` publication, no gold check, no Windows test. Only `su4_proj_alphasq` is ported.
