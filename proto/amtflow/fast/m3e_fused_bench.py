#!/usr/bin/env python3
"""M3e step time, eager and with fused point formulas, and how far the states drift apart over a few steps.
    m3e_fused_bench.py [N] [steps]"""
import sys, time
from pathlib import Path
import torch
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent / "elastic")]
import solver as S, m3e as M, fused  # noqa: E402
M.patch()
N = int(sys.argv[1]) if len(sys.argv) > 1 else 64
steps = int(sys.argv[2]) if len(sys.argv) > 2 else 6
dev = S.pick_device()
sync = torch.cuda.synchronize if dev.type == "cuda" else torch.mps.synchronize


def make():
    g = S.Grid(N, device=dev)
    return M.Elastic(g, S.taylor_green(g, 1))


def clock(f, n):
    for _ in range(2):
        f.step(cfl=0.4, dt_max=0.01)
    sync(); t0 = time.perf_counter()
    for _ in range(n):
        f.step(cfl=0.4, dt_max=0.01)
    sync()
    return (time.perf_counter() - t0) / n * 1e3, f


te, fe = clock(make(), steps)
print("install:", fused.install(), flush=True)
t0 = time.perf_counter(); f = make(); f.step(cfl=0.4, dt_max=0.01); sync(); warm = time.perf_counter() - t0
tc, fc = clock(make(), steps)
err = float((fe.uh - fc.uh).abs().max() / fe.uh.abs().max())
print(f"{dev} N={N}: eager {te:.1f} ms/step, fused {tc:.1f} ms/step, x{te / tc:.2f} (first step with compilation {warm:.1f} s); state difference after {steps + 2} steps {err:.1e}")
