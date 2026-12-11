"""witness: for the three blind mutants that pass the bounded run, look for an input inside the contract where the mutant is
outside today's tolerance and the real cell is inside it. Such an input is one the domain missed.

    tools/ilk-remote cake -- ilk-python proto/notes/blind-six/witness.py        (aarch64, never gold)

softmax: the mutants make exp too small by about 2e-6 (quartic digits) or 9e-7 (truncation) where the reduced argument is
  largest. Alone that stays inside rel 3e-6. So add the rounding of the sum, which also errs one way: keys at the mutant's
  worst d first, one that brings the sum just past a power of two, then keys whose weight is just under half an ulp of that
  sum, so every one is dropped. M stays at 50 or less, where the real cell was shown to hold.
geglu: err / tolerance grows with |b| at every a, so b = 128 settles the whole domain |b| <= 128: sweep every a there. Then
  larger b, which \\cap allows: the tolerance is then purely relative."""
import ctypes
import json
import sys
import tempfile
from pathlib import Path

import numpy as np
from scipy.special import erfc

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ilk" / "bounded"))
import bounded  # noqa: E402

ilk = bounded.ilk
rng = np.random.default_rng(3)
CLAMP = -87.33654


def libs(pkg, col, names, tmp):
    p = ROOT / "proto" / f"{pkg}.ilk"
    prog, listing = ilk.parse(p), p / "impl" / "aarch64" / f"{col}.ilk.a64.htm"
    blind = json.loads((p / "laws" / f"{col}_blind.json").read_text(encoding="utf-8"))
    out = {}
    for n in ("real", *names):
        text = bounded.mutate(listing, blind[n]["edits"] if n != "real" else [])
        out[n] = ctypes.CDLL(str(bounded.build(prog, col, text, listing, tmp / f"{col}-{n}")[1]))
    return out


def run_softmax(lib, s):
    M, L = s.shape
    a, r = ilk.Arr(s.shape, np.float32), ilk.Arr((L,), np.float32)
    a.a[...] = s
    lib.ilk_softmax__aarch64(a.ptr(), r.ptr(), *(ctypes.c_long(v) for v in (M, L, L)))
    return a.a.astype(np.float64), r.a.astype(np.float64)


def softmax(L):
    worst_d = {"quartic-digits-swapped": -0.3460, "truncate-not-nearest": -0.6925}
    for name, d0 in worst_d.items():
        best = None
        for _ in range(3000):
            M = int(rng.integers(20, 51))
            s = np.full((M, 1024), 0, np.float32)
            for c in range(1024):
                top = 2.0 ** int(rng.integers(1, 4))                   # bring the sum just past 2, 4 or 8
                d = d0 + float(rng.uniform(-0.004, 0.004))
                k = max(0, int((top - 1) / np.exp(d)))
                rest = top - 1 - k * np.exp(d) + float(rng.uniform(0, 3e-5))
                if k + 2 >= M or rest <= 0:
                    continue
                s[1:k + 1, c] = d
                s[k + 1, c] = np.log(rest)
                s[k + 2:, c] = np.log(top * 2.0 ** -24) - float(rng.uniform(1e-5, 2e-3))
            v = s.astype(np.float64)
            want = 1 / np.exp(np.maximum(v - v.max(0), CLAMP)).sum(0)
            tol = 1e-7 + 3e-6 * want
            real, mut = (np.abs(run_softmax(L[n], s)[1] - want) / tol for n in ("real", name))
            mut = np.where(real <= 1, mut, 0)
            c = int(mut.argmax())
            if best is None or mut[c] > best[0]:
                best = (float(mut[c]), float(real[c]), M, s[:, c].copy(), float(want[c]), float(run_softmax(L[name], s)[1][c]))
        m, r, M, col, want, got = best
        vals, n = np.unique(col, return_counts=True)
        print(f"softmax {name}: mutant {m:.3f} of today's tolerance, real cell {r:.3f}. M = {M}, r: want {want!r}, got {got!r}\n"
              f"    keys in order: 0, then " + ", ".join(f"{int(k)} x {float(x)!r}" for x, k in sorted(zip(vals, n), key=lambda t: -t[0]) if x != 0))


def gelu(x):
    return 0.5 * x * erfc(-x / np.sqrt(2.0))


def run_geglu(lib, a, b):
    gu, g = ilk.Arr((768, 512), np.float32), ilk.Arr((384, 512), np.float32)
    gu.a[:384], gu.a[384:] = a, b
    lib.ilk_geglu__aarch64(g.ptr(), gu.ptr(), ctypes.c_long(512), ctypes.c_long(512))
    return g.a.astype(np.float64)


def geglu(L):
    name = "round-toward-zero"
    n = 384 * 512
    lo, hi = (int(np.float32(v).view(np.uint32)) for v in (2.0 ** -8, 16.0))
    for b in (128.0, 1e4, 1e6, 1e7, 1e8, 1e9, 1e10, 1e12, 1e30):
        best = {k: (0.0, 0.0) for k in ("real", name)}
        split = (0.0, 0.0, 0.0)                                          # the mutant's worst where the real cell is inside
        fails = 0
        step = 1 if b == 128 else 13
        for sign in (0, 1):
            for w in range(lo, hi, n * step):
                x = (np.arange(w, w + n * step, step, dtype=np.uint64).astype(np.uint32) | np.uint32(sign << 31)).view(np.float32).reshape(384, 512)
                v = x.astype(np.float64)
                want = gelu(v) * float(np.float32(b))
                tol = 3e-6 + 3e-6 * np.abs(want)
                u = {k: np.abs(run_geglu(L[k], x, np.float32(b)) - want) / tol for k in best}
                for k in best:
                    i = np.unravel_index(u[k].argmax(), u[k].shape)
                    best[k] = max(best[k], (float(u[k][i]), float(x[i])))
                fails += int((u["real"] > 1).sum())
                m = np.where(u["real"] <= 1, u[name], 0)
                i = np.unravel_index(m.argmax(), m.shape)
                split = max(split, (float(m[i]), float(x[i]), float(u["real"][i])))
        print(f"geglu b = {b:g}{'' if step == 1 else f', every {step}th a'}: real worst {best['real'][0]:.3f} at a = {best['real'][1]!r} ({fails} values outside); "
              f"mutant worst {best[name][0]:.3f} at a = {best[name][1]!r}; mutant where the real cell holds: {split[0]:.3f} at a = {split[1]!r} (real {split[2]:.3f})", flush=True)


with tempfile.TemporaryDirectory() as d:
    d = Path(d)
    softmax(libs("common", "softmax", ["quartic-digits-swapped", "truncate-not-nearest"], d))
    geglu(libs("mayaz", "geglu", ["round-toward-zero"], d))
