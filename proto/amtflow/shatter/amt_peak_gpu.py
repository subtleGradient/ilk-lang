"""Resident seed-41 split versus the matched Fourier limit. See PEAK-GPU.md."""
import argparse
from contextlib import closing
import hashlib
from pathlib import Path
import resource
from time import perf_counter

import numpy as np

import amt_gpu
import amt_record
from amt_peak_budget import TOL, rotations, symbol
from amt_peak_space import K, N, SHA, SITE, lift, operator, real, relative, sample


def read_start(path):
    with path.open("rb") as src:
        if hashlib.file_digest(src, "sha256").hexdigest() != SHA:
            raise ValueError("wrong seed-41 history")
    frames, spacing = amt_record.read(path, skew_only=True)
    if frames.shape != (61, 6, N, N, N) or spacing != (.8, 1.):
        raise ValueError("unexpected recording")
    return frames[0].copy()


def expand(f, n):
    # One padded complex plane at a time; signed frequencies wrap at n.
    out = np.empty((6, n, n, n))
    bins = np.ix_(K % n, K % n, K % n)
    padded = np.zeros((n, n, n), dtype=complex)
    for dst, src in zip(out, f):
        padded[bins] = src
        dst[:] = real(np.fft.ifftn(padded, norm="forward"))
    return out


def stencil_reference(f, n, order):
    """Exact time on the chosen spatial stencil, folded onto the common nodes."""
    m = np.stack(np.meshgrid(K, K, K, indexing="ij"), axis=-1).reshape(-1, 3)
    z = (f[:3] + 1j*f[3:]).reshape(3, -1).T
    at = rotations(z, symbol(m, n, order))

    def evaluate(ct):
        grid = np.zeros((N, N, N, 3), dtype=complex)
        np.add.at(grid, tuple(m.T), at(ct))
        a = np.fft.ifftn(grid, axes=(0, 1, 2), norm="forward")
        return np.moveaxis(np.concatenate((a.real, a.imag), axis=-1), -1, 0)

    return evaluate


def concentration(a):
    power = np.sum(a*a, axis=0)
    return power[SITE]/power.mean()


def main(path, order):
    n = {4: 144, 6: 96}[order]
    r = n//N
    start = perf_counter()
    original = read_start(path)
    loaded = perf_counter()
    f = lift(original)
    initial = expand(f, n)
    common = np.s_[:, ::r, ::r, ::r]
    recovery = relative(initial[common], original)
    print("numpy", np.__version__, "order", order, "n", n,
          "device_state_bytes", initial.nbytes, "roundtrip", recovery)
    if not recovery < 1e-13:
        raise ValueError("refined start does not reproduce common nodes")
    prepared = perf_counter()
    limit, _ = operator(f, None)
    stencil = stencil_reference(f, n, order)
    oracle = perf_counter() - prepared
    gpu = restrict = 0.
    errors = []
    print("ct gpu_limit_L2 gpu_stencil_L2 stencil_limit_L2")
    stream = amt_gpu.samples(initial, .05, N/n, 960, stride=16, order=order)
    with closing(stream):
        for j in range(61):
            ct = .8*j
            if j:
                before = perf_counter()
                frame = next(stream)
                gpu += perf_counter() - before
            else:
                frame = initial
            before = perf_counter()
            a = frame[common].copy()
            del frame
            restrict += perf_counter() - before
            before = perf_counter()
            target = sample(limit(ct))
            exact = stencil(ct)
            row = relative(a, target), relative(a, exact), relative(exact, target)
            if not np.isfinite(row).all():
                raise FloatingPointError(f"nonfinite discrepancy at ct={ct}")
            errors.append(row)
            if j == 42:
                levels = tuple(map(concentration, (a, target, exact)))
                site_error = abs(levels[0]/levels[1]-1)
            oracle += perf_counter() - before
            print(f"{ct:.1f}", *row)
        before = perf_counter()
        if next(stream, None) is not None:
            raise ValueError("unexpected extra GPU frame")
        gpu += perf_counter() - before
    for name, values in zip(("gpu_limit", "gpu_stencil", "stencil_limit"), zip(*errors)):
        print(name, "max_L2", max(values), "ct", .8*np.argmax(values))
    print("site gpu limit stencil", *levels, "relative_error", site_error)
    print("seconds input", loaded-start, "lift_expand_check", prepared-loaded,
          "gpu_stream", gpu, "restrict", restrict, "oracle_scores", oracle,
          "total", perf_counter()-start, "peak_RSS_KiB",
          resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    passed = max(row[0] for row in errors) < TOL and site_error < TOL
    print("PASS" if passed else "FAIL")
    return 0 if passed else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--order", type=int, choices=(4, 6), default=4,
                        help="6 requires a separately verified D6 GPU backend")
    args = parser.parse_args()
    np.seterr(invalid="raise", divide="raise", over="raise")
    raise SystemExit(main(args.path, args.order))
