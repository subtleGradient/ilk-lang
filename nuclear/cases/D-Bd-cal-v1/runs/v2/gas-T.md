# Deuteron v2 gas from recorded counts: T bounded, C not comparable (UNRATIFIED, 2026-12-07)

This note was added after the seal. It leaves the [v2 result](result.md), the attempt directories and the seals
unchanged, and it runs no physics. [gas_bound.py](gas_bound.py) reproduces every number here; its output is
[gas-T.json](gas-T.json) (`python3 -I gas_bound.py`, run from this directory, takes about 13 s).

**Schedule.** It is W0/v1-UNRATIFIED, from [working decisions, "Meter calibration only"](../../../../working-decisions.md#meter-calibration-only).
This is the schedule the [ILK gas replay](../../../../gas/README.md) checks. The atomic pilot's receipts
([C](../../../H-A6-replay-v1/receipts/C-v1a.md), [F](../../../H-A6-replay-v1/receipts/F-v1a.md),
[U](../../../H-A6-replay-v1/receipts/U-v1a.md)) state their gas in the same unit: binary64 add, sub, mul and
compare cost 1, integer data work 1, divide and sqrt 4, exp 32. Memory, indexing, branches and casts are free.
Gas is counted per full evaluation, with verification separate.

## T (M03 strict) per full evaluation

The trial counts are identical in all four trials (cold, warm1–3) and on both hosts. They can be read from
`result.json` in [cake attempt 5d5bd68e](5d5bd68ed8ae4f59b3823c64741f59d9/result.json) and
[tosh attempt 023ab123](023ab123a21c4c17aaf4974f1d835c54/result.json).

| Part | Basis | Gas |
|---|---|---:|
| Gaussian dot products: 72,970 add, 82,575 mul | recorded | 155,545 |
| 36,485 Gaussian requests, each priced as one exp at 32 | recorded count | 1,167,520 |
| Spectral bounds: 1,921 add, 1,921 sub, 3,840 compare | recorded | 7,682 |
| **Recorded subtotal** | | **1,330,747** |
| Assembly outside the dots: exp arguments and guards, pocket tail, per-node band arithmetic, grid, finite check | bound from `primary.cpp` | 171,891 |
| Band reduction: ≤ 920,640 bulge-chasing steps, 47 gas each | bound | 43,270,080 |
| Band reduction: ≤ 2,757,125 Givens rotations, 6 gas each | bound | 16,542,750 |
| Finite scans and Sturm bisection (≤ 160 iterations × 1,919 pivots) | bound | 2,469,280 |
| **Upper bound per evaluation** | | **63,784,748** |

The bound is **≤ 6.38 × 10⁷ gas per full evaluation**, which is **within the 1 × 10⁸ cap** with 36% headroom.
Each data-dependent loop is taken at its maximum: every bulge has `y ≠ 0`, and bisection runs all 160
iterations with no early pivot exit. The source bounded is
[strict-forward/primary.cpp](../../strict-forward/primary.cpp). Its sha256 `b8ea3acc…` matches the pin in
[schedule.json](schedule.json). The `gaussian_requests` count equals the source's `960·28 + 1921·5` exp call
sites, and the script asserts this.

**Not a certified meter.** Only the recorded 1,330,747 is a count. The remainder is a ceiling derived from the
source. The sealed `cap_certified` stays null. A metered rerun could replace the ceiling with an exact figure.

**Omitted costs:**

- Each Gaussian request is priced as one exp. In fact the `Exp` class makes two directed-rounding `mpfr_exp`
  calls at 80 bits and doubles the precision up to 2560 until they agree. MPFR's internals are opaque library
  work, and the schedule gives them no total. Sensitivity: pricing both calls gives 64,952,268. Pricing both
  calls at all six precisions, the worst case, gives 76,627,468. Both remain within the cap.
- The per-trial Python bank decode (base85 + zlib over 3,080 bytes, then a sha256 check) and the ctypes marshalling.
- Copying the 5,760 band words. Memory is free under W0.
- The `prepare` and `identity` stages, process start, and the separate verifier.

**Comparison with the atomic pilot.** The unit is the same. Atomic C, F and U measured 12, 14,905,262 and 4 gas
exactly against a 5 × 10⁷ cap. T is bounded at ≤ 63,784,748 against 1 × 10⁸. An exact count is compared here
with a ceiling, so a ranking needs a metered T.

## C (Argonne v18) is not comparable

- **The counts are partial.** The recorded outer arithmetic and spectral bounds price at 249,600 per evaluation.
  The 9,599 `av18pw` Fortran potential calls are opaque and unpriced. The rotations and bisection of the band
  reduction are unrecorded. At C's n = 19,198, the same bulge-chasing bound allows ≤ 92,131,202 steps and
  ≤ 276,345,616 rotations, which is ≤ 5.99 × 10⁹ gas, 59.9 times the cap. The true count depends on how many
  bulges vanish, and nothing recorded settles it. Cap compliance is therefore unknown, and a violation is
  plausible.
- **The eigenvalue is uncertified.** The endpoint counts are (1,1): the lowest level already lies below the lower
  endpoint (see [C grade](grade-C.json)). Gas spent on an answer without a certified accuracy cannot be weighed
  against T's certified enclosure. Even with full counts, C would not have a cost-to-tolerance figure.
