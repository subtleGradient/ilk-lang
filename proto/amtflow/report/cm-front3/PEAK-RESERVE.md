# Do the slip floor and brightness peak together after spatial refinement?

Binyamin subtracts translation against bulk capacity and slip and rotation
against shear capacity. Only in the [comoving matrix](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L203)
can we read the mixed entries directly as normalized slip. Raising changes
only mixed signs, so the [contraction](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701)
is a difference of squares. With the [Pfaffian pairing](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2298)
it gives [our lower bound](../../sources/wiki/tensor.md#L14) on slip cost,
not the remaining pressure or the rest frame.

In [defect-free weak load](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873),
raised skew divergence and lower cyclic closure couple slip and rotation.
Eliminating rotation gives waves at c for divergence-free slip. Reversing
both first-order signs preserves that speed but changes signed samples.
We use the [indexed convention](../../sources/wiki/tensor.md#L20) and retain
the lifted longitudinal mismatch as a numerical control.

## Frozen before scoring

Use only frame zero of the hash-checked transverse seed 41 recording
to construct the [chosen Fourier limit](PEAK-SPACE.md#frozen-before-execution)
and the [finite split powers](PEAK-SPLIT.md#frozen-before-running) D4 144
and D6 96, Δct=.05. Keep the same cosine extension, no reprojection.
Compare with the already known [archive row](reserve.jsonl#L3) separately.
These are synthetic reconstructions, not additional recordings.

* Stream steps 0…960 by 16 on the same 48³ nodes. Independently maximize
  slip floor, conditional cost if axes were comoving, and brightness C
  (six squares divided by their simultaneous spatial mean).
  First lexicographic `(step,x,y,z)` wins ties. Compare all pairs within
  each history and each winner against its Fourier counterpart by exact
  step **and** site. No neighborhood or time search around a winner.
* Stop on initial absolute error above 1e−21 in any plane or absolute C
  error above 1e−6 at step 672, (42,20,37) against the respective
  [4d2860c values](PEAK-SPLIT.md#L56-L67). Apply the [frozen checks](RESERVE.md#L31-L40)
  via [peaks](../../shatter/amt_reserve_history.py#L40-L70) and
  [slip_floor](../../shatter/amt_reserve.py), including unattained counts.
  The archive brightness gate belongs only to the recorded history.
