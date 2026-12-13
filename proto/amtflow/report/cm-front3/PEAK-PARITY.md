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
