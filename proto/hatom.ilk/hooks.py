"""Independent binary64 W0 law; no external data. Trace contains single-byte events."""
from functools import lru_cache
import struct


def counts(n, steps, status):
    sweeps = 2 + (steps if status == 0 else 0)
    midpoints = steps + 1 if status == 0 else 0
    return [[n + 1, n + 3, n + 3, 0, 0],
            [sweeps * (2*n - 1) + midpoints, midpoints, sweeps * (n - 1),
             sweeps * 2*n, sweeps * (n + 1)]]


@lru_cache(maxsize=6)
def reference(n, rq, steps):
    import numpy as np
    h = (float(rq) / 1000) / (float(n) + 1)
    a = 1 / (h*h)
    b = -0.5*a
    b2 = b*b
    diagonal = (a - 1 / (np.arange(1, n+1, dtype=np.float64)*h)).tolist()
    floor = float.fromhex("0x1p-450")
    trace = bytearray()

    def count(x):
        negatives = 0
        previous = None
        for d in diagonal:
            pivot = d - x
            if previous is not None:
                pivot -= b2 / previous
            guarded = abs(pivot) < floor
            if guarded:
                pivot = -floor
            negative = pivot < 0.0
            negatives += negative
            trace.append(2*guarded + negative)
            previous = pivot
        return negatives

    lo, hi = -1.0, 0.0
    left, right = count(lo) < 1, count(hi) >= 1
    trace.extend((4 + left, 4 + right))
    if not (left and right):
        return (1, 0, 0), bytes(trace)
    for _ in range(steps):
        x = (lo + hi)*0.5
        below = count(x) < 1
        trace.append(4 + below)
        if below:
            lo = x
        else:
            hi = x
    low, high = struct.unpack("<ii", struct.pack("<d", (lo + hi)*0.5))
    return (0, low, high), bytes(trace)


def law_helpers(np):
    return {"reference": reference, "counts": counts}
