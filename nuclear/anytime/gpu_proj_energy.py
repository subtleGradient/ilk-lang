"""Batched M05 projection energies (H_C3, H_LOCV4) on a GPU. OURS-numerics, label-free.

    <py> nuclear/anytime/gpu_proj_energy.py ref OUT.npz [per_core]        CPU double reference (m05core C kernel)
    <py> nuclear/anytime/gpu_proj_energy.py cuda|metal REF.npz OUT.json [per_core] [fast]

Reference energies are h_acc/n_acc of Binyamin's su4_proj_alphasq (through m05core, <5e-12 relative to the
upstream Python), on the upstream final grid, for the jittered configurations of gpu_proj.py. The GPU does not
group symmetry-equivalent rotations. Host preparation (upstream prep_su4_cfg, double) is timed separately.
"""
import ctypes as ct
import json
import os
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
import gpu_proj  # noqa: E402
from gpu_proj import amt_radius, jittered, B_W  # noqa: E402

m05core = amt_radius.m05core
STEP, NINT = 0.125, 4096                    # table of the 11 potential functionals in dm^2 (fm^2)


def constants(m05, eng, ie, na):
    """The CON record of gpu_proj_energy.h (follows m05_constants in m05core's _proj.h)."""
    b2 = B_W ** 2
    den = 1 + 2 * b2 * eng.betas
    pref, rate = den ** -1.5, -eng.betas / den
    vc = eng.sog["VCoul_erf"]
    pn = 3 * eng.poly["VC_pn_ev"] + eng.poly["V0_pn_ev"]
    odd = eng.odd_sog
    jw = [(ie["v0_pp"] - vc) + vc + ie["v0_nn"] + 3 * ie["v0_c1"] + ie["v0_c0"],
          3 * (odd["V1_pp_od"] - vc) + 3 * vc + 3 * odd["V1_nn_od"] + 3 * odd["VC_pn_od"] + odd["V0_pn_od"],
          ie["dv_pp"] + ie["dv_nn"], vc, ie["dv_pp"], ie["dv_nn"], 3 * ie["dv_c1"] + ie["dv_c0"], *pn[1:5]]
    jw = np.array(jw) * pref
    x = STEP * np.arange(NINT + 1)
    ex = np.exp(np.outer(x, rate))
    p, d = ex @ jw.T, STEP * (ex * rate) @ jw.T                     # values and scaled derivatives, [x, 11]
    p0, p1, m0, m1 = p[:-1], p[1:], d[:-1], d[1:]
    table = np.stack([p0, m0, 3 * (p1 - p0) - 2 * m0 - m1, 2 * (p0 - p1) + m0 + m1], axis=-1)
    den3 = 1 + 1.5 * b2 * eng.al5
    chan = np.stack([eng.fits["s_pn"], eng.fits["s_pp"], eng.fits["s_nn"]], axis=1) * (den3 ** -1.5)[:, None]
    head = [b2, m05.HBAR_C ** 2, m05.HB2_2M0, 2 * na * (m05.M_P + m05.M_N), ie["coul_3b"],
            (eng.s_pp_4 + eng.s_pn_4) / ie["w3_mid"], 2 ** -1.5, -(1 / (2 * b2)) / 2, 1 / STEP, NINT]
    return np.concatenate([head, -eng.al5 / den3, chan.ravel(), table.ravel()])


def record(m05, na, cfg):
    """The CFG record of one prepared configuration."""
    pts, _, c, fp, fn, dfp, dfn, dtp, dtn, ptan = cfg[:10]
    mp, mn, mt = m05.M_P, m05.M_N, 2 * na * (m05.M_P + m05.M_N)
    left = np.linalg.inv(c).T                                       # A(f) = c^-T f c^T
    a1 = ((1 / (2 * mp) - 1 / (2 * mt)) * fp + (1 / (2 * mn) - 1 / (2 * mt)) * fn
          + ((0.25 - mp / mt) / (2 * mp)) * dfp + ((0.25 - mn / mt) / (2 * mn)) * dfn)
    a2 = ((0.25 - mp / mt) / (2 * mp)) * dtp + ((0.25 - mn / mt) / (2 * mn)) * dtn
    mean = [0.25 * 2 * (np.trace(p) + np.trace(n)) / na for p, n in ((fp, fn), (dfp, dfn), (dtp, dtn))]
    return np.concatenate([pts.ravel(), (left @ a1 @ c.T).ravel(), (left @ a2 @ c.T).ravel(), ptan.ravel(), mean])


def prepared(core, count):
    m05, eng, ie = m05core.setup()
    return [m05.prep_su4_cfg(eng, p) for p in jittered(core, count)]


def reference(out, per_core):
    m05, eng, ie = m05core.setup()
    kernels = {n: m05core.Kernel(nthreads=n) for n in (1, 2)}
    data, info = {}, dict(host=socket.gethostname(), kernel=kernels[1].symbol, cores={})
    for core in m05core.CORES:
        rm, w0 = amt_radius.grid(core)
        t = perf_counter()
        cfgs = prepared(core, per_core)
        t_prep = perf_counter() - t
        t = perf_counter()
        one = [kernels[1].run(m05, eng, ie, c, c, rm, w0)[0] for c in cfgs[:4]]
        t_one = (perf_counter() - t) / len(one)
        rows = one + [kernels[2].run(m05, eng, ie, c, c, rm, w0)[0] for c in cfgs[4:]]
        data[core] = np.array(rows)
        info["cores"][core] = dict(prep_s_per_config=t_prep / per_core, c_1thread_s_per_config=t_one,
                                   total_s=perf_counter() - t)
        print(core, info["cores"][core], "load", os.getloadavg()[0], flush=True)
        np.savez(out, info=np.array(json.dumps(info)), **data)


class Cuda:
    def __init__(self, fast=False):
        import gpu_proj_nv as nv
        self.nv, self.dev, self.fast = nv, nv.Device(), fast
        self.name = self.dev.name
        self.modules = {}

    def module(self, na, real):
        if (na, real) not in self.modules:
            opts = [f"-DNA={na}", f"-DREAL={real}", "--gpu-architecture=sm_61"]
            if self.fast:
                opts.append("--use_fast_math")
            ptx = self.nv.compile_ptx((HERE / "gpu_proj_energy.cu").read_text(),
                                      {"gpu_proj_energy.h": (HERE / "gpu_proj_energy.h").read_text()}, opts)
            mod = self.dev.module(ptx)
            self.modules[na, real] = [self.dev.function(mod, k) for k in ("k_en_prep", "k_en_centre")]
        return self.modules[na, real]

    def run(self, na, recs, rm, logw, con, real="float"):
        d, ncfg, nrot = self.dev, len(recs), len(logw)
        prep, centre = self.module(na, real)
        dtype = np.float32 if real == "float" else np.float64
        item = dtype().itemsize
        st_n = 2 * na * na + 3 * na + 12
        ncentre = (na * (na + 1) // 2) ** 2
        t0 = perf_counter()
        ptr = [d.upload(a.astype(dtype)) for a in (recs, rm.reshape(nrot, 9), con)]
        st = d.alloc(ncfg * nrot * st_n * item)
        i = ct.c_int
        d.launch(prep, ncfg * nrot, [ptr[0], ptr[1], ptr[2], st, i(ncfg), i(nrot)])
        d.sync()
        # tails only: strided copy through host is simplest
        full = d.read(st, (ncfg * nrot, st_n), dtype)
        tail = full[:, -3:].astype(float).reshape(ncfg, nrot, 3)
        lm = logw + 4 * tail[..., 0]
        act = np.flatnonzero((np.exp(lm - lm.max(axis=1, keepdims=True)) > 1e-6).ravel()).astype(np.int32)
        t1 = perf_counter()
        p_act = d.upload(act)
        p_out = d.alloc(len(act) * 2 * item)
        chunk = max(1, int(1.5e9 // (ncentre * na * na)))           # blocks per launch (display watchdog)
        for a in range(0, len(act), chunk):
            m = min(chunk, len(act) - a)
            d.launch(centre, m * 128, [ptr[0], st, ptr[2], ct.c_uint64(p_act.value + 4 * a),
                                       ct.c_uint64(p_out.value + 2 * item * a), i(m), i(nrot)], block=128)
            d.sync()
        t2 = perf_counter()
        en = np.zeros((ncfg * nrot, 2))
        en[act] = d.read(p_out, (len(act), 2), dtype)
        d.free(*ptr, st, p_act, p_out)
        return tail, en.reshape(ncfg, nrot, 2), dict(prep_s=t1 - t0, centre_s=t2 - t1, active=int(len(act)))


class Metal:
    def __init__(self, fast=False):
        self.tmp = tempfile.TemporaryDirectory()
        self.bin = Path(self.tmp.name) / "gpe"
        self.fast = fast
        subprocess.run(["xcrun", "clang", "-O2", "-fobjc-arc", "-framework", "Foundation", "-framework", "Metal",
                        str(HERE / "gpu_proj_energy_metal.m"), "-o", str(self.bin)], check=True)

    def run(self, na, recs, rm, logw, con, real="float"):
        ncfg, nrot = len(recs), len(logw)
        payload = struct.pack("<iiii", na, ncfg, nrot, len(con)) + b"".join(
            np.ascontiguousarray(a, np.float32).tobytes() for a in (recs, rm.reshape(nrot, 9), logw, con))
        p = subprocess.run([str(self.bin), str(HERE), "fast" if self.fast else "safe"], input=payload,
                           capture_output=True)
        if p.returncode:
            raise RuntimeError(p.stderr.decode()[-3000:])
        info = json.loads(p.stderr.decode().strip().splitlines()[-1])
        self.name = info.pop("device")
        out = np.frombuffer(p.stdout, np.float32).astype(float).reshape(ncfg, nrot, 5)
        return out[..., :3], out[..., 3:], info


def reduce(recs_logdet_s, logw, tail, en):
    """-> [n_acc, E_c3, E_locv, point mean-square radius] per configuration, accumulated in double."""
    lm = logw + 4 * tail[..., 0]
    top = lm.max(axis=1, keepdims=True)
    mass = np.exp(lm - top)
    mass[~(mass > 1e-6)] = 0
    total = mass.sum(axis=1)
    e = tail[..., 1:2] + en
    energy = (mass[..., None] * e).sum(axis=1) / total[:, None]
    n_acc = np.exp(top[:, 0] - 4 * recs_logdet_s) * total
    return np.column_stack([n_acc, energy, (mass * tail[..., 2]).sum(axis=1) / total])


def run(backend_name, ref_path, out_path, per_core, fast):
    m05, eng, ie = m05core.setup()
    ref = np.load(ref_path)
    info = json.loads(str(ref["info"]))
    backend = dict(cuda=Cuda, metal=Metal)[backend_name](fast)
    result = dict(backend=backend_name, fast_math=fast, host=socket.gethostname(),
                  provenance="OURS-numerics; reference = m05core C double (<5e-12 rel. to upstream Python)",
                  reference_host=info["host"], cores={})
    for core, (na, _, _) in m05core.CORES.items():
        if core not in ref.files:
            continue
        want = ref[core][:per_core]
        count = len(want)
        rm, w0 = amt_radius.grid(core)
        t = perf_counter()
        cfgs = prepared(core, count)
        t_up = perf_counter() - t
        t = perf_counter()
        recs = np.array([record(m05, na, c) for c in cfgs])
        logdet_s = np.array([-2 * np.linalg.slogdet(c[2])[1] for c in cfgs])
        con = constants(m05, eng, ie, na)
        t_rec = perf_counter() - t
        backend.run(na, recs[:1], rm, np.log(w0), con)              # warm up (module compile)
        t = perf_counter()
        tail, en, times = backend.run(na, recs, rm, np.log(w0), con)
        got = reduce(logdet_s, np.log(w0), tail, en)
        wall = perf_counter() - t
        want_e = want[:, 1:3] / want[:, :1]
        err = got[:, 1:3] - want_e
        row = dict(na=na, rotations=len(w0), configs=count, active_rotations=times["active"],
                   max_abs_err_c3_MeV=float(np.max(abs(err[:, 0]))),
                   max_abs_err_locv_MeV=float(np.max(abs(err[:, 1]))),
                   rms_err_locv_MeV=float(np.sqrt(np.mean(err[:, 1] ** 2))),
                   mean_err_locv_MeV=float(np.mean(err[:, 1])),
                   max_rel_err_norm=float(np.max(abs(got[:, 0] / want[:, 0] - 1))),
                   max_abs_err_point_ms_fm2=float(np.max(abs(got[:, 3] - want[:, 3] / want[:, 0]))),
                   E_locv_range_MeV=[float(want_e[:, 1].min()), float(want_e[:, 1].max())],
                   gpu_prep_s=times["prep_s"], gpu_centre_s=times["centre_s"], gpu_wall_s=wall,
                   gpu_configs_per_s=count / (times["prep_s"] + times["centre_s"]),
                   host_prep_upstream_s=t_up, host_record_s=t_rec,
                   pipeline_configs_per_s=count / (wall + t_up + t_rec),
                   c_1thread_configs_per_s=1 / info["cores"][core]["c_1thread_s_per_config"])
        result["cores"][core] = row
        result["device"] = backend.name
        print(core, row, flush=True)
        Path(out_path).write_text(json.dumps(result, indent=1) + "\n")


if __name__ == "__main__":
    if sys.argv[1] == "ref":
        reference(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else gpu_proj.PER_CORE)
    else:
        run(sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else gpu_proj.PER_CORE,
            "fast" in sys.argv[5:])
