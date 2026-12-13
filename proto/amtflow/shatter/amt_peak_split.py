"""Seed-41 split powers on the lifted spectrum. See PEAK-SPLIT.md."""
import hashlib
from pathlib import Path
import sys

import numpy as np

import amt_record
from amt_peak_budget import symbol
from amt_peak_space import K, N, SHA, SITE, lift, operator, relative, sample


DT = .05
MARK = 672
PAIRS = {"space": (1, 0), "time": (2, 1), "combined": (2, 0)}


def powers(f, q):
    """Return exact-stencil and b/2,e,b/2 propagators at integer steps."""
    w = np.linalg.norm(q, axis=0)
    axis = np.divide(q, w, out=np.zeros_like(q), where=w != 0)
    e, b = f[:3], f[3:]
    turn = 1j*np.concatenate((-np.cross(axis, b, axis=0), np.cross(axis, e, axis=0)))
    transverse = np.concatenate([a-axis*np.sum(axis*a, axis=0) for a in (e, b)])
    transverse[:, w == 0] = 0
    x = DT*w
    if not np.all(x < 2):
        raise ValueError("outside oscillatory split domain")
    r = np.sqrt(1-x*x/4)
    split_turn = np.concatenate((turn[:3]/r, turn[3:]*r))
    theta = 2*np.arcsin(x/2)

    def at(step, split):
        angle = step*(theta if split else x)
        return f + (np.cos(angle)-1)*transverse + np.sin(angle)*(split_turn if split else turn)

    return at


def direct_step(f, q):
    """Independent component shears, no projection or modal angle."""
    x, y, z = q

    def curl(a):
        u, v, w = a
        return 1j*np.stack((y*w-z*v, z*u-x*w, x*v-y*u))

    b = f[3:] + DT/2*curl(f[:3])
    e = f[:3] - DT*curl(b)
    b += DT/2*curl(e)
    return np.concatenate((e, b))


def concentration(a):
    power = np.sum(a*a, axis=0)
    return power[SITE]/power.mean()


def audit(f, limit, order, n):
    k = symbol(K, n, order)
    q = np.stack(np.meshgrid(k, k, k, indexing="ij"))
    at = powers(f, q)
    direct = direct_step(f, q)
    residual = relative(at(1, True)-f, direct-f)
    print("D", order, n, "one-step relative increment error", residual)
    errors = []
    for step in range(0, 961, 16):
        grids = [sample(limit(step*DT)), sample(at(step, False)), sample(at(step, True))]
        errors.append([relative(grids[i], grids[j]) for i, j in PAIRS.values()])
        if step == MARK:
            c = list(map(concentration, grids))
            site = [c[i]/c[j]-1 for i, j in PAIRS.values()]
            print("C limit stencil split", *c)
            print("split planes", *grids[2][(slice(None), *SITE)])
            print("marked L2", *errors[-1])
    passed = residual < 1e-12
    for label, series, delta in zip(PAIRS, np.array(errors).T, site, strict=True):
        print(label, "max", series.max(), "step", series.argmax()*16, "signed C error", delta)
        passed &= series.max() < .01 and abs(delta) < .01
    return passed


def main(path):
    with path.open("rb") as src:
        if hashlib.file_digest(src, "sha256").hexdigest() != SHA:
            raise ValueError("wrong seed-41 history")
    frames, spacing = amt_record.read(path, skew_only=True)
    if frames.shape != (61, 6, N, N, N) or spacing != (.8, 1.):
        raise ValueError("unexpected recording")
    f = lift(frames[0])
    np.testing.assert_allclose(sample(f), frames[0], atol=1e-21, rtol=0)
    limit, _ = operator(f, 0)
    print("numpy", np.__version__, SHA)
    results = [audit(f, limit, order, n) for order, n in ((6, 96), (4, 144))]
    if not all(results):
        raise SystemExit("split gate failed")


if __name__ == "__main__":
    np.seterr(invalid="raise", divide="raise", over="raise")
    main(Path(sys.argv[1]))
