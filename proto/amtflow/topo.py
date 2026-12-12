#!/usr/bin/env python3
"""Vortex-core lines and their topology, from a vorticity field on the grid (NumPy, CPU).

trace_cores follows ridges of |w|: step along the local mean vorticity direction, then pull back to the |w|^4 centroid
of a small disc normal to it. Lines are unwrapped across the periodic box. Then, per closed line: length, writhe (exact
for polygons, Klenin and Langowski 2000), the knot determinant |Delta(-1)| from Fox colourings (1 unknot, 3 trefoil),
and between lines the Gauss linking number. Run as a script it tests itself on known knots and links."""
from __future__ import annotations

from strict import STRICT
import numpy as np

_A = np.linspace(0, 2 * np.pi, 8, endpoint=False)


def _tri(w, p, dx):
    """trilinear, periodic: w [3,N,N,N] at p [m,3] -> [m,3]"""
    N = w.shape[1]
    q = p / dx
    i = np.floor(q).astype(int)
    f = q - i
    out = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                g = (f[:, 0] if a else 1 - f[:, 0]) * (f[:, 1] if b else 1 - f[:, 1]) * (f[:, 2] if c else 1 - f[:, 2])
                out = out + w[:, (i[:, 0] + a) % N, (i[:, 1] + b) % N, (i[:, 2] + c) % N] * g
    return out.T


def _frame(d):
    e = np.zeros(3); e[np.argmin(abs(d))] = 1
    n = np.cross(d, e); n /= np.linalg.norm(n)
    return n, np.cross(d, n)


def _ridge(w, p, d, dx, h, iters=1):
    """centre p on the ridge in the plane normal to d; returns p, the mean direction there, and |w| at p"""
    for _ in range(iters):
        n, b = _frame(d)
        ring = np.cos(_A)[:, None] * n + np.sin(_A)[:, None] * b
        off = np.concatenate([np.zeros((1, 3)), h * ring, 2 * h * ring])
        v = _tri(w, p + off, dx)
        m = np.linalg.norm(v, axis=1)
        g = m ** 4 * np.r_[0.5, np.ones(8), 2 * np.ones(8)]           # area weights of the three rings
        c = (g[:, None] * off).sum(0) / g.sum()
        s = np.linalg.norm(c)
        p = p + c * (min(1.0, h / (s + 1e-30)) if not STRICT else (min(1.0, h / s) if s > 0 else 0.0))      # strict: s = 0 means no correction (exact)
        e = (v * m[:, None]).sum(0)
        if e @ d > 0:
            d = e / np.linalg.norm(e)
    return p, d, m[0]


def _follow(w, p, d, dx, h, ds, L, stop, lag, cap):
    """one line from p along d: X [n+1, 3], |w| on it, and the index it closed on (-1: open)"""
    p, d, m = _ridge(w, p, d, dx, h, 6)
    X, D, M = np.empty((cap + 1, 3)), np.empty((cap + 1, 3)), [m]
    X[0], D[0] = p, d
    for n in range(1, cap + 1):
        p, d, m = _ridge(w, p + ds * d, d, dx, h)
        X[n], D[n] = p, d
        M.append(m)
        if not m >= stop:
            break
        if n > lag:
            e = X[: n - lag] - p
            e -= L * np.round(e / L)
            r2 = (e ** 2).sum(1)
            j = int(r2.argmin())
            if r2[j] < (1.2 * dx) ** 2 and D[j] @ d > 0.6:
                return X[: n + 1], np.array(M), j
    return X[: n + 1], np.array(M), -1


def _native():
    """_trace.c, compiled once per source into ~/.cache (None without a C compiler: the Python loop serves)"""
    global _LIB
    if _LIB is False:
        import ctypes, hashlib, os, subprocess, tempfile
        from pathlib import Path
        _LIB = None
        src = Path(__file__).with_name("_trace.c")
        try:
            d = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "amtflow"
            d.mkdir(parents=True, exist_ok=True)
            so = d / f"trace-{hashlib.sha256(src.read_bytes()).hexdigest()[:16]}.so"
            if not so.exists():
                t = tempfile.mktemp(dir=d)
                subprocess.run(["cc", "-O2", "-D_GNU_SOURCE", "-shared", "-fPIC", "-o", t, str(src), "-lm"], check=True, capture_output=True)
                os.replace(t, so)
            f = ctypes.CDLL(str(so)).amtflow_follow
            P, dd, l = ctypes.c_void_p, ctypes.c_double, ctypes.c_long
            f.argtypes, f.restype = [P, l, dd, dd, dd, dd, dd, l, l, P, P, P, P, P, P], l
            _LIB = f
        except (OSError, subprocess.CalledProcessError):
            pass
    return _LIB


_LIB = False


def follow(w, p, d, dx, h, ds, L, stop, lag, cap):
    f = _native()
    if f is None:
        return _follow(w, p, d, dx, h, ds, L, stop, lag, cap)
    w = np.ascontiguousarray(w, np.float32)
    X, D, M, st = np.empty((cap + 1, 3)), np.empty((cap + 1, 3)), np.empty(cap + 1), np.zeros(1, np.int64)
    p, d = np.array(p, np.float64), np.array(d, np.float64)
    n = f(w.ctypes.data, w.shape[1], dx, h, ds, L, stop, lag, cap, p.ctypes.data, d.ctypes.data, X.ctypes.data, D.ctypes.data, M.ctypes.data, st.ctypes.data)
    return X[: n + 1].copy(), M[: n + 1].copy(), int(st[0])


def trace_cores(w, L, frac=0.3, core=None, ref=None, max_lines=12):
    """closed (or open) core lines where |w| > frac * ref (default: the field's maximum). `core`: the core radius used to
    mark what a line already covers (default 3 cells). Each: dict(X [n,3] unwrapped, closed, winding, w_mean, w_min)"""
    w = np.ascontiguousarray(w, np.float32)
    N = w.shape[1]
    dx, mag = L / N, np.sqrt((w ** 2).sum(0))
    thr = frac * (ref if ref else mag.max())
    core = core or 3 * dx
    ds, h = 0.75 * dx, 0.6 * max(dx, core / 2)
    R = int(np.ceil(1.8 * core / dx))
    q = np.arange(-R, R + 1)
    ball = np.stack(np.meshgrid(q, q, q, indexing="ij"), -1).reshape(-1, 3)
    ball = ball[(ball ** 2).sum(1) <= (1.8 * core / dx) ** 2]
    free, lines = mag.copy(), []
    lag = int(np.ceil(6 * core / ds))
    cap = int(60 * L / ds / 4)
    cand = np.flatnonzero(free >= thr)                             # where a line may start; shrinks as lines are marked
    for _ in range(8 * max_lines):
        fc = free.ravel()[cand]
        cand, fc = cand[fc > 0], fc[fc > 0]
        if not len(cand) or len(lines) >= max_lines:
            break
        i = np.unravel_index(cand[fc.argmax()], free.shape)
        X, M, start = follow(w, np.array(i) * dx, w[(slice(None),) + i] / mag[i], dx, h, ds, L, 0.35 * thr, lag, cap)
        closed, start = start >= 0, max(start, 0)
        c = (np.round(X / dx).astype(int)[:, None] + ball[None]).reshape(-1, 3) % N
        free[c[:, 0], c[:, 1], c[:, 2]] = 0
        free[i] = 0
        if closed:
            X = X[start:].copy()
            g = X[0] - X[-1]
            wind = np.round(g / L)
            g = g - L * wind                                       # closing gap, spread along the line
            X += g * np.linspace(0, 1, len(X))[:, None]
            X, wind = X[:-1], (-wind).astype(int).tolist()
        else:
            wind = [0, 0, 0]
        if len(X) * ds < 4 * core:
            continue
        if lines:                                                  # the flank of a line already found, not a new one
            A = np.concatenate([l["X"][::2] for l in lines])
            e = X[::4, None] - A[None]
            e -= L * np.round(e / L)
            if ((e ** 2).sum(-1).min(1) < (1.2 * core) ** 2).mean() > 0.6:
                continue
        lines.append(dict(X=X, closed=closed, winding=wind, w_mean=float(np.mean(M[start:])), w_min=float(np.min(M[start:]))))
    return lines


def resample(X, n, wind=None, L=0.0):
    """n points at equal arc length on the closed polygon X"""
    end = X[:1] + (np.asarray(wind) * L if wind is not None else 0)
    Y = np.concatenate([X, end])
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Y, axis=0), axis=1))]
    t = np.linspace(0, s[-1], n, endpoint=False)
    return np.stack([np.interp(t, s, Y[:, i]) for i in range(3)], 1), s[-1]


def smooth(X, lam):
    """periodic Gaussian smoothing over arc length lam (sd) of an equally spaced closed curve"""
    n = len(X)
    step = np.linalg.norm(np.roll(X, -1, 0) - X, axis=1).mean()
    k = np.fft.fftfreq(n, 1 / n) * 2 * np.pi / (n * step)
    return np.fft.ifft(np.fft.fft(X, axis=0) * np.exp(-(k * lam) ** 2 / 2)[:, None], axis=0).real


def _gauss(A, B, same):
    """sum over segment pairs of the signed solid angle / 4 pi"""
    a0, a1, b0, b1 = A, np.roll(A, -1, 0), B, np.roll(B, -1, 0)
    r13 = b0[None] - a0[:, None]; r14 = b1[None] - a0[:, None]; r23 = b0[None] - a1[:, None]; r24 = b1[None] - a1[:, None]
    def u(x):
        nr = np.linalg.norm(x, axis=-1, keepdims=True)
        if STRICT:        # a zero cross product (collinear points) has no direction: its solid-angle term is exactly 0
            return np.where(nr > 0, x / np.where(nr > 0, nr, 1.0), 0.0)
        return x / np.maximum(nr, 1e-300)
    n1, n2, n3, n4 = u(np.cross(r13, r14)), u(np.cross(r14, r24)), u(np.cross(r24, r23)), u(np.cross(r23, r13))
    s = lambda x, y: np.arcsin(np.clip((x * y).sum(-1), -1, 1))
    om = s(n1, n2) + s(n2, n3) + s(n3, n4) + s(n4, n1)
    sg = np.sign((np.cross((b1 - b0)[None], (a1 - a0)[:, None]) * r13).sum(-1))
    om = om * sg
    if same:
        n = len(A)
        i = np.arange(n)
        for k in (-1, 0, 1):
            om[i, (i + k) % n] = 0
    return float(om.sum() / (4 * np.pi))


def writhe(X):
    return _gauss(X, X, True)


def linking(X, Y):
    return _gauss(X, Y, False)


def determinant(X, tries=8, seed=0):
    """|Delta(-1)| of the closed polygon X, from the projection with the fewest crossings"""
    rng, best = np.random.default_rng(seed), None
    n = len(X)
    for _ in range(tries):
        Q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
        Y = X @ Q.T
        p, r = Y[:, :2], np.roll(Y, -1, 0)[:, :2] - Y[:, :2]
        z, dz = Y[:, 2], np.roll(Y, -1, 0)[:, 2] - Y[:, 2]
        den = r[:, None, 0] * r[None, :, 1] - r[:, None, 1] * r[None, :, 0]
        q = p[None] - p[:, None]
        with np.errstate(divide="ignore", invalid="ignore"):
            t = (q[..., 0] * r[None, :, 1] - q[..., 1] * r[None, :, 0]) / den          # along i
            s = (q[..., 0] * r[:, None, 1] - q[..., 1] * r[:, None, 0]) / den          # along j
        ok = (t >= 0) & (t < 1) & (s >= 0) & (s < 1) & (abs(den) > 1e-30)
        i, j = np.nonzero(ok)
        far = (abs(i - j) > 1) & (abs(i - j) < n - 1)
        i, j = i[far], j[far]
        ti, sj = t[i, j], s[i, j]
        under = z[i] + ti * dz[i] < z[j] + sj * dz[j]                                  # i passes under j
        i, ti, j, sj = i[under], ti[under], j[under], sj[under]
        if best is None or len(i) < len(best[0]):
            best = (i, ti, j, sj)
    i, ti, j, sj = best
    c = len(i)
    if c < 3:
        return 1
    o = np.argsort(i + ti)
    pos, over = (i + ti)[o], (j + sj)[o]
    M = np.zeros((c, c))
    for k in range(c):                                 # arc k ends at undercrossing k; arc k+1 begins there
        M[k, k] -= 1
        M[k, (k + 1) % c] -= 1
        M[k, np.searchsorted(pos, over[k]) % c] += 2
    return int(round(abs(np.linalg.det(M[1:, 1:]))))


def min_gap(X, excl):
    """smallest distance between points of an equally spaced closed curve more than arc length `excl` apart"""
    n = len(X)
    step = np.linalg.norm(np.roll(X, -1, 0) - X, axis=1).mean()
    d = np.linalg.norm(X[:, None] - X[None], axis=-1)
    k = abs(np.arange(n)[:, None] - np.arange(n)[None])
    d[np.minimum(k, n - k) * step < excl] = np.inf
    return float(d.min())


def topology(lines, L, n=360, lam=0.0):
    """numbers for a set of traced lines: what the verdicts need"""
    C, rows = [], []
    for l in lines:
        if not l["closed"]:
            rows.append(dict(closed=False, n=len(l["X"])))
            continue
        X, s = resample(l["X"], n, l["winding"], L)
        if lam and not any(l["winding"]):
            X = smooth(X, lam)
            X, s = resample(X, n)
        r = dict(closed=True, length=float(s), winding=l["winding"], w_mean=l["w_mean"], w_min=l["w_min"])
        if not any(l["winding"]):
            r.update(writhe=writhe(X), det=determinant(X), gap=min_gap(X, s / 6),
                     r_rms=float(np.sqrt(((X - X.mean(0)) ** 2).sum(1).mean())), centre=X.mean(0).tolist())
            C.append((len(rows), X))
        rows.append(r)
    link = []
    for a in range(len(C)):
        for b in range(a):
            Y = C[b][1] + L * np.round((C[a][1].mean(0) - C[b][1].mean(0)) / L)       # nearest image
            link.append([C[b][0], C[a][0], round(linking(C[a][1], Y), 3)])
    return dict(n=len(rows), n_closed=sum(r["closed"] for r in rows), lines=rows, linking=link,
                length=sum(r.get("length", 0) for r in rows),
                centreline_helicity=float(sum(r.get("writhe", 0) for r in rows) + 2 * sum(x[2] for x in link)))


def torus_knot(p=2, q=3, R=1.0, r=0.5, n=720, mirror=False):
    f = np.arange(n) * 2 * np.pi / n
    rho = R + r * np.cos(q * f)
    return np.stack([rho * np.cos(p * f), rho * np.sin(p * f), (r if mirror else -r) * np.sin(q * f)], 1)


if __name__ == "__main__":
    f = np.arange(300) * 2 * np.pi / 300
    ring = np.stack([np.cos(f), np.sin(f), 0 * f], 1)
    link2 = np.stack([1 + np.cos(f), 0 * f, np.sin(f)], 1)
    fig8 = np.stack([(2 + np.cos(2 * f)) * np.cos(3 * f), (2 + np.cos(2 * f)) * np.sin(3 * f), np.sin(4 * f)], 1)
    got = [determinant(torus_knot(n=300)), determinant(ring), determinant(fig8), determinant(torus_knot(2, 5, n=300)),
           round(abs(linking(ring, link2)), 3), round(writhe(ring), 6), round(writhe(torus_knot()), 3), round(writhe(torus_knot(mirror=True)), 3)]
    print("det trefoil, ring, figure-8, T(2,5); link; writhes:", got)
    assert got[:4] == [3, 1, 5, 5] and got[4] == 1 and got[5] == 0 and abs(got[6] + got[7]) < 1e-9 and abs(got[6]) > 3
    # the C loop against the Python one, on a smooth knotted tube
    g = np.indices((48, 48, 48)).reshape(3, -1).T * (4.0 / 48)
    K = torus_knot(n=400, R=0.9, r=0.45) + 2.0
    T = np.roll(K, -1, 0) - np.roll(K, 1, 0)
    W = sum(np.exp(-((g - k) ** 2).sum(1) / 0.04)[:, None] * t for k, t in zip(K, T)).T.reshape(3, 48, 48, 48).astype(np.float32)
    i = np.unravel_index((W ** 2).sum(0).argmax(), (48,) * 3)
    q = (W, np.array(i) / 12.0, W[(slice(None),) + i] / np.linalg.norm(W[(slice(None),) + i]), 1 / 12.0, 0.05, 0.06, 4.0, 1e-3, 20, 2000)
    (x, m, j), (y, n, k) = _follow(*q), follow(*q)
    print("C tracer:", "compiled" if _native() else "NOT COMPILED", len(x), len(y), "closed on", j, k, "max difference", abs(x - y).max() if len(x) == len(y) else None)
    assert _native() and len(x) == len(y) and j == k >= 0 and abs(x - y).max() < 1e-9 and abs(m - n).max() < 1e-9
