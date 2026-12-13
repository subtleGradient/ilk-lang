"""Repeat the fixed-duration pilot with eight substeps per pilot step."""
import argparse
from contextlib import closing
import json
from pathlib import Path
from time import perf_counter

import numpy as np

import amt_record
from amt_random import CASES, DCT, DX, N, RMS, STEPS, STRIDE, correlation, divergence, initial
from amt_random_check import best_shift, intensity
from amt_skew_cpu import evolve as cpu
from amt_skew_exact import evolve as exact
from amt_skew_modes import fractions


H, LENGTH, INTERVAL = DCT/8, STEPS*8, STRIDE*8


def cpu_samples(a):
    for _ in range(LENGTH//INTERVAL):
        a = cpu(a, H, DX, INTERVAL)
        yield a


def check_archive(path, a):
    saved, spacing = amt_record.read(path, skew_only=True)
    if spacing != (INTERVAL*H, DX):
        raise AssertionError("wrong sample spacing")
    np.testing.assert_array_equal(saved[0], a)
    for actual, ref in zip(saved[1:], cpu_samples(a), strict=True):
        np.testing.assert_array_equal(actual, ref)
    peaks = [intensity(b).max() for b in saved]
    j = int(np.argmax(peaks))
    pos = np.unravel_index(intensity(saved[j]).argmax(), a.shape[1:])
    box = np.ix_(*[(i+np.arange(-4, 5)) % N for i in pos])
    nearby = []
    for i in (j-4, j, j+4):
        if 0 <= i < len(saved):
            v = intensity(saved[i])
            nearby.append([i*INTERVAL, float(v[pos]), float(v[box].max())])
    return dict(site=list(map(int, pos)), step_site_box=nearby)


def run(seed, case, backend, directory):
    a = initial(seed, case)
    d0 = divergence(a)
    if case == "transverse" and np.max(abs(d0))*DX/RMS > 1e-12:
        raise AssertionError("nontransverse input")
    if backend == "gpu":
        import amt_gpu
        stream = amt_gpu.samples(a, H, DX, LENGTH, stride=INTERVAL)
        evolve = amt_gpu.evolve
    else:
        stream = cpu_samples(a)
        evolve = cpu
    drift = 0.
    peaks = [float(intensity(a).max())]
    last = a

    def measured():
        nonlocal drift, last
        yield a
        for last in stream:
            drift = max(drift, float(np.max(abs(divergence(last)-d0))*DX/RMS))
            peaks.append(float(intensity(last).max()))
            yield last

    start = perf_counter()
    with closing(stream):
        if directory is not None:
            path = directory/f"{seed}-{case}.amt"
            amt_record.write(path, measured(), shape=(1+LENGTH//INTERVAL, N, N, N),
                             dx=DX, dct=INTERVAL*H, skew_only=True)
        else:
            for _ in measured():
                pass
    elapsed = perf_counter()-start
    ref = exact(a, H, DX, LENGTH)
    error = float(np.linalg.norm(last-ref)/np.linalg.norm(ref))
    reverse = float(np.max(abs(evolve(last, -H, DX, LENGTH)-a))/np.max(abs(a)))
    result = dict(seed=seed, case=case, backend=backend, error=error, reverse=reverse,
                  drift=drift, initial_peak=peaks[0], peak=max(peaks),
                  peak_step=peaks.index(max(peaks))*INTERVAL,
                  overlap=correlation(a, last), site_corr=correlation(intensity(a)-1, intensity(last)-1),
                  best_shift=best_shift(a, last), frozen=fractions(a, DX)["frozen"], forward_s=elapsed)
    if not (len(peaks) == 1+LENGTH//INTERVAL and error < .01 and
            reverse <= 1e-12 and drift <= 1e-12):
        raise AssertionError(result)
    if directory is not None:
        result.update(check_archive(path, a))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("backend", choices=("cpu", "gpu"))
    parser.add_argument("seeds", type=int, nargs="+")
    parser.add_argument("--record41", type=Path)
    args = parser.parse_args()
    if args.record41:
        args.record41.mkdir()
    with np.errstate(over="raise", divide="raise", invalid="raise"):
        for seed in args.seeds:
            for case in CASES:
                result = run(seed, case, args.backend, args.record41 if seed == 41 else None)
                print(json.dumps(result, allow_nan=False), flush=True)
