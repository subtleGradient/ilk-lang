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

## Results

**The brightest sample still differs from the maximum slip floor.** Both
finite splits reproduce all three Fourier winning events exactly in step
and site. None of the three archived winners matches its Fourier counterpart.
The archive’s conditional and brightness peaks coincided; all three winners
are distinct in each reconstruction.

| History | Max floor | Max conditional | Max C | C at max floor | Floor at max C |
|---|---:|---:|---:|---:|---:|
| [Archive](reserve.jsonl#L3) | 8.301396e−7 | 9.531079e−7 | 7.127070 | 6.111935 | 8.064104e−7 |
| Fourier | 7.824882e−7 | 8.373067e−7 | 6.728092 | 5.119560 | 1.850949e−8 |
| D4 144 | 7.831536e−7 | 8.374119e−7 | 6.728659 | 5.123491 | 1.852445e−8 |
| D6 96 | 7.825038e−7 | 8.374344e−7 | 6.727406 | 5.119403 | 1.854292e−8 |

| Winner | Archive: step / ct / site | Fourier, D4 144 and D6 96: step / ct / site |
|---|---|---|
| Floor | 656 / 32.8 / (40,29,19) | 640 / 32 / (43,20,37) |
| Conditional | 672 / 33.6 / (42,20,37) | 336 / 16.8 / (45,25,37) |
| Brightness | 672 / 33.6 / (42,20,37) | 608 / 30.4 / (43,29,21) |

Every initial maximum absolute error was 3.176374e−22. Marked C was
3.1522751711066617 (Fourier), 3.145994650434978 (D4) and
3.147993080850336 (D6). All checks passed with zero unattained floors.
Agreement concerns only these saved times and common nodes.

## Receipt

Freeze `780fa1d`. On tosh CPU in `~/ilk-lanes/cm-peak-reserve`, stage the
[driver](../../shatter/amt_peak_reserve.py), [lift](../../shatter/amt_peak_space.py),
[split powers](../../shatter/amt_peak_split.py), reserve modules and their
sibling imports from that revision. The raw receipt remains in that lane.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 15 prlimit --as=1073741824 -- \
  ../.venv-ref/bin/python -u amt_peak_reserve.py ../cm-front3/random02/41-transverse.amt > receipt.jsonl
```

SHA-256:

```text
7b0c3075c2b6f98e5f4c080ef0661fd6223696c684a8367ac79c4684f256dc11  41-transverse.amt
3cd1b839850d8c4b55c190a732f210516471630e072d15983810703fc6a80c14  amt_peak_reserve.py
057501e69f02001452bd2b52089e24021844ade86adb54afc3c723ef6f6422f6  receipt.jsonl
```
