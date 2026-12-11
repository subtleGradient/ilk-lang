#!/usr/bin/env python3
"""Does torch.compile fuse M3e's point formulas (ve.local_rate, ve.stress), and what does it buy? Eager against compiled on one device, same inputs.
    fuse_m3e.py [N]"""
import sys, time
from pathlib import Path
import torch
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "elastic")]
import ve  # noqa: E402
import solver as S  # noqa: E402

N = int(sys.argv[1]) if len(sys.argv) > 1 else 64
dev = S.pick_device()
sync = torch.cuda.synchronize if dev.type == "cuda" else torch.mps.synchronize
MU, TR = 0.0073, 2.818


class Pts:
    d = 3
    sy = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]
    ix = {(i, j): n for n, (i, j) in enumerate(sy)} | {(j, i): n for n, (i, j) in enumerate(sy)}


law = ve.Law("alm", MU, TR, "sqrt")
torch.manual_seed(0)
one = torch.tensor([1.0, 0, 0, 1, 0, 1], device=dev).reshape(6, 1, 1, 1)
B = one + 0.05 * torch.randn(6, N, N, N, device=dev)
G = [[0.3 * torch.randn(N, N, N, device=dev) for _ in range(3)] for _ in range(3)]


def point(B, G):
    R = ve.local_rate(law, Pts, B, G)
    s = ve.stress(law, Pts, B)
    return R, s


def clock(f, n=10):
    for _ in range(3):
        f(B, G)
    sync(); t0 = time.perf_counter()
    for _ in range(n):
        f(B, G)
    sync()
    return (time.perf_counter() - t0) / n * 1e3


te = clock(point)
R0, s0 = point(B, G)
try:
    cp = torch.compile(point, dynamic=False)
    tc = clock(cp)
    R1, s1 = cp(B, G)
    err = max(float((R0 - R1).abs().max() / R0.abs().max()), float((s0 - s1).abs().max() / s0.abs().max()))
    print(f"{dev} N={N}: eager {te:.2f} ms, compiled {tc:.2f} ms, x{te / tc:.1f}; max relative difference {err:.1e}")
except Exception as e:  # noqa: BLE001
    print(f"{dev} N={N}: eager {te:.2f} ms; compile failed: {repr(e)[:400]}")
