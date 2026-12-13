"""Frozen synthetic split control; no physical inference from random planes."""
import numpy as np

from amt_skew_balance import invariant
from amt_transverse import step


def main():
    for seed, shape, dct, dx in ((1701, (9, 10, 11), .2, .25),
                                 (1873, (12, 8, 13), -.55, .5)):
        skew = np.random.default_rng(seed).standard_normal((6, *shape))
        initial = invariant(skew, dct, dx)
        raw = float(np.sum(skew*skew))
        if not 0 < initial < raw:
            raise AssertionError("expected positive balance and nonzero correction")
        drift = uncorrected = 0.
        for _ in range(256):
            skew = step(skew, dct, dx)
            error = abs(invariant(skew, dct, dx) - initial)/initial
            control = abs(float(np.sum(skew*skew)) - raw)/raw
            if not (np.isfinite(error) and np.isfinite(control)):
                raise AssertionError("nonfinite relative drift")
            drift = max(drift, error)
            uncorrected = max(uncorrected, control)
        print(seed, shape, "peak relative drift", drift, "uncorrected", uncorrected)
        if not (drift < 1e-12 and uncorrected > 1e-3):
            raise AssertionError("split balance or negative control failed")


if __name__ == "__main__":
    main()
