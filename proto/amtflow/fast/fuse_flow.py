#!/usr/bin/env python3
"""The plain 3D solver's step, eager against torch.compile on its non-FFT parts, per device. fuse_flow.py [N] [B]
Compiles Flow.nonlin's elementwise pieces by compiling the methods that hold them (project, curl, cross, the RK combinations are inline in step)."""
import sys, time
from pathlib import Path
import torch
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent)]
import solver as S  # noqa: E402
N = int(sys.argv[1]) if len(sys.argv) > 1 else 64
B = int(sys.argv[2]) if len(sys.argv) > 2 else 1
dev = S.pick_device()
sync = torch.cuda.synchronize if dev.type == "cuda" else torch.mps.synchronize


def make():
    g = S.Grid(N, device=dev)
    return S.Flow(g, S.taylor_green(g, B), 1 / 1600)


def clock(f, n=8):
    for _ in range(2):
        f.step()
    sync(); t0 = time.perf_counter()
    for _ in range(n):
        f.step()
    sync()
    return (time.perf_counter() - t0) / n * 1e3


fe = make(); te = clock(fe)
try:
    f = make()
    f.g.project = torch.compile(f.g.project, dynamic=False)
    f.g.curl = torch.compile(f.g.curl, dynamic=False)
    S_cross = torch.compile(S.cross, dynamic=False)
    S.cross = S_cross
    tc = clock(f)
    err = float((fe.uh - f.uh).abs().max() / fe.uh.abs().max())
    print(f"{dev} N={N} B={B}: eager {te:.1f} ms, project/curl/cross compiled {tc:.1f} ms, x{te / tc:.2f}; state difference {err:.1e}")
except Exception as e:  # noqa: BLE001
    print(f"{dev} N={N} B={B}: eager {te:.1f} ms; compile failed: {repr(e)[:300]}")
