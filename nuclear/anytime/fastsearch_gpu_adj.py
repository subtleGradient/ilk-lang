"""Reverse-mode E_LOCV4 gradient on a GPU (OURS-numerics): engine `gpu-adj` of fastsearch_run.py.

fastsearch_gpu.py (frozen: the v3 search rule names it at 96dd072) stays the finite-difference engine `gpu`.

Interface: GpuAdjoint("cuda"|"metal").value_and_gradient(points[na,3] fm, orders) ->
(E_LOCV4 MeV, dE/dpoints [na,3] MeV/fm without centre-of-mass component). Kernels: fastsearch_gpu_adj.h with
gpu_proj_energy.h; host chain: fastsearch_records.py. FP32 on the device, double accumulation on the host.
"""
import ctypes as ct
import hashlib
import os
import struct
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import helmert

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import fastsearch_gpu as fg  # noqa: E402
from fastsearch_records import records  # noqa: E402

SOURCES = ("gpu_proj_energy.h", "fastsearch_gpu_adj.h")


def _cache_dir():
    path = Path.home() / ".cache/fastsearch"
    path.mkdir(parents=True, exist_ok=True)
    return path


def _install(path, write):
    """Build into a private name, then rename: concurrent starts may build the same file."""
    if not path.exists():
        partial = path.with_name(f"{path.name}.{os.getpid()}")
        write(partial)
        os.replace(partial, path)
    return path


class CudaAdjoint:
    """k_fwd, k_adj_centre, k_adj_prep of fastsearch_gpu_adj.cu for one configuration at a time."""

    def __init__(self, dev):
        import gpu_proj_nv as nv
        self.nv, self.dev, self.modules = nv, dev, {}

    def module(self, na, real):
        if (na, real) not in self.modules:
            headers = {n: (HERE / n).read_text() for n in SOURCES}
            source = (HERE / "fastsearch_gpu_adj.cu").read_text()
            options = [f"-DNA={na}", f"-DREAL={real}", "--gpu-architecture=sm_61"]
            key = hashlib.sha256("".join([source, *headers.values(), *options]).encode()).hexdigest()[:24]
            ptx = _install(_cache_dir() / f"{key}.ptx",
                           lambda out: out.write_bytes(self.nv.compile_ptx(source, headers, options))).read_bytes()
            mod = self.dev.module(ptx)
            self.modules[na, real] = [self.dev.function(mod, k) for k in ("k_fwd", "k_adj_centre", "k_adj_prep")]
        return self.modules[na, real]

    def run(self, na, rec, rm, logw, con, real="float"):
        """-> tails [nrot, 3] and the OUT records [nrot, OUT_STRIDE] (zero for screened rotations), in double."""
        d, nrot = self.dev, len(logw)
        forward, centre, prep = self.module(na, real)
        dtype = np.float32 if real == "float" else np.float64
        item = dtype().itemsize
        st_n = 2 * na * na + 3 * na + 12
        acc_n = 2 * na * na + 6 * na + 12
        out_n = 1 + (3 * na + 2 * na * na + 9 * na + 3) + 3 * na
        ncentre = (na * (na + 1) // 2) ** 2
        i = ct.c_int
        ptr = []
        try:
            def keep(p):
                ptr.append(p)
                return p

            p_rec, p_rm, p_con = (keep(d.upload(a.astype(dtype))) for a in (rec, rm.reshape(nrot, 9), con))
            st, tails = keep(d.alloc(nrot * st_n * item)), keep(d.alloc(nrot * 3 * item))
            d.launch(forward, nrot, [p_rec, p_rm, p_con, st, tails, i(1), i(nrot)])
            d.sync()
            tail = d.read(tails, (nrot, 3), dtype).astype(float)
            lm = logw + 4 * tail[:, 0]
            act = np.flatnonzero(np.exp(lm - lm.max()) > 1e-6).astype(np.int32)
            p_act = keep(d.upload(act))
            acc = keep(d.upload(np.zeros((len(act), acc_n), dtype)))
            out = keep(d.alloc(len(act) * out_n * item))
            chunk = max(1, int(6e8 // (ncentre * na * na)))                # blocks per launch (display watchdog)
            for a in range(0, len(act), chunk):
                m = min(chunk, len(act) - a)
                d.launch(centre, m * 128, [p_rec, st, p_con, ct.c_uint64(p_act.value + 4 * a),
                                           ct.c_uint64(acc.value + a * acc_n * item), i(m), i(nrot)], block=128)
                d.sync()
            d.launch(prep, len(act), [p_rec, p_rm, p_con, st, acc, p_act, out, i(len(act)), i(nrot)], block=32)
            d.sync()
            full = np.zeros((nrot, out_n))
            full[act] = d.read(out, (len(act), out_n), dtype)
        finally:
            if ptr:
                d.free(*ptr)
        return tail, full


class MetalAdjoint:
    """One long-lived fastsearch_metal.m process per Python process: pipelines are compiled once per na."""

    def __init__(self):
        source = HERE / "fastsearch_metal.m"
        key = hashlib.sha256(source.read_bytes()).hexdigest()[:24]
        binary = _install(_cache_dir() / f"metal-{key}", lambda out: subprocess.run(
            ["xcrun", "clang", "-O2", "-fobjc-arc", "-framework", "Foundation", "-framework", "Metal",
             str(source), "-o", str(out)], check=True))
        self.proc = subprocess.Popen([str(binary), str(HERE)], stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def _read(self, n):
        data = self.proc.stdout.read(n)
        if len(data) != n:
            raise RuntimeError(f"Metal server stopped (exit {self.proc.poll()}); see its message above")
        return data

    def run(self, na, rec, rm, logw, con, real="float"):
        if real != "float":
            raise ValueError("Metal has no FP64")
        nrot = len(logw)
        out_n = 1 + (3 * na + 2 * na * na + 9 * na + 3) + 3 * na
        self.proc.stdin.write(struct.pack("<iii", na, nrot, len(con)) + b"".join(
            np.ascontiguousarray(a, np.float32).tobytes() for a in (rec, rm.reshape(nrot, 9), logw, con)))
        self.proc.stdin.flush()
        data = np.frombuffer(self._read(4 * nrot * (3 + out_n)), np.float32).astype(float)
        return data[:3 * nrot].reshape(nrot, 3), data[3 * nrot:].reshape(nrot, out_n)


class GpuAdjoint(fg.Gpu):
    def __init__(self, backend="cuda"):
        if backend == "cuda":
            super().__init__(backend)
        else:                                       # the one-shot Metal host of fastsearch_gpu is not needed here
            self.m05, self.eng, self.ie = fg.gpe.m05core.setup()
            self.grids, self.cons = {}, {}
        self.runner = CudaAdjoint(self.backend.dev) if backend == "cuda" else MetalAdjoint()

    def value_and_gradient(self, points, orders, real="float"):
        """One forward and one backward pass on the device, then the host chain to the centres."""
        na = len(points)
        basis = helmert(na)
        points = points - points.mean(axis=0)
        moves = [basis.T @ unit.reshape(na - 1, 3) for unit in np.eye(3 * (na - 1))]
        h = 1e-6
        recs, _ = records(self.m05, self.eng, np.array([points] + [points + h * m for m in moves]))
        if na not in self.cons:
            self.cons[na] = fg.gpe.constants(self.m05, self.eng, self.ie, na)
        rm, logw = self.grid(orders)
        tail, out = self.runner.run(na, recs[0], rm, logw, self.cons[na], real)
        lm = logw + 4 * tail[:, 0]
        mass = np.exp(lm - lm.max())
        mass[~(mass > 1e-6)] = 0
        mass /= mass.sum()
        used = mass > 0
        mass, out = mass[used], out[used]
        value = float(mass @ out[:, 0])
        width = recs.shape[1]
        record_bar = mass @ out[:, 1:1 + width]
        record_bar[:3 * na] += (mass * (out[:, 0] - value)) @ out[:, 1 + width:]
        slope = (recs[1:] - recs[0]) @ record_bar / h
        return value, basis.T @ slope.reshape(na - 1, 3)
