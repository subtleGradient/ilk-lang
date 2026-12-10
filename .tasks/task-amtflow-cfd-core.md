---
id: task-amtflow-cfd-core
level: low
status: in-progress
blocked_by: []
---

# GPU CFD core for vortex-knot flows, validated on standard benchmarks

An ILK package `proto/amtflow.ilk/` (following `proto/clebsch.ilk`'s patterns): a float64 reference spec and fast GPU tiers (torch CUDA on tosh's GTX 1080, MPS on cake), batched over many runs. Validate against standard CFD results (e.g. Taylor-Green vortex decay, vortex-ring self-induced speed, trefoil vortex-knot reconnection as in Kleckner and Irvine 2013) before any AMT term is added.

Done when the benchmark receipts pass within published tolerances and the solver's throughput on each host is measured.
