"""Compare a recorded peak with nearby signed tensor patches, without tracking state."""
import argparse
import json
from pathlib import Path

import numpy as np

import amt_record
from amt_random import CASES, DCT, DX, N, STEPS, STRIDE, correlation
from amt_random_check import intensity


def patch(a, center, radius):
    ix = np.ix_(*[(i+np.arange(-radius, radius+1)) % n
                  for i, n in zip(center, a.shape[1:], strict=True)])
    return a[(slice(None), *ix)]


def compare(a, b, center):
    offsets = np.indices((9, 9, 9)).reshape(3, -1).T-4
    sites = (center+offsets) % np.array(b.shape[1:])
    levels = intensity(b)[tuple(sites.T)]
    bright = int(levels.argmax())
    out = dict(shift=offsets[bright].tolist(), level=float(levels[bright]))
    for radius in (1, 2, 3):
        source = patch(a, center, radius)
        scores = np.array([correlation(source, patch(b, site, radius)) for site in sites])
        best = int(scores.argmax())
        out[str(2*radius+1)] = dict(bright=float(scores[bright]), best=float(scores[best]),
                                     shift=offsets[best].tolist())
    return out


def main(directory):
    # Control: recover a known shift crossing boundaries in all three axes.
    rng = np.random.default_rng(17)
    probe = rng.normal(size=(6, 13, 13, 13))
    origin, shift = np.array([12, 0, 0]), [2, -3, -1]
    test = compare(probe, np.roll(probe, shift, axis=(1, 2, 3)), origin)
    for size in ("3", "5", "7"):
        if test[size]["shift"] != shift or abs(test[size]["best"]-1) > 1e-14:
            raise AssertionError(test)
    for case in CASES:
        frames, spacing = amt_record.read(directory/f"41-{case}.amt", skew_only=True)
        if frames.shape != (1+STEPS//STRIDE, 6, N, N, N) or spacing != (STRIDE*DCT, DX):
            raise ValueError("unexpected history")
        j = int(np.argmax([intensity(a).max() for a in frames]))
        center = np.array(np.unravel_index(intensity(frames[j]).argmax(), (N, N, N)))
        for delta in (-4, -2, 2, 4, 8):
            if 0 <= j+delta < len(frames):
                result = compare(frames[j], frames[j+delta], center)
                print(json.dumps(dict(case=case, peak_frame=j, offset=delta, **result),
                                 allow_nan=False))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    main(parser.parse_args().directory)
