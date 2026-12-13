# Resident skew control · tosh · 2026-12-13

In [PP §13.1](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873)
Binyamin restricts propagation to defect-free weak load. Momentum conservation
uses raised first-index divergence; cyclic closure uses lower indices.
[Raising flips only mixed entries](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701).
Thus for lower triples E = (01,02,03), B = (23,31,12), in ct units we use
B′ = curl E and E′ = −curl B. Combining the equations gives the transverse
wave limit, which alone would miss reversal of both signs
([tensor wiki, archived](../../../TOMBSTONES.md#cell-7-our-writing-off-the-path)). Periodic centered differences
and the half/full/half split come from our [NumPy control](amt_transverse.py).
Only tensor samples feed the [kernel](amt_gpu.cu); this tests numerical
equivalence, not physics.

## Frozen check f8ad908

```sh
tools/ilk-remote --no-merge --lane cm-skew-gpu tosh -- nice -n 10 flock ../amtflow-env/gpu.lock env OPENBLAS_NUM_THREADS=1 ../amtflow-env/.venv/bin/python proto/amtflow/shatter/amt_gpu_check.py
```

[Check](amt_gpu_check.py): max absolute difference **0** for all six ordered
seam impulses, noncontiguous 17×19×23 (0, 9 reverse, 64 forward steps),
and all timed outputs. Invalid inputs and overflow raised as required.
Both runs passed. An overlapping environment probe lost its rsync temporary
file for unrelated golden weights during run 1; run 2 followed a clean sync.

16 steps, seconds, one NumPy call vs three PTX-warm [evolve](amt_gpu.py)
calls including context creation/destruction, validation and both transfers:

| Run | Grid | NumPy | GPU calls | Median speedup |
|---|---|---:|---|---:|
| 1 | 64³ | .37076 | .06743, .07391, .06623 | 5.50× |
| 1 | 128³ | 3.88284 | .16097, .16865, .15710 | 24.12× |
| 2 | 64³ | .43780 | .07017, .07473, .07216 | 6.07× |
| 2 | 128³ | 3.99214 | .16365, .16161, .18156 | 24.40× |

GTX 1080, compute 6.1, driver 580.196.11, 8192 MiB (7197 free before
run 2). Python 3.12.16, NumPy 2.5.5, existing NVRTC 12.6.77, no nvcc on
PATH. Float64, contraction disabled, no fast math. Device storage 48 bytes
per cell (96 MiB at 128³), plus context/module overhead; three planes must
fit signed 32-bit indexing. No capacity sweep. Small grids lose to setup:
run 2 warm single impulses took 58–61 ms vs under 1 ms on CPU. Other CPU
work was active. Nonfinite output rejects the batch at download; replay
from the untouched input is needed to locate the first failing substep.
