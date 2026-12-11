"""bench: the two ways considered to fix softmax's sum, against the old cell: accuracy and speed, on one host.

    tools/ilk-remote --no-merge cake -- ilk-python proto/notes/softmax-sum/bench.py      (aarch64; tosh: x86_64_v3. Never gold)

old: the float32 sum (candidates/old.*). double: the cell in the package. kahan: candidates/kahan.*, compensated float32.
Accuracy: the worst relative error of r against the law, as multiples of 1e-7. Speed: lowest and median of interleaved calls, each on a
fresh copy of the same input, in microseconds and as a ratio to `old`, at the \\bud shapes and dllm's longest row."""
import ctypes
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
COMMON = HERE.parents[1] / "common.ilk"
sys.path.insert(0, str(HERE.parents[2] / "ilk"))
import ilk  # noqa: E402

tier = "aarch64" if ilk.DARWIN else "x86_64_v3"
impl = COMMON / "impl"
CELLS = {"old": (tier, HERE / f"candidates/old.{tier}.s"), "double": (tier, impl / tier / "softmax.s"),
         "kahan": (tier, HERE / f"candidates/kahan.{tier}.s"), "c99 old": ("c99", HERE / "candidates/old.c99.c"), "c99 double": ("c99", impl / "c99/softmax.c")}
tmp = Path(tempfile.mkdtemp())
(tmp / "ilk.h").write_text("/* not needed */\n")
fns = {}
for name, (t, src) in CELLS.items():
    so, inc = tmp / (name.replace(" ", "-") + ilk.SO), impl / t
    wrap = tmp / (so.stem + src.suffix)
    wrap.write_text(f'#include "{src}"\n' if src.suffix == ".c" else (".set ILK_MACHO, 1\n" if ilk.DARWIN else "") + f'.include "{src}"\n')
    subprocess.run(["gcc", *ilk.cflags(), f"-I{inc}", f"-I{tmp}", *([] if ilk.DARWIN else [f"-Wa,-I{inc}"]), "-o", so, wrap, "-lm"], check=True)
    fns[name] = getattr(ctypes.CDLL(str(so)), f"ilk_softmax__{t}")
    fns[name].restype = None
rng = np.random.default_rng(1)


def call(fn, s):
    a, r = ilk.Arr(s.shape, np.float32), ilk.Arr((s.shape[1],), np.float32)
    a.a[...] = s
    t0 = time.perf_counter_ns()
    fn(a.ptr(), r.ptr(), *(ctypes.c_long(v) for v in (*s.shape, s.shape[1])))
    return time.perf_counter_ns() - t0, r.a.astype(np.float64)


def drawn(M):
    s = np.where(rng.random((M, 512)) < 0.4, -np.inf, rng.normal(0, 4, (M, 512))).astype(np.float32)
    s[0] = rng.normal(0, 4, 512)
    return s


def dominated(M):
    s = rng.uniform(-16.7, -16.6, (M, 512)).astype(np.float32)
    s[0] = 0
    return s


def close(M):
    return rng.uniform(-1e-5, 0, (M, 512)).astype(np.float32)


print(f"{ilk.os_arch()}: r's worst relative error / 1e-7")
for draw in (drawn, dominated, close):
    for M in (96, 576, 4096):
        s = draw(M)
        v = s.astype(np.float64)
        want = 1 / np.exp(np.maximum(v - v.max(0), -87.33654)).sum(0)
        print(f"  {draw.__name__:9s} M={M:4d}  " + " · ".join(f"{n} {float((np.abs(call(f, s)[1] - want) / want).max()) / 1e-7:.2f}" for n, f in fns.items()))
print("speed: lowest / median us (ratio of the lowest to old)")
for M, L, rounds in ((96, 96, 4000), (576, 576, 400), (1024, 1024, 120)):
    s = drawn(M)
    s = np.concatenate([s, s], 1)[:, :L]
    got = {n: [] for n in fns}
    for _ in range(rounds):
        for n, f in fns.items():
            got[n].append(call(f, s)[0] / 1e3)
    base = {n: min(got["c99 old" if n.startswith("c99") else "old"]) for n in fns}
    print(f"  M={M} L={L}  " + " · ".join(f"{n} {min(g):.2f} / {statistics.median(g):.2f} ({min(g) / base[n]:.3f}x)" for n, g in got.items()))
