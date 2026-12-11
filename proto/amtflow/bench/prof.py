#!/usr/bin/env python3
"""Where the wall time goes, per workload and host (task: make the simulations fast). Read-only on the solvers.

    prof.py solver  [N B]      3D spectral Flow.step: kernel breakdown (CUDA: torch.profiler; MPS: component timing)
    prof.py m3e     [N]        the elastic medium's step, same
    prof.py radial  [N LAW]    1D Line: us/step, cProfile split, numpy calls per step, scaling over processes
    prof.py all                everything, as JSON on stdout

Gap = wall time with the GPU idle between kernels (launch and Python overhead). On a host whose GPU a campaign is using,
wall numbers are contended; the kernel shares are not."""
import cProfile
import json
import math
import multiprocessing as mp
import os
import pstats
import re
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "elastic"), str(HERE.parent / "cavity")]

CATS = [("fft", r"fft|cufft|spRadix|regular_fft|vector_fft"), ("cat/slice/copy", r"CatArray|copy|Memcpy|Memset|slice|index_put|fill|zero"),
        ("gather", r"gather|index"), ("reduce", r"reduce|sum|amax|max"), ("elementwise", r"elementwise|vectorized|mul|add|sub|exp|where|neg|conj|real|imag|view_as|complex")]


def cat(name):
    for c, rx in CATS:
        if re.search(rx, name, re.I):
            return c
    return "other"


def gpu_sync(torch, dev):
    (torch.cuda.synchronize if dev.type == "cuda" else torch.mps.synchronize)()


def torch_breakdown(make_step, label):
    import torch
    import solver as S
    dev = S.pick_device()
    step = make_step(dev)
    for _ in range(3):
        step()
    gpu_sync(torch, dev)
    n = 5
    t0 = time.perf_counter()
    for _ in range(n):
        step()
    gpu_sync(torch, dev)
    wall = (time.perf_counter() - t0) / n
    out = dict(label=label, device=str(dev), wall_ms_per_step=wall * 1e3)
    if dev.type == "cuda":
        from torch.profiler import ProfilerActivity, profile
        with profile(activities=[ProfilerActivity.CPU, ProfilerActivity.CUDA]) as p:
            for _ in range(n):
                step()
            gpu_sync(torch, dev)
        ev = [e for e in p.key_averages() if getattr(e, "device_type", None) is not None and "CUDA" in str(e.device_type)]
        tot = sum(e.self_device_time_total for e in ev) / n / 1e3
        by = {}
        for e in ev:
            by[cat(e.key)] = by.get(cat(e.key), 0) + e.self_device_time_total / n / 1e3
        top = sorted(ev, key=lambda e: -e.self_device_time_total)[:8]
        out.update(gpu_busy_ms=tot, gpu_idle_frac=max(0.0, 1 - tot / (wall * 1e3)), by_category_ms={k: round(v, 3) for k, v in sorted(by.items(), key=lambda kv: -kv[1])},
                   top=[(e.key[:70], round(e.self_device_time_total / n / 1e3, 3), e.count // n) for e in top])
    return out


def fft_floor(N, B, reps=10):
    """time of one step's FFT work done alone: 36 scalar 3D transforms of the padded grid (12 batches of 3 components)"""
    import torch
    import solver as S
    dev = S.pick_device()
    x = torch.randn(B, 3, N, N, N, device=dev)
    X = torch.fft.rfftn(x, dim=(-3, -2, -1))
    for _ in range(2):
        torch.fft.irfftn(torch.fft.rfftn(x, dim=(-3, -2, -1)), s=(N, N, N), dim=(-3, -2, -1))
    gpu_sync(torch, dev)
    t0 = time.perf_counter()
    for _ in range(reps):
        for _ in range(9):                                      # 36 scalar transforms = 9 x (3 forward + ... counted as 18 inverse + 9 forward halves)
            y = torch.fft.irfftn(X, s=(N, N, N), dim=(-3, -2, -1))
        for _ in range(3):
            X2 = torch.fft.rfftn(y, dim=(-3, -2, -1))
    gpu_sync(torch, dev)
    return (time.perf_counter() - t0) / reps * 1e3


def solver(N=128, B=1):
    import solver as S

    def make(dev):
        g = S.Grid(N, device=dev)
        f = S.Flow(g, S.taylor_green(g, B), 1 / 1600)
        return f.step
    r = torch_breakdown(make, f"3D spectral step N={N} B={B}")
    r["fft_only_ms_per_step"] = fft_floor(N, B)
    r["fft_share_wall"] = r["fft_only_ms_per_step"] / r["wall_ms_per_step"]
    return r


def m3e(N=64):
    import torch
    import solver as S
    import m3e as M
    M.patch()

    def make(dev):
        g = S.Grid(N, device=dev)
        uh = S.taylor_green(g, 1)
        f = M.Elastic(g, uh)
        return lambda: f.step(cfl=0.4, dt_max=0.01)
    return torch_breakdown(make, f"M3e step N={N}")


def line(N=800, law="K", a=None):
    import radial as R
    a = a or R.RC
    return R.Line(a, lambda r: a * R.VS * np.ones_like(r), law=law, hold="spin", N=N, n0=N // 4)


def radial(N=800, law="K", steps=300):
    s = line(N, law)
    for _ in range(20):
        s.step(s.dt(0.4))
    t0 = time.perf_counter()
    for _ in range(steps):
        s.step(s.dt(0.4))
    us = (time.perf_counter() - t0) / steps * 1e6
    s = line(N, law)
    pr = cProfile.Profile()
    pr.enable()
    for _ in range(steps):
        s.step(s.dt(0.4))
    pr.disable()
    st = pstats.Stats(pr)
    calls = sum(v[1] for v in st.stats.values())
    top = sorted(((v[2], k) for k, v in st.stats.items()), reverse=True)[:6]
    # floor: the bytes one RHS touches (about 40 arrays of N doubles) at memory speed, and ~120 flops per cell at 4 Gflop/s
    flops = 4 * 120 * N
    return dict(label=f"radial Line N={N} law={law}", us_per_step=us, python_calls_per_step=calls / steps, flops_per_step_est=flops,
                gflops_achieved=flops / us / 1e3, scalar_c_floor_us=flops / 4e3, top_self=[(f"{k[2]}:{k[1]}", round(t / steps * 1e6, 1)) for t, k in top])


def _burn(a):
    N, law, steps = a
    s = line(N, law)
    t0 = time.perf_counter()
    for _ in range(steps):
        s.step(s.dt(0.4))
    return steps / (time.perf_counter() - t0)


def scale(N=800, law="K", procs=(1, 2, 4, 8), steps=400):
    out = {}
    for p in procs:
        os.environ["OMP_NUM_THREADS"] = "1"
        with mp.get_context("spawn").Pool(p) as pool:
            r = pool.map(_burn, [(N, law, steps)] * p)
        out[p] = round(sum(r))
    return dict(label=f"radial steps/s summed over processes N={N}", steps_per_s=out)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    a = [int(x) if x.lstrip("-").isdigit() else x for x in sys.argv[2:]]
    if cmd == "solver":
        print(json.dumps(solver(*a), indent=1))
    elif cmd == "m3e":
        print(json.dumps(m3e(*a), indent=1))
    elif cmd == "radial":
        print(json.dumps([radial(*a), scale(*a[:2])], indent=1))
    else:
        import platform
        res = dict(host=platform.node().split(".")[0])
        for name, f, args in (("radial", radial, ()), ("scale", scale, ()), ("solver64", solver, (64, 1)), ("solver128", solver, (128, 1)), ("solver192", solver, (192, 1)), ("m3e64", m3e, (64,))):
            try:
                res[name] = f(*args)
            except Exception as e:  # noqa: BLE001
                res[name] = dict(error=repr(e)[:300])
        print(json.dumps(res, indent=1, default=float))
