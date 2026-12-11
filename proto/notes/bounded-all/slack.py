"""slack: how much of today's tolerance, and of the tighter one the bounded harnesses propose, each tier uses.

    tools/ilk-remote cake -- ilk-python proto/notes/bounded-all/slack.py          c99, aarch64, metal
    tools/ilk-remote tosh -- ilk-python proto/notes/bounded-all/slack.py          c99, x86_64_v3, vulkan
    (agx: gold only, so not run; its kernels are vulkan's.)

The bins and both tolerances are read from laws/<col>_bounded.result.json. The inputs are drawn here, in NumPy, from the same
families as the harnesses but fewer of them: a figure is a lower bound on a tier's worst error. The bounded run's own
aarch64 figures come from many more. Writes slack-<platform>.json beside this file."""
import ctypes
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / "ilk")]
import ilk  # noqa: E402

CLAMP = -87.33654
rng = np.random.default_rng(20261211)
PKGS = {"common": ["expneg", "gelu", "softmax"], "mayaz": ["ln", "rope", "geglu"]}
only = sys.argv[1:]


def floats(lo_bits, hi_bits, step, sign):
    w = np.arange(lo_bits + int(rng.integers(step)), hi_bits, step, dtype=np.uint64).astype(np.uint32) | np.uint32(sign << 31)
    return w.view(np.float32)


def pat(v):
    return int(np.float32(v).view(np.uint32))


def chunks(x, n):
    for i in range(0, x.size // n * n, n):
        yield x[i:i + n]


def mixture(step):
    """The float32s that matter to exp and erfc, every step-th, both signs, and a few of all the others."""
    return np.concatenate([floats(pat(2.0 ** -30), pat(16.0), step, s) for s in (0, 1)] + [floats(0, 0x7F800000, 9973, s) for s in (0, 1)])


def gelu(x):
    from scipy.special import erfc
    return 0.5 * x * erfc(-x / np.sqrt(2.0))


def gelu_bins(x):
    return np.select([x >= 0, x >= -1, x >= -2, x >= -4, x >= -6, x >= -8, x >= -10], range(7), 7)


# each generator yields (arguments, judged): arguments for the cell in signature order; judged = [(output index, rows, want, bins)]
def expneg():
    x = np.concatenate([floats(pat(2.0 ** -26), pat(104.0), 5, 1), floats(0, 0x7F800000, 9973, 1)])
    for c in chunks(x, 1 << 20):
        v = c.astype(np.float64)
        yield [None, c, c.size], [(0, np.exp(np.maximum(v, CLAMP)), (c < np.float32(CLAMP)).astype(int))]


def gelu_cell():
    for c in chunks(mixture(11), 1 << 20):
        yield [None, c, c.size], [(0, gelu(c.astype(np.float64)), gelu_bins(c))]


def geglu():
    for c in chunks(mixture(23), 384 * 512):
        a = c.reshape(384, 512)
        b = np.where(rng.random(a.shape) < 0.5, rng.uniform(-128, 128, a.shape), np.exp2(rng.uniform(-20, 7, a.shape))).astype(np.float32)
        b = np.where(np.abs(a) > 1e36, b / 128, b).astype(np.float32)
        yield [(384, 512), np.concatenate([a, b]), 512, 512], [(0, gelu(a.astype(np.float64)) * b.astype(np.float64), gelu_bins(a))]


def softmax():
    for i in range(600):
        M = int(rng.choice([1, 2, 32, 96, 300, 576])) if i % 2 == 0 else int(rng.integers(1, 51))
        s = rng.normal(0, 4, (M, 128)).astype(np.float32)
        if i % 2 == 0:
            s = np.where(rng.random(s.shape) < 0.4, -np.inf, s).astype(np.float32)
            s[rng.integers(0, M, 128), np.arange(128)] = rng.normal(0, 4, 128)
        else:
            kind = np.arange(128) % 6
            spread = np.array([0, 1e-6, 1, 30, 200, 0])[kind]
            s = -(spread * rng.random(s.shape)).astype(np.float32)
            s = np.where(kind == 5, np.float32(-16.5) - 0.3 * rng.random(128), s).astype(np.float32)
            s[rng.integers(0, M, 128), np.arange(128)] = 0
        v = s.astype(np.float64)
        d = v - v.max(0)
        e = np.exp(np.maximum(d, CLAMP))
        yield [s, (128,), M, 128, 128], [(0, e, np.select([d >= -16, d >= CLAMP], [0, 1], 2)), (1, 1 / e.sum(0), np.full(128, 3 + i % 2))]


def ln():
    for i in range(400):
        shaped = i % 2
        x = rng.normal(0.5, 3, (256, 512))
        if shaped:
            t = rng.normal(0, 1, (256, 512))
            kind, k = np.arange(512) % 6, np.arange(256)[:, None]
            t = np.select([kind == 1, kind == 2, kind == 3, kind == 4, kind == 5],
                          [rng.random(t.shape), np.sign(t), np.where(k == rng.integers(0, 256, 512), 1, t * 1e-3), k + t * 0, np.where(k % 2, 1, -1) + t * 1e-2], t)
            t = (t - t.mean(0)) / t.std(0) + np.select([np.arange(512) % 4 == 0, np.arange(512) % 4 == 1], [0, rng.uniform(-2, 2, 512)], rng.uniform(-100, 100, 512))
            x = t * 10.0 ** rng.uniform(-9, 12, 512)
        x = x.astype(np.float32)
        g = (rng.uniform(0.5, 1.5, 256) * rng.choice([-1, 1], 256)).astype(np.float32)
        b = np.clip(rng.normal(0, 1, 256), -1 if shaped else -3, 1 if shaped else 3).astype(np.float32) if i % 4 < 2 else None
        v = x.astype(np.float64)
        m, sd = v.mean(0), v.std(0)
        want = (v - m) / np.sqrt(sd ** 2 + 1e-5) * g.astype(np.float64)[:, None] + (b.astype(np.float64)[:, None] if b is not None else 0)
        bins = np.select([sd < 1e-4, np.abs(m) <= 2 * sd], [7, 3 + (b is not None)], 5 + (b is not None)) if shaped else np.full(512, int(b is not None))
        ok = np.abs(m) <= 100 * sd
        yield [(256, 512), x, g, b, 512, 512], [(0, np.where(ok, want, np.nan), np.broadcast_to(bins, want.shape))]


def rope():
    for i in range(90):
        x = (rng.normal(0, 1, (512, 512)) if i % 3 == 0 else rng.uniform(-8, 8, (512, 512))).astype(np.float32)
        if i % 3 == 0:
            c, s = rng.uniform(-1, 1, (2, 32, 512))
        else:
            t = rng.uniform(0, 2 * np.pi, (32, 512)) if i % 3 == 1 else rng.integers(0, 4, (32, 512)) * np.pi / 2
            c, s = np.cos(t), np.sin(t)
            if i % 3 == 2:
                c, s = np.rint(c), np.rint(s)
        c, s = c.astype(np.float32), s.astype(np.float32)
        v = x.astype(np.float64).reshape(8, 2, 32, 512)
        a, b = v[:, 0], v[:, 1]
        want = np.stack([a * c.astype(np.float64) - b * s.astype(np.float64), b * c.astype(np.float64) + a * s.astype(np.float64)], 1).reshape(512, 512)
        yield [x, c, s, 512, 512], [(0, want, np.full(want.shape, i % 3))]


CELLS = {"expneg": expneg, "gelu": gelu_cell, "softmax": softmax, "ln": ln, "rope": rope, "geglu": geglu}


def call(lib, name, tier, args):
    """The arrays the cell leaves. A shape is an output, an array is copied in, None is a null pointer or (first) an output."""
    arrs, argv = [], []
    for i, a in enumerate(args):
        if isinstance(a, int):
            argv.append(ctypes.c_long(a))
            continue
        if a is None and i:
            arrs.append(None)
            argv.append(ctypes.c_void_p(0))
            continue
        shape = a if isinstance(a, tuple) else args[1].shape if a is None else a.shape
        r = ilk.Arr(shape, np.float32, fill=np.nan)
        if isinstance(a, np.ndarray):
            r.a[...] = a
        arrs.append(r)
        argv.append(r.ptr())
    fn = getattr(lib, f"ilk_{name}__{tier}")
    fn.restype = None
    fn(*argv)
    assert all(r is None or r.guards_ok() for r in arrs), (name, tier)
    return arrs


out = {}
for pkg, cols in PKGS.items():
    prog = ilk.parse(ROOT / "proto" / f"{pkg}.ilk")
    libs = ilk.bench(prog, ilk.effective(prog, ilk.binding(prog, ilk.load_ledger(prog))), [])
    for col in cols:
        if only and col not in only:
            continue
        c = next(c for c in prog.columns if c.name == col)
        tiers = [t for t in ilk.checked_tiers(prog) if c.impl(t) is not None]
        tol = json.loads((prog.path / "laws" / f"{col}_bounded.result.json").read_text())["tolerance"]
        st = {t: [dict(n=0, used=0.0, used_tight=0.0, max_abs=0.0) for _ in tol] for t in tiers}
        for args, judged in CELLS[col]():
            for t in tiers:
                arrs = call(libs.lib(t), col, t, args)
                for k, want, bins in judged:
                    err = np.abs(arrs[k].a.astype(np.float64) - want)
                    good = np.isfinite(want)
                    err = np.where(np.isfinite(err), err, np.where(good, np.inf, 0))
                    for b in np.unique(bins):
                        at = (bins == b) & good
                        e, w, r = err[at], np.abs(want[at]), st[t][b]
                        if e.size == 0:
                            continue
                        r["n"] += int(e.size)
                        r["max_abs"] = max(r["max_abs"], float(e.max()))
                        for key, p in (("used", "tol"), ("used_tight", "tight")):
                            lim = tol[b][p + "_abs"] + tol[b][p + "_rel"] * w
                            r[key] = max(r[key], float(np.where(e > 0, e / np.maximum(lim, 1e-300), 0).max()))
        out[col] = st
        print(f"== {col}: worst error as a share of today's tolerance / of the proposed one")
        for i, b in enumerate(tol):
            print(f"  {b['bin']:38s} " + " · ".join(f"{t} {st[t][i]['used']:.3g} / {st[t][i]['used_tight']:.3g}" for t in tiers if st[t][i]["n"]), flush=True)


def dominated():
    """Outside the bounded domain: one key at 0 and every other at -ln 2^24, whose weight is half an ulp of 1."""
    print("== softmax, one key at 0 and M - 1 at d = -16.63 or -16.64: r's error as a share of today's tolerance")
    prog = ilk.parse(ROOT / "proto" / "common.ilk")
    libs = ilk.bench(prog, ilk.effective(prog, ilk.binding(prog, ilk.load_ledger(prog))), [])
    c = next(c for c in prog.columns if c.name == "softmax")
    for M in (50, 54, 96, 300, 576):
        s = np.full((M, 32), -16.64, np.float32)
        s[:, ::2] = -16.63
        s[0] = 0
        want = 1 / np.exp(s.astype(np.float64)).sum(0)
        print(f"  M = {M:3d}  " + " · ".join(
            f"{t} {float((np.abs(call(libs.lib(t), 'softmax', t, [s, (32,), M, 32, 32])[1].a - want) / (1e-7 + 3e-6 * want)).max()):.3g}"
            for t in ilk.checked_tiers(prog) if c.impl(t) is not None))


if not only or "softmax" in only:
    dominated()
f = HERE / f"slack-{ilk.os_arch()}.json"
old = json.loads(f.read_text()) if f.exists() else {}
f.write_text(json.dumps(old | out, indent=1) + "\n")
