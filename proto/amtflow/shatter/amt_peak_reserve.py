"""Stream seed-41 common-grid peak comparisons. See PEAK-RESERVE.md."""
import json
from pathlib import Path
import sys

import numpy as np

from amt_peak_budget import symbol
from amt_peak_space import K, SHA, lift, operator, sample
from amt_peak_split import DT, MARK, concentration, powers
from amt_reserve import slip_floor
from amt_reserve_history import SHAPE, STRIDE, peaks, verified


def reduce_history(name, initial, coefficients, target):
    checks = {}

    def frames():
        for index in range(SHAPE[0]):
            step = index * STRIDE
            grid = sample(coefficients(step))
            if step == 0:
                checks["initial_max_abs"] = float(np.max(abs(grid - initial)))
                np.testing.assert_allclose(grid, initial, rtol=0, atol=1e-21, equal_nan=False)
            if step == MARK:
                checks["marked_C"] = float(concentration(grid))
                np.testing.assert_allclose(checks["marked_C"], target, rtol=0, atol=1e-6)
            yield grid

    best, unattained = peaks(frames(), slip_floor)
    if "marked_C" not in checks:
        raise ValueError("marked step not sampled")
    print(json.dumps(dict(case=name, **checks, peaks=best, unattained_count=unattained),
                     allow_nan=False), flush=True)


def main(path):
    initial = verified(path, SHA)[0]
    f = lift(initial)
    limit, _ = operator(f, 0)
    reduce_history("limit", initial, lambda step: limit(step*DT), 3.152275171107)
    for order, n, target in ((4, 144, 3.145994650434978), (6, 96, 3.147993080850336)):
        k = symbol(K, n, order)
        at = powers(f, np.stack(np.meshgrid(k, k, k, indexing="ij")))
        reduce_history(f"D{order}-{n}", initial, lambda step: at(step, True), target)


if __name__ == "__main__":
    with np.errstate(all="raise"):
        main(Path(sys.argv[1]))
