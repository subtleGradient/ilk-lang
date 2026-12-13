"""Independent checks on the random pilot. No observable feeds the update."""
import argparse
import json
from pathlib import Path

import numpy as np

import amt_record
from amt_random import CASES, DCT, DX, STEPS, STRIDE, correlation, initial
from amt_skew_balance import invariant
from amt_skew_cpu import evolve
from amt_skew_exact import evolve as exact
from amt_skew_modes import fractions


def intensity(a):
    v = np.sum(a*a, axis=0)
    return v/v.mean()


def best_shift(first, last):
    """Search all translations of the entire map, not tracks of local features."""
    x, y = intensity(first)-1, intensity(last)-1
    cross = np.fft.ifftn(np.fft.fftn(x).conj()*np.fft.fftn(y)).real
    cross /= np.linalg.norm(x)*np.linalg.norm(y)
    np.testing.assert_allclose(cross[0, 0, 0], correlation(x, y), atol=1e-14, rtol=0)
    return float(cross.max())


def check_record(a, directory, case):
    saved, spacing = amt_record.read(directory/f"41-{case}.amt", skew_only=True)
    if spacing != (STRIDE*DCT, DX) or len(saved) != STEPS//STRIDE+1:
        raise AssertionError("unexpected sample spacing or duration")
    b = a
    peaks = []
    for i, frame in enumerate(saved):
        if i:
            b = evolve(b, DCT, DX, STRIDE)
        np.testing.assert_array_equal(frame, b)
        peaks.append(intensity(frame).max())
    j = int(np.argmax(peaks))
    pos = np.unravel_index(intensity(saved[j]).argmax(), a.shape[1:])
    rows = []
    for i in (j-8//STRIDE, j, j+8//STRIDE):
        if 0 <= i < len(saved):
            comparison = exact(a, DCT, DX, i*STRIDE)
            rows.append([i*STRIDE, float(intensity(saved[i])[pos]), float(intensity(comparison)[pos])])
    return dict(site=list(map(int, pos)), step_split_exact=rows)


def check(seed, case, directory):
    a = initial(seed, case)
    reference = exact(a, DCT, DX, STEPS)
    errors, drifts = [], []
    for factor in (1, 2, 4):
        h = DCT/factor
        b = evolve(a, h, DX, STEPS*factor)
        if factor == 1:
            pilot = b
        errors.append(float(np.linalg.norm(b-reference)/np.linalg.norm(reference)))
        drifts.append(abs(invariant(b, h, DX)/invariant(a, h, DX)-1))
    if not (errors[0] > errors[1] > errors[2] and max(drifts) < 1e-12):
        raise AssertionError((errors, drifts))
    result = dict(seed=seed, case=case, modes=fractions(a, DX), error=errors,
                  drift=max(drifts), best_shift=best_shift(a, pilot),
                  exact_best_shift=best_shift(a, reference), exact_overlap=correlation(reference, a))
    if seed == 41 and directory is not None:
        result.update(check_record(a, directory, case))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seeds", type=int, nargs="+")
    parser.add_argument("--record", type=Path)
    args = parser.parse_args()
    with np.errstate(over="raise", divide="raise", invalid="raise"):
        for seed in args.seeds:
            for case in CASES:
                print(json.dumps(check(seed, case, args.record), allow_nan=False), flush=True)
