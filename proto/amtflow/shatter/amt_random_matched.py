"""Matched periodic PP §13.1 indexed control (1847–1873, 701); see MATCHED.md."""
import hashlib
import json
from itertools import product

import numpy as np

from amt_random_space_check import samples
from amt_skew_exact import evolve
from amt_transverse import step


MODES = np.array([m for m in product(range(-2, 3), repeat=3) if m > (0, 0, 0)])
K = 2*np.pi*MODES[:, None, :]
FRAMES = 60
COMMON = 24


def longitudinal(a, symbol):
    return symbol*(a*symbol).sum(-1, keepdims=True)/(symbol**2).sum(-1, keepdims=True)


def draw(seed):
    real, imag = np.random.Generator(np.random.PCG64(seed)).standard_normal(
        (2, len(MODES), 2, 3))
    a = real + 1j*imag
    a -= longitudinal(a, K)
    # Parseval: two partners per pair, mean over six channels.
    return a*(1e-7*np.sqrt(3)/np.linalg.norm(a))


def exact(a, symbol):
    """The stationary component stays put; only the transverse pair rotates."""
    w = np.linalg.norm(symbol, axis=-1, keepdims=True)
    phase = (np.arange(FRAMES+1)/FRAMES)[:, None, None, None]*w
    rate = 1j*np.cross(symbol, a[:, ::-1])
    rate[:, 0] *= -1
    return a + (np.cos(phase)-1)*(a-longitudinal(a, symbol)) + np.sin(phase)*(rate/w)


def split(a, q, steps):
    stride, remainder = divmod(steps, FRAMES)
    if remainder:
        raise ValueError("unmatched frame times")
    e, b = a[:, 0].copy(), a[:, 1].copy()
    curl = 1j*q[:, 0]/steps
    frames = [a]
    for i in range(1, steps+1):
        b += .5*np.cross(curl, e)
        e -= np.cross(curl, b)
        b += .5*np.cross(curl, e)
        if i == 1:
            first = np.stack((e, b), axis=1)
        if i % stride == 0:
            frames.append(np.stack((e, b), axis=1))
    return np.stack(frames), first


def grid(a):
    return samples(COMMON, MODES, a)


def maps(frames):
    power = np.stack([(grid(a)**2).sum(0) for a in frames])
    return power/power.mean(axis=(1, 2, 3), keepdims=True)


def errors(actual, ref):
    def norm(x):
        return np.linalg.norm(x.reshape(len(x), -1), axis=1)
    values = norm(actual-ref)/norm(ref)
    return dict(final=values[-1], worst=values.max())


def peak(x):
    event = np.unravel_index(x.argmax(), x.shape)
    return dict(event=list(map(int, event)), value=x[event])


def compare(x, ref):
    def sites(data):
        return data.reshape(len(data), -1).argmax(axis=1)
    return dict(peak=peak(x), at_reference_peak=x.flat[ref.argmax()],
                matching_frames=int((sites(x) == sites(ref)).sum()),
                final_corr=np.corrcoef(x[-1].ravel(), ref[-1].ravel())[0, 1],
                worst_l2=errors(x, ref)["worst"])


def audit(a, stencil, first):
    x = grid(a)
    checks = {}
    for name, sparse, dense in (
            ("exact", stencil[-1], evolve(x, 1., 1/COMMON, 1)),
            ("split", first, step(x, .05/COMMON, 1/COMMON))):
        err = np.linalg.norm(grid(sparse)-dense)/np.linalg.norm(dense)
        if not err <= 1e-12:
            raise ArithmeticError((name, err))
        checks[name] = err
    return checks


def run(seed):
    a = draw(seed)
    continuous = exact(a, K)
    ref = maps(continuous)
    failures = []
    rows = []
    for n in (24, 48, 96, 192, 384):
        q = n*np.sin(K/n)
        stencil = exact(a, q)
        coarse, _ = split(a, q, n*10)
        fine, first = split(a, q, n*20)
        if n == COMMON:
            checks = audit(a, stencil, first)
        spatial = errors(stencil, continuous)
        row = dict(n=n, stationary_l2=np.linalg.norm(longitudinal(a, q))/np.linalg.norm(a),
                   spatial=spatial, stencil_map=compare(maps(stencil), ref),
                   fine_map=compare(maps(fine), ref))
        for name, frames in (("coarse", coarse), ("fine", fine)):
            row[name] = dict(time=errors(frames, stencil), combined=errors(frames, continuous))
        order = np.log2(row["coarse"]["time"]["final"]/row["fine"]["time"]["final"])
        row["time_order"] = order
        if not 1.9 <= order <= 2.1:
            failures.append(f"time_order_{n}")
        if rows:
            order = np.log2(rows[-1]["spatial"]["final"]/spatial["final"])
            row["space_order"] = order
            if n >= 192 and not 1.9 <= order <= 2.1:
                failures.append(f"space_order_{n}")
        rows.append(row)

    last = rows[-1]
    if last["spatial"]["final"] >= .01:
        failures.append("space")
    if last["fine"]["time"]["final"] >= .0001:
        failures.append("time")
    target = peak(ref)
    for name in ("stencil_map", "fine_map"):
        if last[name]["worst_l2"] >= .01:
            failures.append(name)
        if last[name]["peak"]["event"] != target["event"]:
            failures.append(name+"_event")
    return dict(seed=seed, numpy=np.__version__, dense_checks=checks,
                initial_sha256=hashlib.sha256(a.astype("<c16").tobytes()).hexdigest(),
                reference_peak=target, grids=rows, failures=failures)


if __name__ == "__main__":
    with np.errstate(over="raise", divide="raise", invalid="raise"):
        for seed in range(62001, 62009):
            print(json.dumps(run(seed), allow_nan=False), flush=True)
