"""GPU reverse-mode gradient against the CPU adjoint (double), central differences, and the GPU differences.

  <py> fastsearch_gpu_check.py cuda|metal OUT.json [--double]

Also checks the batched records against upstream prep_su4_cfg + gpu_proj_energy.record. Label-free: v2 seed starts
and v2 best shapes of exposed counts.
"""
import json
import os
import socket
import sys
from pathlib import Path
from time import perf_counter

import numpy as np

import fastsearch as fs
import fastsearch_gpu as fg
import fastsearch_gpu_adj as fga
from alpha_shape_gen_v2 import start_points
from fastsearch_records import records

RESULTS = fs.ROOT / "nuclear/theory/results"
CORE = {4: "oxygen", 5: "neon", 6: "magnesium", 8: "sulfur"}


def shapes():
    for count, seed in [(4, 1), (5, 2), (6, 1), (6, 3), (7, 1), (8, 1), (8, 5)]:
        yield f"start {count}/{seed}", start_points(count, seed)
    for count, name in CORE.items():
        best = json.loads((RESULTS / f"alpha-shape-gen-v2-{name}/checkpoint-08.json").read_text())["cores"][0]["best"]
        yield f"v2 best {count}", np.array(best["points"])


def main():
    backend, out = sys.argv[1], Path(sys.argv[2])
    gpu = fga.GpuAdjoint(backend)
    differences = fg.Gpu(backend)
    fs.setup()
    real = "double" if "--double" in sys.argv else "float"
    result = dict(host=socket.gethostname(), backend=backend, real=real, cpu_threads=os.getenv("M05CORE_THREADS"),
                  records=[], rows=[])
    for count in (4, 6, 8, 10, 14):
        points = [start_points(count, s) for s in (0, 1)]
        got, logdet = records(gpu.m05, gpu.eng, np.array(points))
        worst = worst_det = 0.0
        for p, r, ld in zip(points, got, logdet):
            p = p - p.mean(0)
            cfg = gpu.m05.prep_su4_cfg(gpu.eng, p)
            want = fg.gpe.record(gpu.m05, count, cfg)
            worst = max(worst, float(abs(r - want).max() / abs(want).max()))
            worst_det = max(worst_det, float(abs(ld + 2 * np.linalg.slogdet(cfg[2])[1])))
        result["records"].append(dict(na=count, max_rel_error=worst, max_logdet_error=worst_det))
        print(result["records"][-1], flush=True)
    for name, p in shapes():
        p = p - p.mean(axis=0)
        na = len(p)
        for orders in [(10, 10, 10), (14, 14, 14)] + ([(20, 20, 20)] if name.startswith("v2") else []):
            e_cpu, g_cpu, _ = fs.value_and_gradient(p, orders)
            t = perf_counter()
            e_cpu, g_cpu, _ = fs.value_and_gradient(p, orders)
            t_cpu = perf_counter() - t
            g_cpu = g_cpu - g_cpu.mean(axis=0)
            gpu.value_and_gradient(p, orders, real)
            t = perf_counter()
            e, g = gpu.value_and_gradient(p, orders, real)
            t_gpu = perf_counter() - t
            row = dict(shape=name, na=na, orders=orders, E_error_MeV=e - e_cpu,
                       max_error_vs_cpu_adjoint=float(abs(g - g_cpu).max()),
                       max_gradient=float(abs(g_cpu).max()), gpu_adjoint_s=t_gpu, cpu_adjoint_s=t_cpu)
            if orders[0] == 10:
                # central differences of the unmodified m05core energy along one random internal direction
                move = np.random.default_rng(na).normal(size=p.shape)
                move -= move.mean(axis=0)
                move /= np.linalg.norm(move)
                h = 1e-5
                numeric = (fs.energy(p + h * move, orders) - fs.energy(p - h * move, orders)) / (2 * h)
                row.update(directional_central_difference=numeric,
                           directional_error=float((g * move).sum() - numeric))
                if name.startswith("start"):
                    t = perf_counter()
                    differences.energies([p], orders)
                    t = perf_counter()
                    _, g_fd = differences.value_and_gradient(p, orders)
                    row.update(gpu_fd_s=perf_counter() - t, gpu_fd_error_vs_cpu=float(abs(g_fd - g_cpu).max()))
            row["load"] = os.getloadavg()[0]
            result["rows"].append(row)
            print(json.dumps(row), flush=True)
            out.write_text(json.dumps(result, indent=1) + "\n")


if __name__ == "__main__":
    main()
