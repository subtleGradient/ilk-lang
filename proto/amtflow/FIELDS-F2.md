# Occupied-field controls · F2

**Scoped instrument pass, 2026-12-12.** A stationary pattern can lose
all its original material. Conversely, identical observations of a moving
pattern can hide a replacement. Both statements concern manufactured data.
Keep physical panels A and B at N0.

[F1 failed](FIELDS-F1.md) because positive samples touched across a gap.
The [F2 freeze](FIELDS-F2-FREEZE.md) added a competing-peak veto and
retained the bounds, with fresh random translation, orientation, direction,
order winding and noise. The same author supplied reader and scorer.
Recipes were shuffled and the reader saw only sampled fields and times.
No per-case tuning or physical evolution.

## Results

16 random blocks × 10 histories each. Counts per grid and proposal;
grids and schedules paired, not independent replications.

| Grid | Full proposal | Raw false links | Certified true links | Confirmed breaks | Abstentions | False decisions |
|---|---|---:|---:|---:|---:|---:|
| 16³ | overlap | 5 | 64/64 | 16/16 | 80 | 0 |
| 16³ | centre | 1 | 64/64 | 16/16 | 80 | 0 |
| 32³ | overlap | 0 | 64/64 | 16/16 | 80 | 0 |
| 32³ | centre | 0 | 64/64 | 16/16 | 80 | 0 |

* Full coverage exceeded the 70% continuation and 90% break minima.
  Abstentions include all 16 splits plus 64 controls without localized
  endpoint pairs. At half cadence **and** with just tick 3 absent, both
  proposals made 32 raw false links per grid per schedule. Certification
  abstained on all 160 histories each time, missing 64 genuine continuations
  and 16 breaks. Slow, split and replacement inputs matched byte for byte.
* Knot classes, order winding and normalization passed every schedule.
  Full winding displacement was within 0.01 of a signed period. Stationary
  supports retained all material with zero drift and none with unit drift.
  Stationary net transfer was zero within 1e-10; dispersal exported >0.8
  of unit energy. Maximum paired grid differences: 0.01159 length units
  in participation radius and 0.11432 energy units in cumulative net flow.
  Thus exact class agreement does not imply accurate flow. These are finite
  challenges, not population error estimates.

**Domain.** [F1 measurement definitions and uncertainty](FIELDS-F1.md#what-a-decision-means)
apply, plus the [knot veto](shatter/fields_f2.py). Full occupancy, known
zero excess background, isolated compact unimodal lobes, periodic grids,
trusted affine knot law, uniform material drift and nonsingular sampled
order waves only. The veto flags ambiguity, not a proof of resolved spatial
separation. No guarantee for noisy tails, unknown interpolation, competing
objects or hidden between-knot events. Spin, physical charge, local energy
current and stability are unknown. A physical application needs the law's
own excess and flux balance and validated space-time resolution.

## Replay

Cake, NumPy 2.5.4, exit 0. [960 receipts plus summary](shatter/fields_f2.jsonl)
SHA-256 `f24804831c1e35e4a72dcd6b7b8bc04afc9d68acb2516c06bbd5797b02dc82e4`.
Run the [scorer](shatter/fields_f2_check.py) from the freeze:

```sh
tools/ilk-remote --lane amt-fields --no-merge --fetch proto/amtflow/shatter/fields_f2.jsonl cake -- \
  nice -n 15 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/fields_f2_check.py 5a8623c7bbea30c76b402e182ea46cac6870271b
```

**Draft for Binyamin, unsent.** We tested manufactured energy and material
fields, not AMT dynamics. The same localized profile persisted while all
its material changed. Missing one sample could also conceal dispersal and
reformation. Which observable and transport law, if any, should identify
a continuous structure in the occupied medium?
