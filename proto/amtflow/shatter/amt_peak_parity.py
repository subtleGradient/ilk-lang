"""Signed resident GPU vs split powers on seed 41. See PEAK-PARITY.md."""
from contextlib import closing
from itertools import chain
from pathlib import Path
import sys

import numpy as np

import amt_gpu
from amt_peak_budget import symbol
from amt_peak_gpu import expand, read_start
from amt_peak_space import K, N, SHA, SITE, lift, relative, sample
from amt_peak_split import DT, MARK, powers
from amt_sample import PLANES


STEPS, STRIDE = 960, 16
LABELS = tuple(f"{i}{j}" for i, j in PLANES)


def audit(original, f, order, n):
    initial = expand(f, n)
    r = n//N
    common = np.s_[:, ::r, ::r, ::r]
    recovery = relative(initial[common], original)
    print("D", order, "n", n, "roundtrip", recovery)
    if not recovery < 1e-13:
        raise ValueError("refined start does not reproduce common nodes")

    k = symbol(K, n, order)
    at = powers(f, np.stack(np.meshgrid(k, k, k, indexing="ij")))
    stream = amt_gpu.samples(initial, DT, N/n, STEPS, stride=STRIDE, order=order)
    steps = range(0, STEPS+1, STRIDE)
    rows = []
    print("step ct rel_L2 rel_max abs_max ref_peak plane x y z gpu split")
    with closing(stream):
        # The GPU stream starts at step 16. Score its actual upload at zero.
        for step, frame in zip(steps, chain((initial,), stream), strict=True):
            gpu = frame[common]
            ref = sample(at(step, True))
            if gpu.shape != ref.shape or ref.shape != original.shape:
                raise ValueError(f"common grid mismatch at step {step}")
            diff = abs(gpu-ref)
            loc = np.unravel_index(diff.argmax(), diff.shape)
            peak = abs(ref).max()
            l2 = relative(gpu, ref)
            worst = diff[loc]/peak
            if not np.isfinite((l2, worst, peak)).all():
                raise FloatingPointError(f"nonfinite score at step {step}")
            row = (step, f"{step*DT:.1f}", l2, worst, diff[loc], peak,
                   LABELS[loc[0]], *loc[1:], gpu[loc], ref[loc])
            rows.append(row)
            print(*row)
            if step == MARK:
                print("mark", *SITE, *LABELS)
                print("gpu", *gpu[:, *SITE])
                print("split", *ref[:, *SITE])
                print("gpu-split", *(gpu[:, *SITE]-ref[:, *SITE]))
            del gpu, frame

    for i, name in enumerate(("rel_L2", "rel_max", "abs_max"), 2):
        print("worst", name, *max(rows, key=lambda row: row[i]))
    passed = all(row[2] < 1e-12 and row[3] < 1e-11 for row in rows)
    print("D", order, "saves", len(rows), "PASS" if passed else "FAIL")
    return passed


def main(path):
    original = read_start(path)
    print("numpy", np.__version__, "input", SHA, "dt", DT)
    f = lift(original)
    results = [audit(original, f, order, n) for order, n in ((4, 144), (6, 96))]
    if not all(results):
        raise SystemExit("signed split parity failed")


if __name__ == "__main__":
    np.seterr(invalid="raise", divide="raise", over="raise")
    main(Path(sys.argv[1]))
