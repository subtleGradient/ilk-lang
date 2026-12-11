"""The film's renderer: numpy wrappers of film.c, a camera, the colours, tracers, glow and text. CPU only.

Colour means one thing everywhere: amber = proton, blue = neutron, violet = the medium's strain, white = neither.
Brightness = vorticity, on a log scale of about two decades (HANDOFF.md: the stored video grid has faint streaks 3 decades down)."""
import ctypes
import json
import os
import subprocess
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

HERE = Path(__file__).resolve().parent
TAU0 = 0.37758
PROTON, NEUTRON, MEDIUM, WHITE = (1.0, 0.43, 0.07), (0.07, 0.36, 1.0), (0.62, 0.34, 1.0), (0.86, 0.90, 0.96)


def _lib():
    so = HERE / f"_film.{os.uname().machine}.so"
    src = HERE / "film.c"
    if not so.exists() or so.stat().st_mtime < src.stat().st_mtime:
        tmp = so.with_suffix(f".{os.getpid()}.tmp")
        omp = [] if os.uname().sysname == "Darwin" else ["-fopenmp"]
        subprocess.run(["cc", "-O3", "-march=native", "-ffast-math", *omp, "-shared", "-fPIC", "-o", str(tmp), str(src), "-lm"], check=True)
        tmp.rename(so)
    return ctypes.CDLL(str(so))


L = _lib()
F_, I_ = ctypes.c_float, ctypes.c_int


def _p(a):
    return a.ctypes.data_as(ctypes.c_void_p)


def _f(a):
    return np.ascontiguousarray(a, np.float32)


def _n(a):
    return np.array(a, np.int32)


def flow_map(u0, u1, a, dt, sub, on=None):
    u0, u1, n = _f(u0), _f(u1), _n(u0.shape[1:])
    out = np.empty((*u0.shape[1:], 6), np.float32)
    L.flow_map(_p(u0), _p(u1), _p(n), F_(a), F_(dt), I_(sub), None if on is None else _p(on), _p(out))
    return out


def flow_blend(f0, f1, mp, r, a, on=None):
    f0, f1, n, m = _f(f0), _f(f1), _n(f0.shape), _n(mp.shape[:3])
    out = np.empty(f0.shape, np.float32)
    L.flow_blend(_p(f0), _p(f1), _p(n), _p(mp), _p(m), F_(r), F_(a), None if on is None else _p(on), _p(out))
    return out


def mip(w, R, U, F, px, size):
    w = _f(w)
    out = np.empty((size, size), np.float32)
    L.mip(_p(w), _p(_n(w.shape)), _p(_f(R)), _p(_f(U)), _p(_f(F)), F_(px), I_(size), _p(out))
    return out


def unit(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


def frame(axis, tilt, turn, roll=0.0):
    """camera axes (right, up, forward) looking at the origin from `tilt` degrees off `axis`, turned by `turn` degrees about it"""
    ax = unit(axis)
    a = unit(np.cross(ax, [0.31, 0.22, 0.92] if abs(ax[2]) < 0.9 else [1.0, 0.1, 0.05]))
    b = np.cross(ax, a)
    tu, ti = np.radians(turn), np.radians(tilt)
    side = np.cos(tu) * a + np.sin(tu) * b
    pos = np.cos(ti) * ax + np.sin(ti) * side
    up = unit(np.cos(ti) * side - np.sin(ti) * ax) * -1
    fwd = -pos
    right = unit(np.cross(fwd, up))
    if roll:
        r = np.radians(roll)
        right, up = np.cos(r) * right + np.sin(r) * up, np.cos(r) * up - np.sin(r) * right
    return right, up, fwd


def ramp(hue, dens=0.34, power=2.6, glow=1.0, hot=0.72):
    """colour and density along the brightness scale: nearly black hue -> hue -> nearly white where the spin is strongest"""
    x = np.linspace(0, 1, 256)
    h = np.array(hue)
    deep = h ** 2.2 * 0.22
    k = np.clip(x / hot, 0, 1)[:, None] ** 1.5
    j = (np.clip((x - hot) / (1 - hot), 0, 1) ** 1.3)[:, None]
    c = (deep + k * (h - deep)) * (1 - j) + (0.45 * h + 0.55) * j
    e = (0.10 + 0.75 * x ** 2.2 + 2.6 * np.clip((x - hot) / (1 - hot), 0, 1) ** 1.6)[:, None] * glow
    d = dens * np.clip((x - 0.09) / 0.91, 0, 1) ** power
    return np.concatenate([c * e, d[:, None]], 1).astype(np.float32)


NO_MEDIUM = np.zeros((256, 4), np.float32)


def medium_ramp(gain=1.0, levels=(0.05, 0.12, 0.23, 0.40), width=0.012, haze=0.00012, dens=0.0030):
    """the medium's strain as thin glowing shells, one per level of |e| / smax, in a faint haze; nearly transparent"""
    x = np.linspace(0, 1, 256)
    b = sum(np.exp(-0.5 * ((x - l) / (width * (0.6 + 1.2 * l))) ** 2) * (1.0 - 1.1 * l) for l in levels)
    d = haze * np.clip(x / 0.3, 0, 1) + dens * b
    c = np.array(MEDIUM)[None] * (0.9 + 0.5 * x[:, None]) + 0.25 * x[:, None] ** 2
    return np.concatenate([c * 0.75 * gain, d[:, None]], 1).astype(np.float32)


class Run:
    """one cached run (prep.py), read by region and time"""

    def __init__(self, cache, tag):
        d = Path(cache) / tag
        self.tag, self.meta = tag, json.loads((d / "meta.json").read_text())
        assert self.meta["synthetic"] is False
        self.box, self.n, self.m, self.t = self.meta["box"], self.meta["n"], self.meta["m"], np.array(self.meta["t"])
        self.w, self.u = np.load(d / "w.npy", mmap_mode="r"), np.load(d / "u.npy", mmap_mode="r")
        self.s = np.load(d / "s.npy", mmap_mode="r") if (d / "s.npy").exists() else None
        self.dye = np.load(d / "dye.npy", mmap_mode="r") if (d / "dye.npy").exists() else None
        self.tr = np.load(d / "tr.npy", mmap_mode="r") if (d / "tr.npy").exists() else None
        self.core0, self.centre = np.load(d / "core0.npy"), np.load(d / "centre.npy")
        R = np.array(self.meta["rotation"]) if self.meta["rotation"] else np.eye(3)
        self.axis = R @ np.ones(3) / np.sqrt(3)
        self.mid = np.full(3, self.box / 2) + np.array(self.meta["offset"] or [0, 0, 0])
        self._vol = lru_cache(10)(self._vol)
        self._on = lru_cache(3)(self._on)
        self.slow = self.meta["amplitude"] == "A2"                 # his wall speed: next to no motion between stored frames
        f = d / "spin.npy"                                         # enstrophy-weighted centre over time, for the camera
        if not f.exists():
            g = np.arange(0, self.n, 4) * self.box / self.n
            c = []
            for k in range(len(self.t)):
                q = np.asarray(self.w[k, ::4, ::4, ::4], np.float32) ** 2
                c.append([(q.sum(tuple(j for j in range(3) if j != i)) * g).sum() / q.sum() for i in range(3)])
            np.save(f, np.array(c))
        c = np.load(f)
        self.spin = np.stack([ndimage.gaussian_filter1d(c[:, i], 4, mode="nearest") for i in range(3)], 1)

    def follow(self, t):
        return np.array([np.interp(t, self.t, self.spin[:, i]) for i in range(3)])

    def _vol(self, name, i, lo, size, n):
        a = getattr(self, name)[i]
        ix = [np.arange(l, l + size) % n for l in lo]
        if a.ndim == 4:
            return np.stack([a[c][np.ix_(*ix)] for c in range(3)]).astype(np.float32)
        return a[np.ix_(*ix)].astype(np.float32)

    def _on(self, i, mlo, msize, flo, size, floor):
        """coarse cells near visible vorticity in either frame; the rest needs no work"""
        w = np.maximum(self._vol("w", i, flo, size, self.n), self._vol("w", i + 1, flo, size, self.n)) > floor
        k = np.zeros((msize,) * 3, np.uint8)
        ix = np.minimum((np.arange(size) * self.m / self.n).astype(int), msize - 1)
        e = np.r_[np.flatnonzero(np.diff(ix, prepend=-1)), size]
        for a in range(3):
            w = np.logical_or.reduceat(w, e[:-1], axis=a)
        k[tuple(slice(0, q) for q in w.shape)] = w
        return np.ascontiguousarray(ndimage.maximum_filter(k, 9))

    def at(self, t, centre, half, floor=1.0):
        """fields at time t (tau0) in a cube of half-width `half` fm: dict(w, s, dye, lo (fm), dx)"""
        i = int(np.clip(np.searchsorted(self.t, t, "right") - 1, 0, len(self.t) - 2))
        a = float(np.clip((t - self.t[i]) / (self.t[i + 1] - self.t[i]), 0, 1))
        r = self.m / self.n                                        # coarse voxels per fine voxel
        mdx, dx = self.box / self.m, self.box / self.n
        msize = int(2 * half / mdx) + 2
        # the region starts on a point shared by both grids
        q = np.gcd(self.n, self.m)
        step = self.box / q
        base = np.floor((np.asarray(centre) - half) / step).astype(int)
        mlo, flo = tuple(int(b) * (self.m // q) for b in base), tuple(int(b) * (self.n // q) for b in base)
        msize += self.m // q
        size = int((msize - 1) / r)
        g = lambda name, k, lo, sz, n: self._vol(name, k, lo, sz, n)
        out = dict(lo=np.array(flo) * dx, dx=dx, s=None, dye=None)
        if self.slow:
            out["w"] = _blend(g("w", i, flo, size, self.n), g("w", i + 1, flo, size, self.n), a)
        else:
            on = self._on(i, mlo, msize, flo, size, floor)
            dt = (self.t[i + 1] - self.t[i]) * TAU0 / mdx
            mp = flow_map(g("u", i, mlo, msize, self.m), g("u", i + 1, mlo, msize, self.m), a, dt, max(2, int(np.ceil((self.t[i + 1] - self.t[i]) / 0.04))), on)
            out["w"] = flow_blend(g("w", i, flo, size, self.n), g("w", i + 1, flo, size, self.n), mp, r, a, on)
        if self.s is not None:                                     # strain is a slow field: a plain blend is enough
            out["s"] = _blend(g("s", i, flo, size, self.n), g("s", i + 1, flo, size, self.n), a)
        if self.dye is not None:
            d = flow_blend(g("dye", i, mlo, msize, self.m), g("dye", i + 1, mlo, msize, self.m), mp, 1.0, a)
            z = (np.arange(size) * r)
            out["dye"] = _f(_lin(_lin(_lin(d, z, 0), z, 1), z, 2))
        return out

    def tracers(self, t):
        """positions at time t, smooth through the stored ones (Catmull-Rom)"""
        T = self.meta["tr_t"]
        i = int(np.clip(np.searchsorted(T, t, "right") - 1, 0, len(T) - 2))
        a = float(np.clip((t - T[i]) / (T[i + 1] - T[i]), 0, 1))
        P = [np.asarray(self.tr[np.clip(k, 0, len(T) - 1)]) for k in (i - 1, i, i + 1, i + 2)]
        return 0.5 * (2 * P[1] + a * (P[2] - P[0]) + a * a * (2 * P[0] - 5 * P[1] + 4 * P[2] - P[3]) + a ** 3 * (3 * P[1] - P[0] - 3 * P[2] + P[3]))


def _blend(f, g, a):
    o = f * (1 - a)
    o += a * g
    return o


def _lin(a, x, axis):
    i = np.minimum(x.astype(int), a.shape[axis] - 2)
    f = (x - i).reshape([-1 if k == axis else 1 for k in range(3)]).astype(np.float32)
    return np.take(a, i, axis) * (1 - f) + np.take(a, i + 1, axis) * f


class Cam:
    """look at `at` (fm) from `dist` fm along axes (R, U, F); fov in degrees, vertical. shift moves the picture's centre, in
    units of half the height"""

    def __init__(self, at, axes, dist, fov=30, shift=(0, 0)):
        self.R, self.U, self.F = (np.asarray(a, float) for a in axes)
        self.tan = np.tan(np.radians(fov / 2))
        self.pos = np.asarray(at, float) - dist * self.F - shift[0] * self.tan * dist * self.R - shift[1] * self.tan * dist * self.U

    def vec(self, lo, dx):
        return np.r_[(self.pos - lo) / dx, self.R, self.U, self.F, self.tan].astype(np.float32)

    def project(self, X, W, H):
        d = X - self.pos
        z = d @ self.F
        return np.stack([W / 2 + (d @ self.R) / z / self.tan * H / 2, H / 2 - (d @ self.U) / z / self.tan * H / 2], -1), z


def volume(f, cam, W, H, lutA, lutB=None, lutM=NO_MEDIUM, lo=0.35, hi=45.0, smax=0.5, clip=None, lamp=(-0.45, 0.7, -0.55), ds=0.85):
    """-> (H, W, 4) light and what still gets through, and the packed volume for tracer shading"""
    w, n = _f(f["w"]), _n(f["w"].shape)
    lam = unit(lamp[0] * cam.R + lamp[1] * cam.U + lamp[2] * cam.F)
    v = np.empty((*w.shape, 4), np.float32)
    dye = None if f.get("dye") is None else _f(f["dye"])
    med = None if f.get("s") is None or lutM is NO_MEDIUM else _f(np.clip(f["s"] / smax, 0, 1))
    L.pack(_p(w), _p(dye) if dye is not None else None, _p(med) if med is not None else None, _p(n), F_(lo), F_(hi), _p(_f(lam)), F_(0.045 / f["dx"]), _p(v))
    img = np.empty((H, W, 4), np.float32)
    lutA = _f(lutA).copy(); lutB = lutA if lutB is None else _f(lutB).copy()
    k = f["dx"] / 0.015625                                        # densities are per 1/64 fm, whatever the grid
    la, lb, lm = lutA.copy(), lutB.copy(), _f(lutM).copy()
    for q in (la, lb, lm):
        q[:, 3] *= k
    c = np.zeros(4, np.float32) if clip is None else np.r_[clip[0], (clip[1] - np.dot(clip[0], f["lo"])) / f["dx"]].astype(np.float32)
    cv = cam.vec(f["lo"], f["dx"])
    L.march(_p(v), _p(n), _p(cv), _p(la), _p(lb), _p(lm), _p(c), F_(ds), I_(W), I_(H), _p(img))
    return img, (v, n, cv, la, lm)


def trails(img, run, f, packed, cam, t, length=0.35, steps=7, colour=WHITE, gain=0.10, width=0.9, groups=(0, 1, 2, 3), every=1, near=None):
    """short tails behind the tracer particles, dimmed where the knot hides them"""
    H, W = img.shape[:2]
    if run.tr is None or gain <= 0:
        return
    ids = np.concatenate([np.arange(g * 1024, (g + 1) * 1024, every) for g in groups])
    ts = t - length * np.linspace(0, 1, steps)
    X = np.stack([run.tracers(max(s, 0.0))[ids] for s in ts])
    v, n, cv, la, lm = packed
    P = _f((X[0] - f["lo"]) / f["dx"])
    T = np.empty(len(ids), np.float32)
    L.shade_points(_p(v), _p(n), _p(cv), _p(la), _p(lm), _p(P), I_(len(ids)), F_(1.5), _p(T))
    xy, z = cam.project(X, W, H)
    sc = H / 1080
    S = []
    c = np.array(colour) * gain
    for k in range(steps - 1):
        fade = (1 - k / (steps - 1)) ** 1.6
        l = np.linalg.norm(xy[k] - xy[k + 1], axis=1) / sc
        b = fade * T * np.clip(6.0 / (l + 2.0), 0.25, 1.6)
        S.append(np.c_[xy[k], xy[k + 1], np.full(len(ids), width * sc), b[:, None] * c])
    S = _f(np.concatenate(S))
    S = S[(z.min(0).repeat(1)[np.tile(np.arange(len(ids)), steps - 1)] > 0.1)]
    L.segments(_p(S := np.ascontiguousarray(S)), I_(len(S)), I_(W), I_(H), I_(0), _p(img))


def lines(img, xy, width, colour, layer=None):
    """polyline through pixel points"""
    H, W = img.shape[:2]
    xy = np.asarray(xy, float)
    c = np.broadcast_to(np.asarray(colour, float), (len(xy) - 1, 3))
    S = _f(np.c_[xy[:-1], xy[1:], np.broadcast_to(width, (len(xy) - 1,)), c])
    if layer is None:
        layer = np.zeros_like(img)
        L.segments(_p(S), I_(len(S)), I_(W), I_(H), I_(1), _p(layer))
        img += layer
    else:                                                         # several lines share a layer; the caller adds it
        L.segments(_p(S), I_(len(S)), I_(W), I_(H), I_(1), _p(layer))


# ------------------------------------------------------------------------------------------------ finishing

@lru_cache(4)
def _grain(H, W):
    g = np.random.default_rng(7).normal(size=(H + 64, W + 64)).astype(np.float32)
    return _f(ndimage.gaussian_filter(g, 0.6) / 0.48)


@lru_cache(4)
def _back(H, W):
    """a very dark blue-black ground, a little lighter in the middle"""
    y, x = np.mgrid[:H, :W].astype(np.float32)
    r = np.hypot((x - W / 2) / max(W, H), (y - H / 2) / max(W, H))
    g = np.exp(-(r / 0.42) ** 2)[..., None]
    return _f(np.array([0.0030, 0.0036, 0.0065]) + g * np.array([0.0060, 0.0075, 0.0155]))


def finish(img, frame_no, exposure=1.0, bloom=0.55, fade=1.0, grey=0.0):
    """HDR light -> float picture in [0,1]: ground, glow, film curve, grain"""
    H, W = img.shape[:2]
    k = 2 * max(1, min(H, W) // 360)
    c = img[:H - H % k, :W - W % k, :3].reshape(H // k, k, W // k, k, 3).mean((1, 3)) * exposure
    c = np.minimum(c, 6.0)
    px = min(H, W) / 1080 / k
    g = _f(sum(wt * ndimage.gaussian_filter(c, (sg * px, sg * px, 0), truncate=3) for sg, wt in ((10, 0.5), (36, 0.32), (110, 0.18))))
    o = np.random.default_rng(frame_no).integers(0, 64, 2)
    gr = _grain(H, W)
    out = np.empty((H, W, 3), np.float32)
    gp = ctypes.c_void_p(gr.ctypes.data + 4 * int(o[0] * gr.shape[1] + o[1]))
    L.develop(_p(_f(img)), _p(g), I_(g.shape[1]), I_(g.shape[0]), _p(_back(H, W)), gp, I_(gr.shape[1]), I_(W), I_(H), F_(exposure), F_(bloom), F_(fade), F_(grey), _p(out))
    return out


def enlarge(a, W, H):
    out = np.empty((H, W, 4), np.float32)
    L.enlarge(_p(_f(a)), I_(a.shape[1]), I_(a.shape[0]), I_(W), I_(H), _p(out))
    return out


FONT = next((p for p in (HERE / "AdwaitaSans-Regular.ttf", Path("/usr/share/fonts/Adwaita/AdwaitaSans-Regular.ttf")) if p.exists()), None)


@lru_cache(64)
def font(size, weight):
    f = ImageFont.truetype(str(FONT), int(round(size)))
    ax = f.get_variation_axes()
    f.set_variation_by_axes([min(32, a["maximum"]) if b"ptical" in a["name"] else weight for a in ax])
    return f


def _rich(s):
    """'{p:proton} and {n:neutron}' -> [(text, colour)]"""
    col = dict(p=(255, 190, 106), n=(128, 190, 255), m=(199, 160, 255), d=(150, 158, 172))
    out, i = [], 0
    while i < len(s):
        if s[i] == "{" and s[i + 2] == ":":
            j = s.index("}", i)
            out.append((s[i + 3:j], col[s[i + 1]])); i = j + 1
        else:
            j = s.find("{", i + 1)
            j = len(s) if j < 0 else j
            out.append((s[i:j], (244, 246, 250))); i = j
    return out


@lru_cache(256)
def text_layer(s, size, weight, align, leading=1.16):
    """-> (RGBA float array, premultiplied, with a soft dark halo so it reads over light)"""
    f = font(size, weight)
    rows = [_rich(r) for r in s.split("\n")]
    wid = [sum(f.getlength(a) for a, _ in r) for r in rows]
    pad = int(size * 0.7)
    W, lh = int(max(wid)) + 2 * pad, size * leading
    H = int(lh * len(rows)) + 2 * pad
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, r in enumerate(rows):
        x = pad + {"l": 0, "c": (max(wid) - wid[i]) / 2, "r": max(wid) - wid[i]}[align]
        for a, c in r:
            d.text((x, pad + i * lh + size * 0.92), a, font=f, fill=c + (255,), anchor="ls")
            x += f.getlength(a)
    a = np.asarray(im, np.float32) / 255
    al = a[..., 3]
    halo = np.clip(ndimage.gaussian_filter(al, size * 0.16) * 1.1 + ndimage.gaussian_filter(al, size * 0.05) * 0.5, 0, 0.72)
    A = al + halo * (1 - al)
    return np.concatenate([a[..., :3] * al[..., None], A[..., None]], -1), pad


def text(pic, s, x, y, size, weight=640, align="l", alpha=1.0, anchor="t"):
    """draw on a finished picture. (x, y) is the text block's corner: left, centre or right by align; top or bottom by anchor"""
    if alpha <= 0.003 or not s:
        return
    a, pad = text_layer(s, float(size), int(weight), align)
    h, w = a.shape[:2]
    X = int(round(x - {"l": pad, "c": w / 2, "r": w - pad}[align]))
    Y = int(round(y - (pad if anchor == "t" else h - pad if anchor == "b" else h / 2)))
    H, W = pic.shape[:2]
    x0, y0, x1, y1 = max(X, 0), max(Y, 0), min(X + w, W), min(Y + h, H)
    if x1 <= x0 or y1 <= y0:
        return
    q = a[y0 - Y:y1 - Y, x0 - X:x1 - X] * alpha
    pic[y0:y1, x0:x1] = pic[y0:y1, x0:x1] * (1 - q[..., 3:4]) + q[..., :3]


def box(pic, x0, y0, x1, y1, colour, alpha=1.0):
    """filled bar with sub-pixel ends"""
    H, W = pic.shape[:2]
    if x1 <= x0 or alpha <= 0:
        return
    X = np.clip(np.minimum(np.arange(W) + 1, x1) - np.maximum(np.arange(W), x0), 0, 1)
    Y = np.clip(np.minimum(np.arange(H) + 1, y1) - np.maximum(np.arange(H), y0), 0, 1)
    i, j = np.nonzero(Y)[0], np.nonzero(X)[0]
    if len(i) and len(j):
        s = np.s_[i[0]:i[-1] + 1, j[0]:j[-1] + 1]
        a = (Y[i][:, None] * X[j][None])[..., None] * alpha
        pic[s] = pic[s] * (1 - a) + a * np.array(colour, np.float32)
