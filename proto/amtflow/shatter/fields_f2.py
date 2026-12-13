"""Competing peaks veto for F1's manufactured compact single-lobe domain."""
from itertools import product
import numpy as np
from fields_f1 import assess as base


def maxima(f):
    sites = np.argwhere(f > 0)
    values = f[tuple(sites.T)]
    candidates = np.ones(len(values), dtype=bool)
    for offset in product((-1, 0, 1), repeat=3):
        candidates &= values >= f[tuple(((sites + offset) % len(f)).T)]
    return int(candidates.sum())


def assess(times, density, velocity, order):
    out = base(times, density, velocity, order)
    peaks = [maxima(f) if c == "one" else None for f, c in zip(density, out["classes"])]
    out["peaks"] = peaks
    for i, count in enumerate(peaks):
        if count is not None and count != 1:
            out["classes"][i] = "branch"
            out["decisions"] = ["?", "?"]
    return out
