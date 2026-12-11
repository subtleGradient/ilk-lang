"""speed: one column's CPU cells against each other, from the library the last `ilk check` built (the same flags, the same
unity build). `build` prefers the specialized tier, so a listing cell must not be slower than C99. Run on cake.

    ilk-python ilk/bounded/speed.py PKG COL "R=1024 n=64 ldx=512 ldy=64; R=1024 n=1 ldx=512 ldy=32" [--record]

--record writes the verdict into each specialized cell's ledger record: `slower` when its lowest time is over 1.05 times
c99's (the noise of a busy host) at any shape given, else `not slower`. A `slower` cell is held out of builds (ilk.py,
"Held cells"), so give the shapes the drivers really use.

Shapes are `;`-separated; i32 arrays get random values in [0, HI), HI = the shape's hi=, or 1. Per shape it interleaves
the tiers, 400 rounds each of enough calls to fill about 0.2 ms, and prints each tier's lowest and median ns per call and
the ratio to c99 (above 1: slower)."""
import ctypes
import statistics
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import ilk  # noqa: E402

prog = ilk.parse(sys.argv[1])
c = next(c for c in prog.columns if c.name == sys.argv[2])
lib = ctypes.CDLL(str(ilk.scratch(prog) / f"lib{prog.name}{ilk.SO}"))
tiers = [t for t in ["c99", *ilk.cpu_chain(prog)] if c.impl(t) is not None]
tiers = list(dict.fromkeys(tiers))
rng = np.random.default_rng(1)
worst = {}
for shape in sys.argv[3].split(";"):
    v = {k: int(x) for k, x in (kv.split("=") for kv in shape.split())}
    args, keep = [], []
    for p in c.sig:
        if p.kind == "int":
            args.append(ctypes.c_long(v[p.name]))
            continue
        dims = tuple(int(eval(d, {}, v)) for d in p.dims)
        a = (rng.integers(0, v.get("hi", 1), dims).astype(np.int32) if p.dtype == "i32" else rng.normal(size=dims).astype(np.float32))
        keep.append(a)
        args.append(a.ctypes.data_as(ctypes.c_void_p))
    fns = {t: getattr(lib, f"ilk_{c.name}__{t}") for t in tiers}

    def once(fn, k):
        t0 = time.perf_counter_ns()
        for _ in range(k):
            fn(*args)
        return (time.perf_counter_ns() - t0) / k
    for fn in fns.values():
        fn.restype = None
    k = max(1, int(2e5 / min(once(fns["c99"], 3) for _ in range(20))))
    got = {t: [] for t in tiers}
    for _ in range(400):
        for t in tiers:
            got[t].append(once(fns[t], k))
    base = min(got["c99"]), statistics.median(got["c99"])
    print(shape.strip() + ": " + " · ".join(f"{t} min {min(g):.0f} ns ({min(g) / base[0]:.2f}x), median {statistics.median(g):.0f} ns "
                                           f"({statistics.median(g) / base[1]:.2f}x)" for t, g in got.items()))
    for t, g in got.items():
        worst[t] = max(worst.get(t, (0, "")), (min(g) / base[0], shape.strip()))
if "--record" in sys.argv:
    led = ilk.load_ledger(prog)
    for t in tiers:
        if t != "c99" and ilk.passed(prog, led, c, t):
            v = {"words": ilk.cell_words(c.impl(t)), "verdict": "slower" if worst[t][0] > 1.05 else "not slower",
                 "worst": round(worst[t][0], 2), "at": worst[t][1], "checked": time.strftime("%Y-%m-%d %H:%M")}
            led["cells"][ilk.lkey(c, t)]["speed"] = v
            print(f"recorded {ilk.lkey(c, t)}: {v['verdict']} than c99 ({v['worst']}x at {v['at']})"
                  + ("; builds bind the next tier" if ilk.held(prog, led, c, t) else ""))
    ilk.save_ledger(prog, led)
