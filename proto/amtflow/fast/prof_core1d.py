#!/usr/bin/env python3
"""Where a compressible 1D run (shatter/core1d.py, numba kernels + numpy glue) spends its time: us/step, cProfile split between the jitted kernels and everything else.
    python fast/prof_core1d.py [steps]

Timing only, on the regularized path (strict=False), and it scores nothing: proto/amtflow/STRICT-GATES.md."""
import cProfile, pstats, sys, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "shatter")]
from core1d import Law, Run  # noqa: E402
steps = int(sys.argv[1]) if len(sys.argv) > 1 else 400
def one(broken, a0):
    if True:
        r = Run(Law(broken=broken), a0, N=600, n0=40, strict=False)   # timing only: the historical regularized path (proto/amtflow/STRICT-GATES.md)
        for _ in range(30):
            r.step()
        t0 = time.perf_counter()
        for _ in range(steps):
            r.step()
        us = (time.perf_counter() - t0) / steps * 1e6
        r = Run(Law(broken=broken), a0, N=600, n0=40, strict=False)   # timing only: the historical regularized path (proto/amtflow/STRICT-GATES.md)
        for _ in range(30):
            r.step()
        pr = cProfile.Profile(); pr.enable()
        for _ in range(steps):
            r.step()
        pr.disable()
        st = pstats.Stats(pr)
        tot = sum(v[2] for v in st.stats.values())
        jit = sum(v[2] for k, v in st.stats.items() if k[0].endswith("core1d.py") and k[2] in ("rhs", "faces_state", "geometry"))
        calls = sum(v[1] for v in st.stats.values())
        top = sorted(((v[2], k) for k, v in st.stats.items()), reverse=True)[:5]
        print(f"broken={broken} a0={a0}: {us:.0f} us/step; profile: jitted kernels {100 * jit / tot:.0f} %, the rest (numpy, Python) {100 * (tot - jit) / tot:.0f} %; {calls / steps:.0f} calls per step; top: " + "; ".join(f"{k[2]} {t / steps * 1e6:.0f}us" for t, k in top))


for broken in ("T", "Y"):
    for a0 in (0.3, 10.0):
        try:
            one(broken, a0)
        except Exception as e:  # noqa: BLE001
            print(f"broken={broken} a0={a0}: {repr(e)[:80]}")
