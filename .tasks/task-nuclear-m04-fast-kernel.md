---
id: task-nuclear-m04-fast-kernel
level: low
status: in-progress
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
