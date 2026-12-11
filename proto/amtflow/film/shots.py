"""The shots: what each one shows (plate) and what is drawn over it (over). Words live in captions.json. See STORYBOARD.md.

A plate is a finished picture without words, saved once; words and bars are cheap to change afterwards. Every shot takes the
frame's shape and lays itself out again for 16:9 and 9:16."""
import json
import os
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy import ndimage
from scipy.spatial import cKDTree

import engine as E

sys.path.insert(0, str(E.HERE.parent))
CACHE = Path(os.environ.get("FILM_CACHE", Path.home() / "ilk-lanes/amtflow-film/cache"))
WORDS = json.loads((E.HERE / "captions.json").read_text())
GOLD, BLUE, VIOLET, PALE = (1.0, 0.70, 0.36), (0.45, 0.70, 1.0), (0.74, 0.58, 1.0), (0.9, 0.92, 0.96)
# when each knot's core line stops reading as a trefoil, in tau0: tables/lifetimes.json and runs.json of the night's report
LIFE = {"p": 1.50, "n": 2.50, "nxb": 1.50, "pe": 3.40, "ne": 2.40}


@lru_cache(None)
def run(tag):
    return E.Run(CACHE, tag)


def ease(x, a=0.0, b=1.0):
    x = float(np.clip((x - a) / (b - a), 0, 1))
    return x * x * (3 - 2 * x)


def mix(a, b, x):
    return a + (b - a) * x


class Fr:
    """a frame's shape and units; q = plate scale (march at q times the size, then enlarge)"""

    def __init__(self, W, H, q=0.5):
        self.W, self.H, self.tall, self.u, self.q = W, H, H > W, min(W, H) / 1080, q if min(W, H) >= 1080 else 0.8

    def halves(self):
        """two panels: side by side, or one above the other leaving room for the words"""
        W, H = self.W, self.H
        if not self.tall:
            return [(0, 0, W // 2, H), (W // 2, 0, W - W // 2, H)]
        h = int(0.40 * H)
        y = int(0.035 * H)
        return [(0, y, W, h), (0, y + h, W, h)]


def place(full, part, rect, feather=0.07):
    """lay a panel's light into the frame, soft at the edges that are not the frame's own"""
    x, y, w, h = rect
    H, W = full.shape[:2]
    m = np.ones((h, w), np.float32)
    fx, fy = max(2, int(feather * w)), max(2, int(feather * h))
    r = lambda n: E.np.sin(np.linspace(0, np.pi / 2, n)) ** 2
    if x > 0: m[:, :fx] *= r(fx)[None]
    if x + w < W: m[:, -fx:] *= r(fx)[::-1][None]
    if y > 0: m[:fy] *= r(fy)[:, None]
    if y + h < H: m[-fy:] *= r(fy)[::-1][:, None]
    full[y:y + h, x:x + w, :3] += part[..., :3] * m[..., None]
    full[y:y + h, x:x + w, 3] *= 1 - m * (1 - part[..., 3])


def blank(fr):
    a = np.zeros((fr.H, fr.W, 4), np.float32)
    a[..., 3] = 1
    return a


HUE = {"p": E.PROTON, "pe": E.PROTON, "n": E.NEUTRON, "ne": E.NEUTRON, "nxb": E.NEUTRON, "bad": E.NEUTRON, "ring": (0.62, 0.72, 0.86)}


def look(fr, rect, tag, t, tilt, turn, width, at=None, half=1.3, shift=(0, 0), dust=1.0, glow=1.0, medium=1.0, axis=None, knot=1.0):
    """one knot in one panel; `width` is the fm that must fit across the panel's shorter side"""
    r = run(tag)
    x, y, w, h = rect
    qw, qh = int(w * fr.q), int(h * fr.q)
    fov = 28.0
    dist = width * (h / min(w, h)) / (2 * np.tan(np.radians(fov / 2)))
    at = r.follow(t) if at is None else at
    cam = E.Cam(at, E.frame(r.axis if axis is None else axis, tilt, turn), dist, fov, shift)
    weak = r.meta["amplitude"] == "A2"
    f = r.at(t, at, half)
    lo, hi = (0.062, 4.0) if weak else (1.2, 80.0)
    if r.dye is not None:
        A, B = E.ramp(E.NEUTRON, glow=glow), E.ramp(E.PROTON, glow=glow)
    else:
        A, B = E.ramp(HUE[tag], glow=glow * (1.25 if weak else 1.0)), None
    A[:, 3] *= knot
    M = E.medium_ramp(medium) if r.s is not None and medium > 0 else E.NO_MEDIUM
    img, pk = E.volume(f, cam, qw, qh, A, B, M, lo=lo, hi=hi, smax=0.5, ds=1.15 if weak else 0.85)
    img = E.enlarge(img, w, h)
    if dust > 0 and r.tr is not None:
        if weak:
            E.trails(img, r, f, pk, cam, t, length=1.8, steps=9, groups=(0, 1), every=3, gain=0.060 * dust, width=0.95)
        else:
            E.trails(img, r, f, pk, cam, t, length=0.42, steps=9, groups=(0, 1, 2), every=1, gain=0.060 * dust, width=0.85)
            E.trails(img, r, f, pk, cam, t, length=0.9, steps=12, groups=(3,), every=1, gain=0.050 * dust, width=0.85)
    return img


# --------------------------------------------------------------------------------------------------- drawing over

def bar_panel(pic, fr, rect, name, colour, t, life, tmax, alpha):
    """name, and a life line that grows with time and stops where the knot is gone"""
    x, y, w, h = rect
    u = fr.u
    cx, L_ = x + w / 2, (430 if not fr.tall else 470) * u
    y0 = y + (58 if not fr.tall else 24) * u
    E.text(pic, name, cx, y0, 46 * u if not fr.tall else 52 * u, 640, "c", alpha)
    yb = y0 + (80 if not fr.tall else 90) * u
    E.box(pic, cx - L_ / 2, yb, cx + L_ / 2, yb + 5 * u, (1, 1, 1), 0.13 * alpha)
    z = min(t, life)
    E.box(pic, cx - L_ / 2, yb, cx - L_ / 2 + L_ * z / tmax, yb + 5 * u, colour, alpha)
    if t >= life:
        xe = cx - L_ / 2 + L_ * life / tmax
        k = ease(t - life, 0, 0.12)
        E.box(pic, xe - 2.5 * u, yb - 11 * u * k, xe + 2.5 * u, yb + 5 * u + 11 * u * k, colour, alpha)
        c = {GOLD: "p", BLUE: "n"}[colour]
        E.text(pic, "{%s:%.1f τ₀}" % (c, life), xe, yb + 20 * u, 40 * u if not fr.tall else 46 * u, 700, "c", alpha * k)


def tag_line(pic, fr, s, alpha=1.0):
    """the quiet corner label: what this is, where it comes from, what time it is"""
    u = fr.u
    if fr.tall:
        E.text(pic, "{d:" + s + "}", fr.W / 2, fr.H - 118 * u, 30 * u, 520, "c", alpha * 0.95, "b")
    else:
        E.text(pic, "{d:" + s + "}", 48 * u, fr.H - 34 * u, 25 * u, 520, "l", alpha * 0.95, "b")


def words(pic, fr, shot, s):
    """the shot's captions from captions.json: [from, to, text, (small line)]"""
    u = fr.u
    for c in WORDS[shot].get("captions", []):
        a = ease(s, c["from"], c["from"] + 0.28) * (1 - ease(s, c["to"] - 0.22, c["to"]))
        if a <= 0:
            continue
        rise = (1 - ease(s, c["from"], c["from"] + 0.4)) * 14 * u
        size = (66 if not fr.tall else 78) * u * c.get("size", 1.0)
        s_ = c["tall"] if fr.tall and "tall" in c else c["text"]
        y = fr.H - (88 if not fr.tall else 215) * u
        if c.get("small"):
            sm = c.get("small_tall", c["small"]) if fr.tall else c["small"]
            k = (34 if not fr.tall else 38) * u
            E.text(pic, "{d:" + sm.replace("\n", "}\n{d:") + "}", fr.W / 2, y + rise + 4 * u, k, 520, "c", a, "b")
            y -= (sm.count("\n") + 1) * k * 1.16 + 16 * u
        E.text(pic, s_, fr.W / 2, y + rise, size, 660, "c", a, "b")


def clock(t):
    return f"t = {t:.1f} τ₀"


# ---------------------------------------------------------------------------------------------------- the shots

class Shot:
    cut = 0.0                       # seconds of cross-fade into this shot
    expo = 1.0

    def __init__(self, dur):
        self.dur = dur

    def plate(self, fr, s, k):
        return E.finish(self.light(fr, s), k, exposure=self.expo, grey=self.grey(s), fade=self.fade(s))

    def grey(self, s): return 0.0
    def fade(self, s): return 1.0
    def over(self, pic, fr, s): pass


class Hook(Shot):
    """a close, living knot; pull back until it is one knot"""

    def t(self, s): return mix(0.62, 1.42, s / self.dur)

    def light(self, fr, s):
        k = ease(s, -1.2, self.dur + 0.6)
        return look(fr, (0, 0, fr.W, fr.H), "p", self.t(s), mix(38, 24, k), mix(-34, 12, k), mix(1.25, 2.35, k) * (1.0 if not fr.tall else 0.95),
                    shift=(0, mix(0.0, 0.10, k) if not fr.tall else 0.10))

    def over(self, pic, fr, s):
        tag_line(pic, fr, f"proton knot · plain fluid · simulation data · {clock(self.t(s))}", ease(s, 1.0, 1.6))


def knot_curve(b, n=720, scale=None):
    """his centre line (NG l.181) in fm at fixed arc length, for the rewinding picture"""
    import nucleon as N
    X = N.trefoil(b, n=n)
    return X * (scale or N.L_N / N.length(X))


def stroke(img, cam, X, head, colour, width, gain, closed=True):
    """draw a 3D curve up to `head` (0..1) of its length, nearer parts brighter"""
    H, W = img.shape[:2]
    X = np.concatenate([X, X[:1]]) if closed else X
    n = max(2, int(head * (len(X) - 1)) + 1)
    xy, z = cam.project(X[:n], W, H)
    near = np.clip((z.mean() - z) / 0.5 * 0.5 + 0.75, 0.25, 1.3)[:-1]
    tip = np.ones(n - 1)
    if head < 1:
        tip = 1 + 2.5 * np.exp(-np.arange(n - 1)[::-1] / 14)
    c = np.array(colour)[None] * (gain * near * tip)[:, None]
    E.lines(img, xy, width * near, c * 0.9)
    E.lines(img, xy, width * 0.45 * near, (0.35 + 0.65 * np.array(colour))[None] * (gain * near * tip)[:, None] * 0.8)


class Pair(Shot):
    """his two curves are drawn, then filled: the state at t = 0"""

    def light(self, fr, s):
        full = blank(fr)
        for (rect, tag, hue) in zip(fr.halves(), ("p", "n"), (E.PROTON, E.NEUTRON)):
            r, (x, y, w, h) = run(tag), rect
            turn, tilt = mix(-24, 62, s / self.dur), mix(16, 62, ease(s, 2.6, self.dur + 0.3))
            width = 2.35 if not fr.tall else 2.3
            fill = ease(s, 2.0, 3.2)
            sh = (0, 0.06) if not fr.tall else (0, -0.05)
            part = look(fr, rect, tag, 0.0, tilt, turn, width, at=r.mid, shift=sh, dust=0, knot=fill) if fill > 0 else blank(E_(w, h))
            cam = E.Cam(r.mid, E.frame(r.axis, tilt, turn), width * (h / min(w, h)) / (2 * np.tan(np.radians(14))), 28, sh)
            stroke(part, cam, r.core0[0], ease(s, 0.0, 2.1), hue, 2.6 * fr.u, 1.1 * (1 - 0.8 * fill))
            place(full, part, rect)
        return full

    def over(self, pic, fr, s):
        a = ease(s, 0.5, 1.0)
        for rect, name in zip(fr.halves(), ("{p:proton}", "{n:neutron}")):
            x, y, w, h = rect
            E.text(pic, name, x + w / 2, y + (58 if not fr.tall else 24) * fr.u, (46 if not fr.tall else 52) * fr.u, 640, "c", a)
        tag_line(pic, fr, "your centre lines, as they start the simulation · t = 0", a)


class E_:
    def __init__(self, w, h): self.W, self.H = w, h


class Race(Shot):
    """two knots, the same clock, a life line each"""

    def __init__(self, dur, tags, tmax, label, names=("{p:proton}", "{n:neutron}"), hold=0.0, span=None, width=2.5, tilt=(24, 34), turn=(-20, 40)):
        super().__init__(dur)
        self.tags, self.tmax, self.label, self.names, self.hold, self.width, self.tilt, self.turn = tags, tmax, label, names, hold, width, tilt, turn
        self.span = span or tmax

    def t(self, s): return float(np.clip((s - self.hold) / (self.dur - self.hold), 0, 1)) * self.tmax

    def light(self, fr, s):
        full, x = blank(fr), s / self.dur
        for rect, tag in zip(fr.halves(), self.tags):
            part = look(fr, rect, tag, self.t(s), mix(*self.tilt, x), mix(*self.turn, x), self.width, half=1.62 if tag in ("pe", "ne") else 1.3,
                        shift=(0, -0.07) if not fr.tall else (0, -0.06))
            place(full, part, rect)
        return full

    def over(self, pic, fr, s):
        a, t = ease(s, 0.05, 0.45), self.t(s)
        for rect, tag, name in zip(fr.halves(), self.tags, self.names):
            bar_panel(pic, fr, rect, name, GOLD if tag[0] == "p" else BLUE, t, LIFE[tag], self.span, a)
        tag_line(pic, fr, f"{self.label} · simulation data · {clock(t)}", a)


class Rewind(Shot):
    """the neutron's curve takes the proton's pitch at the same length (an illustration)"""

    def light(self, fr, s):
        import nucleon as N
        k = ease(s, 0.7, 2.5)
        X = knot_curve(mix(N.B_N, N.B_P, k))
        full = blank(fr)
        w = 2.2 if not fr.tall else 1.95
        cam = E.Cam(np.zeros(3), E.frame(N.D111, mix(80, 64, ease(s, 0, 3)), mix(-30, 14, s / self.dur)), w * (fr.H / min(fr.W, fr.H)) / (2 * np.tan(np.radians(14))), 28,
                    (0, 0.10))
        ghost = knot_curve(N.B_N)
        stroke(full, cam, ghost, 1.0, (0.4, 0.5, 0.62), 1.3 * fr.u, 0.10)
        stroke(full, cam, X, 1.0, E.NEUTRON, 4.2 * fr.u, 1.5)
        return full

    def over(self, pic, fr, s):
        tag_line(pic, fr, "illustration · the same length of tube, half the pitch", ease(s, 0.1, 0.5))


class Wall(Shot):
    """180 of the night's finished runs at once"""

    @staticmethod
    @lru_cache(None)
    def data():
        P = np.load(CACHE / "wall/pics.npy").astype(np.float32)
        M = json.loads((CACHE / "wall/meta.json").read_text())
        rng = np.random.default_rng(4)
        night = {r["id"] for r in json.loads((E.HERE / "night-runs.json").read_text())["rows"] if not r["synthetic"] and r["status"] == "done"}
        o = [i for i in rng.permutation(len(M)) if M[i]["run"] in night][:180]        # the night's report, not what finished since
        assert len(o) == 180
        return P[o], [M[i] for i in o]

    def light(self, fr, s):
        P, M = self.data()
        c, r = (18, 10) if not fr.tall else (10, 18)
        k = float(np.clip(s / self.dur, 0, 0.999)) * (P.shape[1] - 1); kf = k - int(k); k = int(k)
        z = np.exp(mix(np.log(4.2), 0, ease(s, 0.0, 3.1)))                     # pull back
        tile = min(fr.W / c, fr.H / r)
        ox, oy = (fr.W - tile * c) / 2, (fr.H - tile * r) / 2
        full = blank(fr)
        fx, fy = fr.W * (0.5 + 0.07 * (1 - 1 / z)), fr.H * (0.5 - 0.06 * (1 - 1 / z))
        n = P.shape[2]
        for i in range(c * r):
            x0, y0 = (ox + (i % c) * tile - fx) * z + fr.W / 2, (oy + (i // c) * tile - fy) * z + fr.H / 2
            S = tile * z
            if x0 + S < 0 or y0 + S < 0 or x0 > fr.W or y0 > fr.H:
                continue
            X0, Y0, X1, Y1 = int(np.floor(x0)), int(np.floor(y0)), int(np.ceil(x0 + S)), int(np.ceil(y0 + S))
            gx, gy = ((np.arange(X0, X1) + 0.5 - x0) / S * n - 0.5), ((np.arange(Y0, Y1) + 0.5 - y0) / S * n - 0.5)
            img = (1 - kf) * P[i, k] + kf * P[i, k + 1]
            if S < n:
                img = ndimage.gaussian_filter(img, 0.45 * n / S)
            q = ndimage.map_coordinates(img, np.meshgrid(gy, gx, indexing="ij"), order=1, mode="constant")
            e = 1 - ease_arr((np.hypot((gx + 0.5) / n - 0.5, ((gy + 0.5) / n - 0.5)[:, None]) - 0.36) / 0.15)    # round, soft tiles
            v = np.clip(np.log(np.maximum(q, 1e-4) * 28 / 2.2) / np.log(80 / 2.2), 0, 1) * e
            kind = M[i]["kind"]
            lut = E.ramp(E.PROTON if kind.startswith("p") and not kind.startswith("pi") else E.NEUTRON if kind.startswith("n") else (0.62, 0.72, 0.86))
            j = (v * 255).astype(int)
            col = lut[j, :3] * np.clip(v / 0.35, 0, 1)[..., None] ** 1.3 * 1.15
            a0, b0, a1, b1 = max(X0, 0), max(Y0, 0), min(X1, fr.W), min(Y1, fr.H)
            full[b0:b1, a0:a1, :3] += col[b0 - Y0:b1 - Y0, a0 - X0:a1 - X0]
        g = np.ones((fr.H, 1, 1), np.float32)                                  # dim behind the words
        yy = np.arange(fr.H) / fr.H
        g[:, 0, 0] = 1 - 0.88 * ease_arr((yy - (0.70 if not fr.tall else 0.72)) / 0.12) * ease(s, 0.2, 1.0)
        full[..., :3] *= g
        return full

    def over(self, pic, fr, s):
        tag_line(pic, fr, "180 of the finished runs · simulation data", ease(s, 0.4, 1.0))


def ease_arr(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


class Broke(Shot):
    """our first elastic run; it stops, greys out: from 1 tau0 its stress is not physical"""
    stop = 2.5

    def t(self, s): return min(s / self.stop, 1) * 1.1

    def light(self, fr, s):
        k = s / self.dur
        j = 0.0
        if s > self.stop:                                                       # a film jam: the last frames judder (an editing effect)
            j = [0.03, -0.02, 0.012, -0.006, 0.0][min(4, int((s - self.stop) * 14))]
        return look(fr, (0, 0, fr.W, fr.H), "bad", self.t(s), 36, mix(-20, 12, min(k, self.stop / self.dur)), 2.45 if not fr.tall else 2.2,
                    shift=(j, 0.12 + j), dust=0)

    def grey(self, s): return 0.94 * ease(s, self.stop, self.stop + 0.35)
    def fade(self, s): return 1 - 0.45 * ease(s, self.stop, self.stop + 0.5)

    def over(self, pic, fr, s):
        a = ease(s, 0.1, 0.5)
        tag_line(pic, fr, f"neutron knot · our first elastic code · simulation data · {clock(self.t(s))}" if s < self.stop else
                 "stopped here: from 1 τ₀ the computed stress was no longer physical", a)


class Solo(Shot):
    """one knot in his medium, the strain in violet shells"""

    def __init__(self, dur, tag, t0, t1, tilt, turn, width, label):
        super().__init__(dur)
        self.a = (tag, t0, t1, tilt, turn, width, label)

    def t(self, s): return mix(self.a[1], self.a[2], s / self.dur)

    def light(self, fr, s):
        tag, _, _, tilt, turn, width, _ = self.a
        x = s / self.dur
        return look(fr, (0, 0, fr.W, fr.H), tag, self.t(s), mix(*tilt, x), mix(*turn, x), mix(*width, x) * (0.9 if fr.tall else 1), half=1.75, shift=(0, 0.10), dust=1.0 if self.a[1] < 1 else 0.35)

    def over(self, pic, fr, s):
        tag_line(pic, fr, f"{self.a[6]} · simulation data · {clock(self.t(s))}", ease(s, 0.05, 0.5))


class Ring(Shot):
    """a plain ring, to the end of its run"""

    def t(self, s): return min(20.0, 20.0 * s / (self.dur - 0.5))

    def light(self, fr, s):
        r, t = run("ring"), self.t(s)
        c = r.centre
        at = np.array([np.interp(t, c[:, 0], ndimage.gaussian_filter1d(c[:, i], 6, mode="nearest")) for i in (1, 2, 3)])
        v = E.unit(c[-1, 1:] - c[0, 1:])
        k = s / self.dur
        return look(fr, (0, 0, fr.W, fr.H), "ring", t, mix(58, 40, k), mix(0, 40, k), 1.75 if not fr.tall else 1.55, at=at, half=0.85, shift=(0, 0.12), axis=-v)

    def over(self, pic, fr, s):
        tag_line(pic, fr, f"unknotted ring · plain fluid · simulation data · {clock(self.t(s))}", ease(s, 0.05, 0.5))


@lru_cache(None)
def tube_field():
    """distance to the proton's centre line on a grid, for the cut-open knot"""
    import nucleon as N
    X = knot_curve(N.B_P, 2880)
    n, half = 176, 1.12
    g = np.linspace(-half, half, n)
    G = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3)
    return cKDTree(X).query(G, workers=2)[0].reshape(n, n, n).astype(np.float32), half, g[1] - g[0]


class Hollow(Shot):
    """the knot cut open: ours is solid, his is hollow (an illustration)"""

    def light(self, fr, s):
        import nucleon as N
        d, half, dx = tube_field()
        rt = N.r_t(N.M_P)
        o = ease(s, 3.0, 4.6)                                                     # 0 solid, 1 hollow
        R, wd = o * rt * 1.02, mix(rt, 0.020, o ** 0.7)
        w = 30 * np.exp(-((d - R) / wd) ** 2) * np.where(d < R, 1.0, 1.0)
        ax = N.D111
        k = ease(s, 0.3, self.dur + 0.8)
        R_, U_, F_ = E.frame(ax, mix(34, 58, k), mix(8, 34, k))
        nrm = E.unit(-F_ * 0.93 - 0.36 * R_ + 0.1 * U_)                           # the cut faces us
        cut = mix(1.2, 0.10, ease(s, 0.3, 1.7))
        width = mix(2.15, 1.15, ease(s, 2.2, self.dur + 0.6)) * (1 if not fr.tall else 1.12)
        cam = E.Cam(np.zeros(3), (R_, U_, F_), width * (fr.H / min(fr.W, fr.H)) / (2 * np.tan(np.radians(14))), 28, (0, 0.12))
        A = E.ramp(E.PROTON, dens=mix(0.40, 0.085, o), power=mix(2.4, 1.6, o), glow=mix(1.0, 0.72, o))
        img, _ = E.volume(dict(w=w.astype(np.float32), lo=np.full(3, -half), dx=dx), cam, int(fr.W * fr.q), int(fr.H * fr.q), A, lo=1.6, hi=60.0, clip=(nrm, cut), ds=0.5)
        return E.enlarge(img, fr.W, fr.H)

    def over(self, pic, fr, s):
        tag_line(pic, fr, "illustration · the knot cut open", ease(s, 0.1, 0.5))


class Question(Shot):
    """two cross-sections of a hollow tube turning in the medium: the medium stays, or is dragged (an illustration)"""

    def light(self, fr, s):
        full = blank(fr)
        for rect, grip in zip(fr.halves(), (0, 1)):
            x, y, w, h = rect
            u = fr.u
            cx, cy = x + w / 2, y + h / 2 + (6 if not fr.tall else 34) * u
            R0, R1 = (112 if not fr.tall else 100) * u, (350 if not fr.tall else 320) * u
            a = ease(s, 0.0, 0.8)
            om, ts = 1.55, max(s - 0.5, 0.0)                                     # turning, rad/s
            r = np.linspace(R0 + 10 * u, R1, 46)
            z = (r - r[0]) / (90 * u)
            reach = 0.10 + 0.95 * ts                                             # how far the drag has spread
            drag = grip * 1.9 * (1 - np.exp(-om * ts / 2.6)) * np.exp(-z) * np.clip(1 - z / (reach * 2.2), 0, 1) ** 1.5
            web, wall = np.zeros_like(full), np.zeros_like(full)
            for j in range(36):
                th = 2 * np.pi * j / 36 + drag
                P = np.c_[cx + r * np.cos(th), cy + r * np.sin(th)]
                tw = np.abs(np.gradient(th, r)) * 60 * u if grip else np.zeros(len(r))
                b = (0.26 + 0.34 * np.clip(tw, 0, 1.2)) * np.clip((R1 - r) / (0.45 * (R1 - R0)), 0, 1) ** 0.8
                E.lines(full, P, 1.5 * u, np.array(E.MEDIUM)[None] * b[:-1, None] * a * 1.5, web)
            ph = np.linspace(0, 2 * np.pi, 181)
            C = np.c_[cx + R0 * np.cos(ph), cy + R0 * np.sin(ph)]
            E.lines(full, C, 4.2 * u, np.array(E.PROTON) * 0.45 * a, wall)
            for m in range(5):                                                   # bright marks show the wall turning
                th = om * ts + 2 * np.pi * m / 5 - np.linspace(0, 0.85, 26)
                e = (1 - np.linspace(0, 1, 26)) ** 1.8
                E.lines(full, np.c_[cx + R0 * np.cos(th), cy + R0 * np.sin(th)], 5.0 * u, (np.array([1.0, 0.72, 0.4])[None] * e[:-1, None]) * 1.15 * a, wall)
            full += web + wall
        return full

    def over(self, pic, fr, s):
        for rect, key in zip(fr.halves(), ("left", "right")):
            x, y, w, h = rect
            t0 = WORDS["question"]["choices"][key]
            E.text(pic, t0["text"], x + w / 2, y + (58 if not fr.tall else 16) * fr.u, (64 if not fr.tall else 70) * fr.u, 680, "c", ease(s, t0["from"], t0["from"] + 0.35))
        tag_line(pic, fr, WORDS["question"]["quiet"], ease(s, 0.2, 0.7))


class Helium(Shot):
    """4He from his placements: four knots, the colour carried along with the fluid"""

    def __init__(self, dur, tag="he4", t0=0.0, t1=2.7):
        super().__init__(dur)
        self.tag, self.t0, self.t1 = tag, t0, t1

    def t(self, s): return mix(self.t0, self.t1, s / self.dur)

    def light(self, fr, s):
        x = s / self.dur
        he = self.tag == "he4"
        return look(fr, (0, 0, fr.W, fr.H), self.tag, self.t(s), mix(26, 52, x), mix(-30, 34, x), (3.7 if he else 2.9) * (0.92 if fr.tall else 1), half=2.1 if he else 1.8,
                    axis=(0, 0, 1) if he else (1, 0.15, 0.3), shift=(0, 0.0), dust=0)

    def over(self, pic, fr, s):
        a = 1.0
        E.text(pic, WORDS["loops"][self.tag], fr.W / 2, (58 if not fr.tall else 150) * fr.u, (50 if not fr.tall else 60) * fr.u, 640, "c", a)
        tag_line(pic, fr, f"plain fluid · simulation data · {clock(self.t(s))}", a)


class Answer(Helium):
    """the last picture: four living knots"""

    def light(self, fr, s):
        x = s / self.dur
        return look(fr, (0, 0, fr.W, fr.H), "he4", self.t(s), mix(30, 46, x), mix(-26, 16, x), (mix(2.95, 3.35, x) if fr.tall else mix(3.5, 3.8, x)), half=2.1, axis=(0, 0, 1), shift=(0, 0.12 if fr.tall else 0.17), dust=0)

    def fade(self, s): return 1 - ease(s, self.dur - 0.7, self.dur)

    def over(self, pic, fr, s):
        tag_line(pic, fr, f"⁴He, from your placements · plain fluid · simulation data · {clock(self.t(s))}", ease(s, 0.1, 0.6) * (1 - ease(s, self.dur - 0.7, self.dur - 0.1)))


class Versus(Race):
    """the same proton in a plain fluid and in his medium"""

    def over(self, pic, fr, s):
        for rect, name in zip(fr.halves(), self.names):
            x, y, w, h = rect
            E.text(pic, name, x + w / 2, y + (58 if not fr.tall else 24) * fr.u, (46 if not fr.tall else 52) * fr.u, 640, "c")
        tag_line(pic, fr, f"{self.label} · simulation data · {clock(self.t(s))}")


FILM = [
    ("hook", Hook(4.4)),
    ("pair", Pair(6.6)),
    ("race", Race(10.6, ("p", "n"), 3.1, "plain fluid · τ₀ = 0.378 fm/c", hold=0.35)),
    ("rewind", Rewind(3.6)),
    ("same", Race(6.6, ("p", "nxb"), 2.3, "plain fluid", ("{p:proton}", "{n:neutron, rewound}"), span=3.1)),
    ("wall", Wall(5.4)),
    ("broke", Broke(5.8)),
    ("runs", Solo(6.2, "pe", 0.0, 1.5, (30, 40), (-30, 25), (2.5, 2.75), "proton knot · your medium, wall speed vₛ")),
    ("flip", Race(9.4, ("pe", "ne"), 4.1, "your medium, wall speed vₛ", width=3.0, span=4.1, hold=0.2)),
    ("fade", Solo(6.4, "pe", 4.1, 10.0, (40, 30), (25, 75), (2.9, 3.1), "proton knot · your medium")),
    ("ring", Ring(4.4)),
    ("hollow", Hollow(8.0)),
    ("question", Question(5.6)),
    ("answer", Answer(5.0, "he4", 0.15, 1.05)),
]
LOOPS = {
    "loop-fluid-vs-medium": ("versus", Versus(11.0, ("p", "pe"), 3.2, "the same proton knot · medium at wall speed vₛ", ("plain fluid", "{m:your medium}"), width=2.8)),
    "loop-proton-neutron": ("pn", Versus(11.0, ("p", "n"), 3.2, "plain fluid")),
    "loop-helium4": ("he4", Helium(12.0)),
}
DISSOLVE = {"pair": 0.5, "rewind": 0.35, "wall": 0.3, "runs": 0.3, "fade": 0.35, "ring": 0.35, "hollow": 0.35, "question": 0.45, "answer": 0.5}
LOOP_FADE = 1.0                                                                  # a loop's end melts into its start
