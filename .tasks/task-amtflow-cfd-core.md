---
id: task-amtflow-cfd-core
level: low
status: in-progress
blocked_by: []
---

# GPU CFD core for vortex-knot flows, validated on standard benchmarks

An ILK package `proto/amtflow.ilk/` (following `proto/clebsch.ilk`'s patterns): a float64 reference spec and fast GPU tiers (torch CUDA on tosh's GTX 1080, MPS on cake), batched over many runs. Validate against standard CFD results (e.g. Taylor-Green vortex decay, vortex-ring self-induced speed, trefoil vortex-knot reconnection as in Kleckner and Irvine 2013) before any AMT term is added.

Done when the benchmark receipts pass within published tolerances and the solver's throughput on each host is measured.

## Evidence

2026-12-10, worker: code, benchmark table and limits in [proto/amtflow/SOLVER.md](../proto/amtflow/SOLVER.md); receipts in `proto/amtflow/receipts/`. Taylor-Green Re 1600 passes at 384^3 (fails our 2 % L2 limit at 256^3, under-resolved); thin vortex rings pass in the 2 pi box; the trefoil unties into two unlinked loops at t' = 4.0. Throughput measured on both hosts. Marked gap: no native (c99) tier, so `ilk align proto/amtflow.ilk` fails; `proto/amtflow/check.py` runs the `\ev` lines on the torch tier instead.

Open: the independent tracker check, `bench/trefoil.py --n 256`, runs detached on cake (log `~/ilk-lanes/amtflow/out/trefoil256.log`). Close this task when its receipt passes.
