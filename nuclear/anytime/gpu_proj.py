"""Batched M05 radius-only angular projection on a GPU: configurations x rotations. OURS-numerics, label-free.

    ilk-python nuclear/anytime/gpu_proj.py ref   OUT.npz              CPU double reference (amt_radius)
    <py> nuclear/anytime/gpu_proj.py cuda|metal REF.npz OUT.json      GPU run, fidelity and throughput

Physics: upstream M05 03af72a (B. T. Bair-Mosheh). Configurations are jitters of the nine exposed winners:
per-core scale factor U(0.95,1.05) and an independent N(0, 0.15 fm) kick per centre coordinate. No labels.
"""
import json
import socket
import struct
import subprocess
import sys
import tempfile
from pathlib import Path
from time import perf_counter

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import amt_radius  # noqa: E402  (loads the sha-checked upstream module and the m05core core table)

PER_CORE = 128
SEED = 20261207
B_W = 1.43


def jittered(core, count=PER_CORE):
    """(count, na, 3) centred centres in fm."""
    m05 = amt_radius.module()
    na, arch, scale = amt_radius.m05core.CORES[core]
    builder = m05.candidate_architectures(na)[arch][1]
    rng = np.random.default_rng([SEED, na])
    out = []
    for _ in range(count):
        p = np.asarray(builder(scale * rng.uniform(0.95, 1.05)), float) + rng.normal(0, 0.15, (na, 3))
        out.append(p - p.mean(axis=0))
    return np.array(out)


def charge_shift_const():
    m05 = amt_radius.module()
    return m05.ETA_CAV_PKT, m05.R2_EP + m05.RE2_N


def sigma_bank():
    """rate[5], direct weight[5], exchange weight[5]; mean(sigma_p, sigma_n) = trace contraction / na."""
    e = amt_radius.packet_bank()
    den = 1 + 2 * e.b2 * e.al5
    like = e.fits["s_pp"] + e.fits["s_nn"]
    return np.concatenate([e.al5 / den, den ** -1.5 * (like + 2 * e.fits["s_pn"]), den ** -1.5 * like / 2])


def reference(out):
    m05 = amt_radius.module()
    data, seconds = {}, {}
    for core in amt_radius.m05core.CORES:
        pts = jittered(core)
        rm, w0 = amt_radius.grid(core)
        t = perf_counter()
        cfgs = [m05.prep_su4_cfg(amt_radius.packet_bank(), p) for p in pts]
        t1 = perf_counter()
        radius = np.array([amt_radius.radius_only(c, rm, w0) for c in cfgs])
        t2 = perf_counter()
        data[f"{core}/radius"] = radius
        data[f"{core}/sigma"] = np.array([(c[11] + c[12]) / 2 for c in cfgs])
        seconds[core] = dict(prep_s=t1 - t, radius_s=t2 - t1)
        print(core, seconds[core], flush=True)
    data["seconds"] = np.array(json.dumps(dict(host=socket.gethostname(), cores=seconds)))
    np.savez(out, **data)


class Cuda:
    kind = "cuda"

    def __init__(self):
        import gpu_proj_nv as nv
        self.nv = nv
        self.dev = nv.Device()
        self.name = self.dev.name
        self.modules = {}
        self.chunk = 1 << 19                      # rotation threads per launch (display watchdog)

    def module(self, na, real):
        if (na, real) not in self.modules:
            src = (HERE / "gpu_proj_cuda.cu").read_text()
            hdr = {"gpu_proj_radius.h": (HERE / "gpu_proj_radius.h").read_text()}
            ptx = self.nv.compile_ptx(src, hdr, [f"-DNA={na}", f"-DREAL={real}", "--gpu-architecture=sm_61"])
            mod = self.dev.module(ptx)
            self.modules[na, real] = {k: self.dev.function(mod, k)
                                      for k in ("k_rot", "k_reduce", "k_sig_prep", "k_sig_pair")}
        return self.modules[na, real]

    def run(self, pts, rm, logw, inv4b2, bank, real="float", repeats=5):
        import ctypes as ct
        d, (ncfg, na, _), nrot = self.dev, pts.shape, len(logw)
        fn = self.module(na, real)
        dtype = np.float32 if real == "float" else np.float64
        scalar = ct.c_float if real == "float" else ct.c_double
        item = dtype().itemsize
        inputs = [a.astype(dtype) for a in (pts, rm.reshape(nrot, 9), logw, bank)]
        ptr = [d.upload(a) for a in inputs]
        p_pts, p_rm, p_lw, p_bank = ptr
        sizes = dict(rot=ncfg * nrot * 2, red=ncfg * 3, s=ncfg * na * na, p=ncfg * na * na, sp=ncfg * na * na)
        buf = {k: d.alloc(v * item) for k, v in sizes.items()}
        step = max(1, self.chunk // nrot)
        i = ct.c_int

        def at(ptr, offset):
            return ct.c_uint64(ptr.value + offset * item)

        def radius_pass():
            for a in range(0, ncfg, step):
                m = min(step, ncfg - a)
                out = at(buf["rot"], a * nrot * 2)
                d.launch(fn["k_rot"], m * nrot, [at(p_pts, a * na * 3), p_rm, scalar(inv4b2), out, i(m), i(nrot)])
                d.launch(fn["k_reduce"], m, [out, p_lw, at(buf["red"], a * 3), i(m), i(nrot)])
            d.sync()

        def sigma_pass():
            d.launch(fn["k_sig_prep"], ncfg, [p_pts, scalar(inv4b2), buf["s"], buf["p"], i(ncfg)])
            d.launch(fn["k_sig_pair"], ncfg * na * na, [p_pts, buf["s"], buf["p"], p_bank, buf["sp"], i(ncfg)])
            d.sync()

        times = dict(rot=[], sigma=[])
        for _ in range(repeats):
            for key, f in (("rot", radius_pass), ("sigma", sigma_pass)):
                t = perf_counter()
                f()
                times[key].append(perf_counter() - t)
        red = d.read(buf["red"], (ncfg, 3), dtype).astype(float)
        sig = d.read(buf["sp"], (ncfg, na * na), dtype).astype(float).sum(axis=1)
        d.free(*ptr, *buf.values())
        return red, sig, {k: float(np.median(v)) for k, v in times.items()}


class Metal:
    """cake: gpu_proj_metal.m compiled once; each run is one process (compile of MSL excluded from timings)."""
    kind = "metal"

    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.bin = Path(self.tmp.name) / "gpm"
        subprocess.run(["xcrun", "clang", "-O2", "-fobjc-arc", "-framework", "Foundation", "-framework", "Metal",
                        str(HERE / "gpu_proj_metal.m"), "-o", str(self.bin)], check=True)

    def run(self, pts, rm, logw, inv4b2, bank, real="float", repeats=5):
        if real != "float":
            raise ValueError("Metal has no FP64")
        ncfg, na, _ = pts.shape
        nrot = len(logw)
        payload = struct.pack("<iiiif", na, ncfg, nrot, repeats, inv4b2) + b"".join(
            np.ascontiguousarray(a, np.float32).tobytes() for a in (pts, rm.reshape(nrot, 9), logw, bank))
        p = subprocess.run([str(self.bin), str(HERE)], input=payload, capture_output=True)
        if p.returncode:
            raise RuntimeError(p.stderr.decode()[-3000:])
        info = json.loads(p.stderr.decode().strip().splitlines()[-1])
        self.name = info["device"]
        out = np.frombuffer(p.stdout, np.float32).astype(float)
        red = out[:ncfg * 3].reshape(ncfg, 3)
        sig = out[ncfg * 3:].reshape(ncfg, na * na).sum(axis=1)
        return red, sig, dict(rot=info["rot_s"], sigma=info["sigma_s"])


def assemble(na, red, sigma):
    eta, finite = charge_shift_const()
    b2 = B_W ** 2
    point_ms = red[:, 2] / na + 1.5 * b2 - 1.5 * b2 / (4 * na)
    return np.sqrt(point_ms + (1 - eta * sigma / (1 + sigma)) ** -0.5 * finite)


def gpu_inputs(core, count=PER_CORE):
    rm, w0 = amt_radius.grid(core)
    return jittered(core, count), rm, np.log(w0), 1 / (4 * B_W ** 2), sigma_bank()


def run(backend_name, ref_path, out_path):
    backend = dict(cuda=Cuda, metal=Metal)[backend_name]()
    ref = np.load(ref_path)
    ref_s = json.loads(str(ref["seconds"]))
    reals = ["float", "double"] if backend_name == "cuda" else ["float"]
    result = dict(backend=backend_name, host=socket.gethostname(), per_core=PER_CORE, seed=SEED,
                  provenance="OURS-numerics; reference = amt_radius.radius_only (UPSTREAM-EXACT to 2e-15 fm)",
                  reference_host=ref_s["host"], runs={})
    for real in reals:
        rows, total = {}, np.zeros(2)
        for core, (na, _, _) in amt_radius.m05core.CORES.items():
            inputs = gpu_inputs(core)
            backend.run(*inputs, real=real, repeats=1)                      # warm up (module compile)
            red, sig, times = backend.run(*inputs, real=real, repeats=7)
            radius = assemble(na, red, sig)
            err = radius - ref[f"{core}/radius"]
            sec = times["rot"] + times["sigma"]
            rows[core] = dict(na=na, rotations=len(inputs[2]), max_abs_err_fm=float(np.max(abs(err))),
                              rms_err_fm=float(np.sqrt(np.mean(err ** 2))),
                              max_abs_sigma_err=float(np.max(abs(sig - ref[f"{core}/sigma"]))),
                              rot_s=times["rot"], sigma_s=times["sigma"], configs_per_s=PER_CORE / sec,
                              cpu_numpy_configs_per_s=PER_CORE / (ref_s["cores"][core]["prep_s"]
                                                                  + ref_s["cores"][core]["radius_s"]))
            total += (sec, ref_s["cores"][core]["prep_s"] + ref_s["cores"][core]["radius_s"])
            print(real, core, rows[core], flush=True)
        n = PER_CORE * len(rows)
        result["runs"][real] = dict(cores=rows, configs=n, gpu_s=total[0], configs_per_s=n / total[0],
                                    cpu_numpy_configs_per_s=n / total[1],
                                    max_abs_err_fm=max(r["max_abs_err_fm"] for r in rows.values()))
        # saturated batch: 16 copies of the largest core, so launch overhead is amortised
        for core in ("20Ne", "40Ca", "56Ni"):
            pts, *rest = gpu_inputs(core)
            big = np.tile(pts, (16, 1, 1))
            _, _, times = backend.run(big, *rest, real=real, repeats=3)
            result["runs"][real].setdefault("batch2048_configs_per_s", {})[core] = len(big) / (times["rot"]
                                                                                              + times["sigma"])
        print(real, result["runs"][real]["batch2048_configs_per_s"], flush=True)
    result["device"] = backend.name
    Path(out_path).write_text(json.dumps(result, indent=1) + "\n")


if __name__ == "__main__":
    if sys.argv[1] == "ref":
        reference(sys.argv[2])
    else:
        run(*sys.argv[1:4])
