# Seed 41 · signed GPU versus split powers

In [PP §13.1](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1874),
Binyamin retains compression in the symmetric diagonals. In defect-free
vacuum with macro plus dynamic load far below Pc, raised skew divergence
relates transverse acceleration to rotation. Lower cyclic closure gives
the change of rotation. Substituting it for solenoidal motion gives a
wave at c. [Raising reverses mixed signs only](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701).
Reading both equations with the same index placement risks a sign error;
even reversing both couplings could pass a speed test. We compare signed
lower planes `(01,02,03,23,31,12)` in the [indexed convention](../../sources/wiki/tensor.md#what-does-the-tensor-tell-us).
The stationary longitudinal mismatch and discrete split are our choices.
This is a synthetic implementation check only.

**Both grids passed both gates at all 61 saves.** The largest relative L²
was 6.005e−15 and the largest peak-normalized entry error was 7.572e−15.
These measure agreement on the same discrete split, not its error against
the [Fourier limit](PEAK-GPU.md).

## Frozen comparison

The [resident replay](PEAK-GPU.md) scored distances to the Fourier limit
and exact-time stencil. Matching those distances need not mean matching
entries. The [parity driver](../../shatter/amt_peak_parity.py) instead tests
the [resident split](../../shatter/amt_gpu.py) against the [modal split
powers](../../shatter/amt_peak_split.py#L18-L37) directly.

* Given only frame zero of `41-transverse.amt`, SHA-256
  `7b0c3075c2b6f98e5f4c080ef0661fd6223696c684a8367ac79c4684f256dc11`,
  share the [equal ±24 lift](../../shatter/amt_peak_space.py#L19-L25).
  Keep all modes. No later archive frames, projection, phase or site adjustment.
* Use the [transit grids](../../../../.tasks/task-tensor-transit.md#L14):
  D4 144³ and D6 96³, period 48, Δct=.05, steps 0,16,…,960. Pin all
  imports and the [verified backend](GPU-ORDER6.md) to `80e50a4`.
  Expand for GPU upload, checking relative L² < 1e−13 against frame zero
  on common nodes. Score that upload at zero and the 60 downloads thereafter,
  taking every third or second node from index zero on each axis.
  Independently evaluate `sample(powers(f, q)(step, True))` with the
  [matching symbol](../../shatter/amt_peak_budget.py#L13-L21), folding
  aliases only after propagation. Neither path uses the other's output.
* At **each** save let G and R be the signed GPU and split-power arrays over
  all six planes and all 48³ common nodes. Require both
  `‖G−R‖₂ / ‖R‖₂ < 1e−12` and `max|G−R| / max|R| < 1e−11`.
  Log both fractions, raw maximum, reference peak and worst plane and
  zero-based common node per save. Report the maxima separately, plus
  both signed vectors at `(42,20,37)`, step 672 (ct=33.6). Preserve misses.

## Results

All errors are fractions except the raw differences. For both grids the
largest peak-normalized error preceded the largest raw error: the reference
peak was smaller at step 912 than at step 960. L² covers the whole array.

| Grid | Maximum | Value | Step (ct) | Plane · common node |
|---|---|---:|---:|---|
| D4 144³ | Relative L² | 5.084903047227279e−15 | 960 (48) | — |
| | Peak-normalized | 5.7524046649910505e−15 | 912 (45.6) | 12 · (38,3,16) |
| | Raw absolute | 2.4616895029578104e−21 | 960 (48) | 23 · (2,17,18) |
| D6 96³ | Relative L² | 6.004579333899296e−15 | 960 (48) | — |
| | Peak-normalized | 7.571996214336715e−15 | 912 (45.6) | 02 · (22,42,24) |
| | Raw absolute | 3.1896084420044747e−21 | 960 (48) | 12 · (0,19,46) |

Relative L² of the upload against the original frame: D4 5.3744e−16,
D6 5.6504e−16. Against the folded split prediction at zero: D4 3.3388e−16,
D6 2.6423e−16.

### Signed mark

At `(42,20,37)`, step 672 (ct=33.6), the reference entries reproduce
the [prior split prediction](PEAK-SPLIT.md#prediction-and-receipt).
Values below are in native units, with differences rounded.

| Grid | Plane | GPU | Split powers | GPU − split |
|---|---|---:|---:|---:|
| D4 | 01 | 1.7094779369703841e-07 | 1.7094779369703818e-07 | +2.382e-22 |
| | 02 | 7.240426405903455e-08 | 7.240426405903479e-08 | −2.382e-22 |
| | 03 | 3.898701445208746e-07 | 3.8987014452087495e-07 | −3.706e-22 |
| | 23 | −5.608400821235282e-09 | −5.608400821235396e-09 | +1.133e-22 |
| | 31 | −2.1061031907890586e-08 | −2.1061031907890378e-08 | −2.084e-22 |
| | 12 | −4.2670708219021986e-08 | −4.2670708219021066e-08 | −9.198e-22 |
| D6 | 01 | 1.7151455686075172e-07 | 1.715145568607519e-07 | −1.853e-22 |
| | 02 | 7.229508378638941e-08 | 7.229508378639004e-08 | −6.353e-22 |
| | 03 | 3.897625734937566e-07 | 3.8976257349375687e-07 | −2.647e-22 |
| | 23 | −5.22774377209994e-09 | −5.227743772099059e-09 | −8.809e-22 |
| | 31 | −2.1282379058398683e-08 | −2.1282379058398107e-08 | −5.757e-22 |
| | 12 | −4.290709856667817e-08 | −4.290709856667869e-08 | +5.162e-22 |

## Receipt

Freeze `201246808dc2cb7d0ca62f2c3146e29392027388`. On tosh, NumPy 2.5.5,
fresh `~/ilk-lanes/cm-peak-parity` via SSH and `git archive`. Only the parity
driver came from the freeze. Verified the other 13 remote blobs against
`80e50a4a1209cf62e4e4164e866132f446e222d8`: `amt_gpu.py`, `amt_gpu.cu`
and sibling Python modules `amt_{peak_budget,peak_gpu,peak_oracle,peak_space,peak_split,record,sample,skew_exact,skew_order4,skew_order6,transverse}`.

```text
Git blob  f95af3d9ee6bd25f002dbc2a6ea1017f2cd5c32e  amt_gpu.py
Git blob  c612d506e47e5f5702b68c4a4c58596129736aa2  amt_gpu.cu
SHA-256   60afd44218b17ae5da4b06568855f8026df80bac911b47b06be90783b1fc96e6  amt_peak_split.py
SHA-256   48f94a2321a4a06e88847eef9b18c9863586a617223af2f97d299d7b99647643  amt_peak_parity.py
SHA-256   08b2fe3e8632d3b84abfaff10a1ba514459f9ad6436a3f6e84f016557469eff5  parity.log
```

From the lane root, with the exclusive GPU lock:

```sh
nice -n 15 timeout 300 flock -x -w 60 ../amtflow-env/gpu.lock \
  systemd-run --user --scope -p MemoryMax=3G -p MemorySwapMax=0 -p CPUQuota=100% \
  env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 ../amtflow-env/.venv/bin/python -B -u \
  proto/amtflow/shatter/amt_peak_parity.py ../cm-front3/random02/41-transverse.amt > parity.log
```

Checked all 122 score rows for step sequence and both thresholds.
