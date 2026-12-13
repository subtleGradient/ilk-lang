# How much slip cost survives a change of frame?

Binyamin starts with ambient capacity. Translation draws on the bulk limit;
slip and rotation draw on the smaller shear limit. In the continuum rest
frame the lower mixed skew entries are −α times slip velocity divided by c.
Thus the slip term alone costs `sum(A₀ᵢ²)/α³` in that frame
([pressure partition](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L156),
[frame and matrix](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L203);
[tensor guide](../../sources/wiki/tensor.md)). Treating recording axes as
comoving would silently supply the missing frame.

Raising indices reverses the mixed signs. The [signed contraction](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701)
therefore differs from display brightness, and the [Pfaffian term](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2298)
retains the squared pairing between the two triples. Our diagnostic uses
both to bound the slip term over timelike frames at each event. A nonzero
null sample can approach zero cost without attaining it. No common boost
across events is assumed. We cannot recover q, the actual frame, rotation
cost or total pressure from this test.

## Frozen before archive analysis

**Pending controls.** Run the [reader](../../shatter/amt_reserve_history.py)
only after the [boost and special-case controls](../../../../.tasks/task-tensor-reserve.md)
pass. These are synthetic skew histories; no evolution or physical claim.

1. Use only [refined seed 41](RANDOM.md#hardware-and-reproduction), in order
   `iid`, `smooth`, `transverse`. Require each pinned SHA-256 and
   [AMTSKEW1](../../shatter/amt_record.py) header and length: 61 frames,
   six lower float64 planes `01 02 03 23 31 12`, 48³, Δx=1, saved Δct=.8.
   Stream every saved frame, steps 0 through 960 by 16. No interpolation.
2. With α=1/137.036 independently maximize the pointwise slip infimum,
   the conditional cost **if** recording axes were comoving, and the sum
   of all six squares divided by its frame mean. First `(step,x,y,z)` in
   lexicographic order wins exact ties. Report step, ct, zero-based site,
   all three values and floor attainment at each winner, plus the total
   number of unattained samples.
3. A floor must be finite, nonnegative and no greater than the conditional
   cost (allow 32 binary64 machine epsilons relative to that cost for the
   comparison only). Unattained floors must be zero. Stop on invalid data,
   undefined arithmetic or failed checks; never adjust the numbers.
4. Report conditional maximum minus maximum floor and all three pairwise
   event matches. Coincidence requires identical step **and** site. Neither
   coincidence nor separation is required. Independently require exact
   brightness peak, site and step agreement with the refined
   [published rows](random.jsonl); preserve discrepancies and stop.
   Brightness never selects the charge samples.

On tosh, stage the reader, `amt_record.py`, `amt_sample.py` and the
controlled `amt_reserve.py` together in `~/ilk-lanes/cm-reserve-history`.
From that directory, after clearance:

```sh
OPENBLAS_NUM_THREADS=1 nice -n 10 ../amtflow-env/.venv/bin/python \
  amt_reserve_history.py ../cm-front3/random02
```

## Archive comparison · 2026-12-13

**None of the three brightness peaks selected the maximum slip floor.**
In `iid` and `smooth` the conditional maximum shared the floor event.
In `transverse` it shared the brightness event instead. The floor there
was `8.064103742206501e-7`, below its maximum one saved frame earlier
at a different site. These are comparisons of synthetic samples only.

| Case | Maximum floor · step (x,y,z) | Conditional maximum · step (x,y,z) | Difference of maxima | Brightness maximum · step (x,y,z) |
|---|---|---|---|---|
| [iid](reserve.jsonl#L1) | 9.189605e-7 · 368 (12,19,3) | 9.380210e-7 · 368 (12,19,3) | 1.906049e-8 | 7.464968 · 672 (30,40,30) |
| [smooth](reserve.jsonl#L2) | 8.128877e-7 · 656 (40,29,19) | 8.169913e-7 · 656 (40,29,19) | 4.103584e-9 | 8.149082 · 64 (16,46,39) |
| [transverse](reserve.jsonl#L3) | 8.301396e-7 · 656 (40,29,19) | 9.531079e-7 · 672 (42,20,37) | 1.229683e-7 | 7.127070 · 672 (42,20,37) |

The table rounds values. All three brightness values, steps and sites
matched the [refined rows](random.jsonl#L25-L27) exactly. Each history
had zero unattained floors. All input and arithmetic checks passed;
no stop condition fired.

Clearance followed controls `6650e32` (5/5) and `3dd8175` (70/70).
The command above ran once on tosh in the specified SSH lane with a
2 GiB address-space limit. The [reader](../../shatter/amt_reserve_history.py)
and recording helpers matched `2548ddf`; [slip_floor](../../shatter/amt_reserve.py)
matched Git blob `db3e92b590a6f6c10e68fadae4f3a7648aa65787`.
[Unmodified stdout](reserve.jsonl) includes the three verified input
SHA-256 hashes, ct and all measurements at each winner. Its SHA-256 is
`5535e9c69adb08bad87bd41ef15e245244ba8a96e4aed1140bb6083b7a7f00fb`.
