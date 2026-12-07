---
id: task-nuclear-m05-fast-kernel
level: low
status: in-progress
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
