# Seed 41 · resident full-grid replay

In [PP §13.1](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873)
Binyamin retains compression in symmetric diagonals. In defect-free vacuum
with macro plus dynamic load far below Pc, raised skew divergence couples
transverse momentum to rotation. Lower cyclic closure gives rotation's
change, so substitution yields a wave at c for solenoidal slip.
[Raising flips only mixed signs](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701).
Reversing both first-order signs could preserve speed but reverse travel.
We test signed lower planes in the [indexed convention](../../sources/wiki/tensor.md).
Keeping the longitudinal mismatch stationary is our numerical extension.
This is a synthetic regression, not evidence for a physical peak.

**D4 passed both frozen gates.** Across 61 times the worst common-grid
relative L² was 0.496485% at ct=48. Site concentration at ct=33.6 was
3.145994650× versus 3.152275171× in the Fourier limit (0.199238% error).
The protocol was frozen in `9478715` and run after [D4 verification](GPU-ORDER4.md)
at `fb77e53`.

## Protocol

* [Driver](../../shatter/amt_peak_gpu.py): use only frame zero of
  `41-transverse.amt`, SHA-256
  `7b0c3075c2b6f98e5f4c080ef0661fd6223696c684a8367ac79c4684f256dc11`.
  Apply [equal Nyquist splitting](PEAK-SPACE.md) independently per axis,
  zero-pad the normalized series, inverse transform at 144³. Require
  relative L² below 1e−13 on original nodes at initialization. No projection,
  filtering or rescaling.
* Advance six float64 planes `(01,02,03,23,31,12)` on the periodic box
  of side 48 with [resident samples](../../shatter/amt_gpu.py), order 4,
  dx=1/3, Δct=.05, 960 steps, stride 16. One device state: 143,327,232
  bytes plus CUDA overhead. Download full frames, retain every third node
  starting at zero in each axis for scoring, discard each frame in turn.
* Compare to the unprojected Fourier limit of the same signed series at
  all 61 times ct=.8j, j=0…60. Require **both** worst relative L² over
  the six planes on 48³ nodes <1% (limit norm denominator) and
  `abs(C_gpu/C_limit − 1) < 1%` at (42,20,37), ct=33.6. C is the local
  sum of six squares divided by that frame's own common-grid mean sum.
  No phase or site adjustment. Compare separately with exact-time D4
  to distinguish the split discrepancy from spatial error.
* Report all discrepancies as fractions. `gpu_stream` sums wall time in
  generator calls, including setup, compilation, transfers, finite checks,
  host copies and teardown; it is not kernel-only time. Input hash/read,
  expansion, common-node copies and oracle/scoring are timed separately.
  Report total time and Linux peak RSS. Optional `--order 6` selects 96³,
  dx=1/2 and every second node only after separate D6 backend verification.

## D4 result and receipt

Relative L² fractions, normalized by the second member of each pair:

| Comparison | ct=33.6 | Maximum (all at ct=48) |
|---|---:|---:|
| GPU / Fourier limit | 0.003477050 | 0.004964854 |
| GPU / exact-time D4 | 0.001832645 | 0.002614558 |
| Exact-time D4 / Fourier limit | 0.004744249 | 0.006775663 |

Initial round trip: 5.3744e−16. The site error fraction was 0.001992377.
Exact-time D4 gave 3.147413751×, reproducing the [spatial budget](PEAK-BUDGET.md).
Time splitting partly offset spatial error in the endpoint field but
increased the site discrepancy. The smaller combined field error does
not imply a more accurate spatial stencil.

On tosh (GTX 1080, driver 580.196.11, NumPy 2.5.5), the GPU stream took
7.0871 s. Input took 0.5818 s, lift/expansion/check 0.6120 s, common-node
copies 0.1117 s, oracle/scoring 3.9652 s. Total 12.3609 s; peak host RSS
753,444 KiB. Device state 143,327,232 bytes, excluding CUDA overhead.
Full stdout `~/ilk-lanes/cm-peak-gpu/d4.log` SHA-256:
`fc499d2594ff7edfe4b08c122d663c56218956bb411d9f822caa60fc76108824`.

Extracted with `git archive` into a fresh `~/ilk-lanes/cm-peak-gpu`
on tosh. Under `proto/amtflow/shatter`, only `amt_peak_gpu.py` came from
`9478715`; `amt_gpu.py`, `amt_gpu.cu` and sibling Python dependencies
`amt_{skew_order4,skew_exact,transverse,record,sample,peak_oracle,peak_budget,peak_space}`
came from `fb77e53`. Verified remote Git blob IDs in replay, driver,
kernel order:

```text
e3f8be0c8f78599a9a01c3c63c266677baad5bca
191752d21a0f52c98c7daa246d18b7dad87205a3
37eeda005649ac13fb97ea0143f871736eed6257
```

From that lane, exclusive lock, 3 GiB host memory ceiling and one CPU quota:

```sh
nice -n 15 timeout 300 flock -x -w 60 ../amtflow-env/gpu.lock systemd-run --user --scope -p MemoryMax=3G -p MemorySwapMax=0 -p CPUQuota=100% env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 ../amtflow-env/.venv/bin/python -u proto/amtflow/shatter/amt_peak_gpu.py ../cm-front3/random02/41-transverse.amt > d4.log
```
