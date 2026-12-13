"""Seeded numerical skew-sector experiment; not a full tensor trajectory."""
import argparse
import json
from pathlib import Path
from time import perf_counter

import numpy as np

import amt_record
from amt_transverse import derivative, step


N, STEPS, STRIDE = 48, 120, 2
DX, DCT, RMS = 1., .4, 1e-7
CASES = ("iid", "smooth", "transverse")


def initial(seed, case, n=N):
    """PCG64 controls. The projection is an input choice, never an update."""
    if case not in CASES:
        raise ValueError(case)
    a = np.random.Generator(np.random.PCG64(seed)).standard_normal((6, n, n, n))
    if case != "iid":
        modes = np.arange(n)
        modes = np.where(2*modes > n, modes-n, modes)
        k = np.array(np.meshgrid(modes, modes, modes, indexing="ij"))
        coeff = np.fft.fftn(a, axes=(1, 2, 3))
        coeff *= np.exp(-np.sum(k*k, axis=0)/(2*4**2))
        coeff[:, 0, 0, 0] = 0
        if case == "transverse":
            # Match the centered derivative, including its Nyquist nulls.
            symbol = np.sin(2*np.pi*k/n)
            symbol[2*abs(k) == n] = 0.
            norm = np.sum(symbol**2, axis=0)
            valid = norm != 0.
            for block in (coeff[:3], coeff[3:]):
                parallel = np.sum(symbol*block, axis=0)
                parallel[valid] /= norm[valid]
                block -= symbol*parallel
                block[:, ~valid] = 0.
        a = np.ascontiguousarray(np.fft.ifftn(coeff, axes=(1, 2, 3)).real)
    return a*(RMS/np.sqrt(np.mean(a*a)))


def divergence(a):
    return np.stack([sum(derivative(v, i, DX) for i, v in enumerate(block))
                     for block in (a[:3], a[3:])])


def correlation(a, b):
    return float(np.sum(a*b)/np.sqrt(np.sum(a*a)*np.sum(b*b)))


def run(seed, case, directory=None):
    start = perf_counter()
    original = initial(seed, case)
    div0 = divergence(original)
    scale = RMS/DX
    first_div = float(np.max(abs(div0))/scale)
    if case == "transverse" and first_div > 1e-12:
        raise ArithmeticError("transverse input failed")
    baseline = np.sum(original**2, axis=0)
    baseline -= baseline.mean()
    a = original
    peaks = []
    drift = 0.

    def samples():
        nonlocal a, drift
        for i in range(STEPS+1):
            if i:
                a = step(a, DCT, DX)
            if i % STRIDE == 0:
                drift = max(drift, float(np.max(abs(divergence(a)-div0))/scale))
                intensity = np.sum(a*a, axis=0)
                peaks.append(float(intensity.max()/intensity.mean()))
                yield a

    if directory is not None:
        path = directory/f"{seed}-{case}.amt"
        amt_record.write(path, samples(), shape=(1+STEPS//STRIDE, N, N, N),
                         dx=DX, dct=DCT*STRIDE, skew_only=True)
        stored, spacing = amt_record.read(path, skew_only=True)
        if spacing != (DCT*STRIDE, DX) or not np.array_equal(stored[-1], a):
            raise AssertionError("replay mismatch")
    else:
        for _ in samples():
            pass
    end = perf_counter()
    intensity = np.sum(a*a, axis=0)
    backwards = a
    for _ in range(STEPS):
        backwards = step(backwards, -DCT, DX)
    reverse = float(np.max(abs(backwards-original))/np.max(abs(original)))
    result = dict(seed=seed, case=case, initial_div=first_div, drift=drift, reverse=reverse,
                  initial_peak=peaks[0], peak=max(peaks), peak_step=STRIDE*peaks.index(max(peaks)),
                  final_peak=peaks[-1], overlap=correlation(a, original),
                  site_corr=correlation(intensity-intensity.mean(), baseline), forward_s=end-start)
    if not (drift <= 1e-12 and reverse <= 1e-12):
        raise AssertionError(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seed", type=int)
    parser.add_argument("--record", type=Path)
    args = parser.parse_args()
    if args.record:
        args.record.mkdir()
    with np.errstate(over="raise", invalid="raise", divide="raise"):
        for case in CASES:
            print(json.dumps(run(args.seed, case, args.record), allow_nan=False), flush=True)
