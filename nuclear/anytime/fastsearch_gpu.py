"""E_LOCV4 and its central-difference gradient on a GPU, through the batched kernels of gpu_proj (OURS-numerics).

  <py> fastsearch_gpu.py compare cuda|metal [OUT.json]   GPU gradient against the CPU adjoint, same shapes and grids

FP32 on the device, double accumulation on the host. A diagonal state's rotations R and R^T contribute equally
(bra/ket exchange), so on grids that hold both we evaluate one with the summed weight: half the work, same sum.
"""
import json
import os
import socket
import sys
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy.linalg import helmert

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[0] / "theory/machines"))
import gpu_proj_energy as gpe  # noqa: E402

STEP = 0.02                                       # fm; FP32 rounding dominates below 0.01 (gpu_proj.md)


def merge_transposes(rm, w0):
    """One representative per {R, R^T} pair present in the grid, with the pair's weight."""
    def key(m):
        return tuple(np.round(m, 9).ravel() + 0.0)

    index = {}
    for e, m in enumerate(rm):
        index.setdefault(key(m), []).append(e)
    done = np.zeros(len(w0), bool)
    keep, weight = [], []
    for e, m in enumerate(rm):
        if done[e]:
            continue
        group = set(index[key(m)]) | set(index.get(key(m.T), []))
        group = [g for g in group if not done[g]]
        done[group] = True
        keep.append(e)
        weight.append(w0[group].sum())
    return rm[keep], np.array(weight)


class Gpu:
    def __init__(self, backend="cuda", batch=48):
        self.backend = dict(cuda=gpe.Cuda, metal=gpe.Metal)[backend]()
        self.m05, self.eng, self.ie = gpe.m05core.setup()
        self.grids, self.cons, self.batch = {}, {}, batch

    def grid(self, orders):
        if orders not in self.grids:
            rm, w0 = merge_transposes(*self.m05.euler_grid_o3(*orders))
            self.grids[orders] = rm, np.log(w0)
        return self.grids[orders]

    def energies(self, configs, orders):
        """E_LOCV4 (MeV) of each (na, 3) configuration."""
        na = len(configs[0])
        if na not in self.cons:
            self.cons[na] = gpe.constants(self.m05, self.eng, self.ie, na)
        rm, logw = self.grid(orders)
        cfgs = [self.m05.prep_su4_cfg(self.eng, p) for p in configs]
        recs = np.array([gpe.record(self.m05, na, c) for c in cfgs])
        logdet = np.array([-2 * np.linalg.slogdet(c[2])[1] for c in cfgs])
        # bound the device memory: the per-rotation state is 2 na^2 + 3 na + 12 floats
        size = max(1, min(self.batch, int(1.2e9 // ((2 * na * na + 3 * na + 12) * 4 * len(logw)))))
        out = []
        for a in range(0, len(recs), size):
            tail, en, _ = self.backend.run(na, recs[a:a + size], rm, logw, self.cons[na])
            out.append(gpe.reduce(logdet[a:a + size], logw, tail, en)[:, 2])
        return np.concatenate(out)

    def value_and_gradient(self, points, orders):
        """-> E, dE/dpoints [na,3] with no centre-of-mass component (2 * 3(na-1) + 1 energies)."""
        na = len(points)
        basis = helmert(na)
        points = points - points.mean(axis=0)
        moves = [basis.T @ unit.reshape(na - 1, 3) for unit in np.eye(3 * (na - 1))]
        configs = [points] + [points + s * STEP * m for m in moves for s in (1, -1)]
        e = self.energies(configs, orders)
        slope = (e[1::2] - e[2::2]) / (2 * STEP)
        return float(e[0]), basis.T @ slope.reshape(na - 1, 3)


def compare(backend, out):
    import fastsearch as fs
    from alpha_shape_gen_v2 import start_points
    gpu = Gpu(backend)
    rows = []
    for count, orders in [(6, (10, 10, 10)), (6, (14, 14, 14)), (8, (10, 10, 10)), (8, (14, 14, 14)),
                          (8, (20, 20, 20))]:
        p = start_points(count, 1)
        p = p - p.mean(axis=0)
        e_cpu, g_cpu, reps = fs.value_and_gradient(p, orders)         # warm up both
        gpu.energies([p], orders)
        t = perf_counter()
        e_cpu, g_cpu, reps = fs.value_and_gradient(p, orders)
        t_cpu = perf_counter() - t
        g_cpu -= g_cpu.mean(axis=0)
        t = perf_counter()
        e_gpu, g_gpu = gpu.value_and_gradient(p, orders)
        t_gpu = perf_counter() - t
        row = dict(na=count, orders=orders, cpu_adjoint_s=t_cpu, gpu_fd_s=t_gpu, gpu_rotations=len(gpu.grid(orders)[1]),
                   cpu_representatives=reps, E_error_MeV=e_gpu - e_cpu,
                   max_gradient_error=float(abs(g_gpu - g_cpu).max()), max_gradient=float(abs(g_cpu).max()),
                   load=os.getloadavg()[0])
        print(json.dumps(row), flush=True)
        rows.append(row)
    if out:
        Path(out).write_text(json.dumps(dict(host=socket.gethostname(), device=gpu.backend.name,
                                             cpu_threads=os.getenv("M05CORE_THREADS"), rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    compare(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
