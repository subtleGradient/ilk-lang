"""Fixed synthetic D6 transit holdout. Protocol: TRANSIT-HOLDOUT.md."""
from contextlib import closing
import hashlib
import json
import resource
import sys
from time import perf_counter

import numpy as np

import amt_gpu
import amt_random
from amt_peak_gpu import expand
from amt_peak_space import lift, operator, relative, sample


SEEDS = (801, 802, 803, 804)
STEPS, STRIDE, DCT = 960, 16, .05
TOL = .01
COMMON = np.s_[:, ::2, ::2, ::2]


def emit(kind, **data):
    print(json.dumps(dict(kind=kind, **data), allow_nan=False), flush=True)


def peak(a):
    power = np.sum(a*a, axis=0)
    site = np.unravel_index(power.argmax(), power.shape)
    return dict(value=float(power[site]/power.mean()), site=list(map(int, site)))


def run(seed):
    start = perf_counter()
    original = amt_random.initial(seed, "transverse")
    if original.shape != (6, 48, 48, 48) or original.dtype != np.float64:
        raise ValueError("unexpected input")
    digest = hashlib.sha256(original.astype("<f8", copy=False).tobytes()).hexdigest()
    emit("input", seed=seed, frame_zero_sha256=digest)
    f = lift(original)
    initial = expand(f, 96)
    limit, _ = operator(f, None)
    recovery = float(relative(initial[COMMON], original))
    if not recovery < 1e-13:
        raise ValueError(f"seed {seed}: round trip {recovery}")
    prepared = perf_counter()
    gpu_seconds = 0.
    rows = []
    stream = amt_gpu.samples(initial, DCT, .5, STEPS, stride=STRIDE, order=6)
    with closing(stream):
        for step in range(0, STEPS+1, STRIDE):
            before = perf_counter()
            frame = next(stream) if step else initial
            gpu_seconds += perf_counter() - before
            a = frame[COMMON].copy()
            del frame
            ref = sample(limit(step*DCT))
            gpu, fourier = peak(a), peak(ref)
            row = dict(step=step, gpu=gpu, fourier=fourier,
                       relative_l2=float(relative(a, ref)),
                       relative_max=abs(gpu["value"]/fourier["value"]-1))
            emit("save", seed=seed, **row)
            rows.append(row)
        before = perf_counter()
        if next(stream, None) is not None:
            raise ValueError("extra GPU frame")
        gpu_seconds += perf_counter() - before

    worst = {}
    for key in ("relative_l2", "relative_max"):
        row = max(rows, key=lambda r: r[key])
        worst[key] = dict(step=row["step"], value=row[key])
    peaks = {}
    for key in ("gpu", "fourier"):
        row = max(rows, key=lambda r: r[key]["value"])
        peaks[key] = dict(step=row["step"], **row[key])
    differing = sum(r["gpu"]["site"] != r["fourier"]["site"] for r in rows)
    passed = all(x["value"] < TOL for x in worst.values())
    emit("seed", seed=seed, saves=len(rows), roundtrip=recovery, worst=worst,
         differing_sites=differing, peaks=peaks, passed=passed,
         prep_s=prepared-start, gpu_stream_s=gpu_seconds, total_s=perf_counter()-start)
    return passed


def main():
    start = perf_counter()
    emit("protocol", seeds=SEEDS, order=6, n=96, common_n=48, dx=.5, dct=DCT,
         steps=STEPS, stride=STRIDE, threshold=TOL, numpy=np.__version__,
         python=sys.version.split()[0])
    # A tolerance miss must not suppress the remaining seeds.
    results = [run(seed) for seed in SEEDS]
    emit("total", passed=all(results), seconds=perf_counter()-start,
         peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    return 0 if all(results) else 1


if __name__ == "__main__":
    np.seterr(invalid="raise", divide="raise", over="raise")
    raise SystemExit(main())
