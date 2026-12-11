#!/usr/bin/env python3
"""Steps per second and memory per host, over grid and batch size. One step = RK4 = 36 scalar 3D FFTs."""
import argparse, platform, sys, time
from pathlib import Path

import torch

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import solver as S, prov  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--budget", type=float, default=6.0, help="seconds per case")
ap.add_argument("--max-gb", type=float, default=7.2)
a = ap.parse_args()
dev = S.pick_device()
sync = torch.cuda.synchronize if dev.type == "cuda" else torch.mps.synchronize
rows = []
for N, Bs in [(64, (1, 8, 32, 64)), (96, (1, 8, 16)), (128, (1, 4, 8)), (160, (1, 4)), (192, (1, 2)), (256, (1,)), (320, (1,)), (384, (1,))]:
    for B in Bs:
        try:
            if dev.type == "cuda":
                torch.cuda.empty_cache(); torch.cuda.reset_peak_memory_stats()
            else:
                torch.mps.empty_cache()
            g = S.Grid(N, device=dev)
            f = S.Flow(g, S.taylor_green(g, B), 1 / 1600)
            for _ in range(2):
                f.step()
            sync(); t0 = time.time(); n = 0
            while time.time() - t0 < a.budget:
                f.step(); sync(); n += 1
            dt = (time.time() - t0) / n
            t0 = time.time(); [f.diag() for _ in range(3)]; sync()
            mem = torch.cuda.max_memory_allocated() if dev.type == "cuda" else torch.mps.driver_allocated_memory()
            r = dict(N=N, B=B, ms_per_step=1e3 * dt, run_steps_per_s=B / dt, Mpoint_steps_per_s=B * N ** 3 / dt / 1e6,
                     diag_ms=1e3 * (time.time() - t0) / 3, mem_GB=mem / 1e9)
            rows.append(r)
            print(f"N {N:3d}  B {B:2d}  {r['ms_per_step']:8.1f} ms/step  {r['run_steps_per_s']:7.1f} run-steps/s  "
                  f"{r['Mpoint_steps_per_s']:6.1f} Mpt-steps/s  diag {r['diag_ms']:6.1f} ms  {r['mem_GB']:.2f} GB", flush=True)
            del f, g
        except (torch.OutOfMemoryError, RuntimeError) as e:
            rows.append(dict(N=N, B=B, error=str(e)[:160]))
            print(f"N {N} B {B}: {str(e)[:120]}", flush=True)
            f = g = None
prov.write(HERE / "receipts" / f"throughput-{platform.node().split('.')[0]}.json", dict(rows=rows), dev)
