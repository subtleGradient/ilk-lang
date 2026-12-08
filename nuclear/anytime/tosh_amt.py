"""Batched direct-packet M05 radius preview on CUDA; all lengths in fm."""
import ctypes as ct
import hashlib
import json
import socket
import statistics
import subprocess
import sys
from functools import lru_cache
from pathlib import Path
from time import perf_counter_ns

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "nuclear/theory/machines"))
from m05final_common import load_m05

upstream = lru_cache(maxsize=1)(load_m05)


def charge_shift(sigma):
    m = upstream()
    dilation = (1 - m.ETA_CAV_PKT * sigma / (1 + sigma)) ** -0.5
    return dilation * (m.R2_EP + m.RE2_N)


def pack(points, widths, shifts):
    blocks = [np.asarray(p, dtype=np.float64) for p in points]
    if any(p.ndim != 2 or p.shape[1] != 3 or not len(p) for p in blocks):
        raise ValueError("expected nonempty (alpha count,3) point arrays")
    n = np.array([len(p) for p in blocks], dtype=np.int64)
    if n.sum() >= 2**32:
        raise ValueError("point index exceeds kernel range")
    b = np.broadcast_to(widths, n.shape)
    if np.any(b <= 0):
        raise ValueError("expected positive packet width")
    meta = np.column_stack((n.cumsum()-n, n, 1.5*b*b*(1-1/(4*n)), np.broadcast_to(shifts, n.shape)))
    xyz = np.concatenate(blocks) if blocks else np.empty((0, 3))
    if not np.isfinite(meta).all() or not np.isfinite(xyz).all():
        raise ValueError("expected finite inputs")
    return np.ascontiguousarray(xyz), np.ascontiguousarray(meta, dtype=np.float64)


def run_device(xyz, meta, repeats=1):
    cuda = ct.CDLL("libcuda.so.1")
    def call(name, *args):
        rc = getattr(cuda, name)(*args)
        if rc:
            reason = ct.c_char_p()
            cuda.cuGetErrorString(rc, ct.byref(reason))
            raise RuntimeError(f"{name}: {reason.value} ({rc})")

    call("cuInit", 0)
    context, module, fn = ct.c_void_p(), ct.c_void_p(), ct.c_void_p()
    call("cuCtxCreate_v2", ct.byref(context), 0, 0)
    try:
        call("cuModuleLoadData", ct.byref(module), (HERE/"tosh_amt.ptx").read_bytes())
        call("cuModuleGetFunction", ct.byref(fn), module, b"intrinsic")
        out = np.empty(len(meta))
        device = []
        for data in (xyz, meta, out):
            ptr = ct.c_uint64()
            call("cuMemAlloc_v2", ct.byref(ptr), ct.c_size_t(data.nbytes))
            if data is not out:
                call("cuMemcpyHtoD_v2", ptr, ct.c_void_p(data.ctypes.data), ct.c_size_t(data.nbytes))
            device.append(ptr)
        count = ct.c_uint(len(meta))
        args = (ct.c_void_p*4)(*(ct.addressof(v) for v in (*device, count)))
        samples = []
        for _ in range(repeats):
            start = perf_counter_ns()
            call("cuLaunchKernel", fn, (len(out)+63)//64, 1, 1, 64, 1, 1, 0, None, args, None)
            call("cuCtxSynchronize")
            samples.append((perf_counter_ns()-start)/1e6)
        call("cuMemcpyDtoH_v2", ct.c_void_p(out.ctypes.data), device[-1], ct.c_size_t(out.nbytes))
        return out, samples
    finally:
        call("cuCtxDestroy_v2", context)


def intrinsic(points, widths=1.43, charge_shift_fm2=0.0):
    """GPU rms radii; zero shift gives point radii, finite-size shift gives charge radii."""
    xyz, meta = pack(points, widths, charge_shift_fm2)
    return run_device(xyz, meta)[0] if len(meta) else np.empty(0)


def from_configs(configs):
    """Charge-radius preview for a batch of upstream prep_su4_cfg tuples."""
    configs = list(configs)
    return intrinsic([c[0] for c in configs], [c[1] for c in configs],
                     [charge_shift((c[11]+c[12])/2) for c in configs])


def benchmark():
    audit = ROOT/"nuclear/theory/results/m05-final-audit-work"
    replay = audit/"replay-cake/m05final-replay.json"
    checks = audit/"checks-cake.json"
    fixtures = json.loads(replay.read_bytes())["winners"]
    refs = json.loads(checks.read_bytes())["stage2_rebuilt"]
    points, shifts, projected = [], [], []
    for name, row in refs.items():
        na = int(''.join(c for c in name if c.isdigit()))//4
        p = np.array(fixtures[str(na)])
        builder = dict(upstream().candidate_architectures(na))[row["arch"]]
        built = builder(row["sc"])
        np.testing.assert_allclose(p, built-built.mean(axis=0), atol=1e-12)
        points.append(p)
        shifts.append(charge_shift(row["sig_m"]))
        projected.append(row["rE"])

    start = perf_counter_ns()
    result = intrinsic(points, charge_shift_fm2=shifts)
    one_call_ms = (perf_counter_ns()-start)/1e6
    cpu = np.array([np.sqrt(np.mean(np.sum((p-p.mean(axis=0))**2, axis=1))
                    + 1.5*1.43**2 - 1.5*1.43**2/(4*len(p)) + s)
                    for p, s in zip(points, shifts)])
    np.testing.assert_allclose(result, cpu, rtol=1e-13)
    translated = intrinsic([p+[700, -20, 45] for p in points], charge_shift_fm2=shifts)
    np.testing.assert_allclose(result, translated, atol=1e-12, rtol=0)
    timings = []
    for copies in (1, 1024):
        xyz, meta = pack(points*copies, 1.43, shifts*copies)
        out, ms = run_device(xyz, meta, 31)
        np.testing.assert_allclose(out, np.tile(cpu, copies), rtol=1e-13)
        timings.append(dict(configs=len(meta), distinct=len(cpu), warm_launches=len(ms)-1,
                            median_launch_sync_ms=statistics.median(ms[1:])))
    delta = result-projected
    return dict(host=socket.gethostname(), backend="CUDA Driver API sm_61 PTX fp64",
                gpu=subprocess.check_output(["nvidia-smi", "--id=0", "--query-gpu=name,uuid,driver_version",
                                             "--format=csv,noheader"], text=True).strip(),
                fixture_sha256={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in (replay,checks)},
                upstream_revision="03af72a", single_batch_end_to_end_ms=one_call_ms,
                timings=timings, cpu_max_abs_fm=float(max(abs(result-cpu))),
                translated_max_abs_fm=float(max(abs(result-translated))),
                projection_rmse_fm=float(np.sqrt(np.mean(delta**2))),
                winners={name:dict(arch=refs[name]["arch"], scale_fm=refs[name]["sc"],
                                   intrinsic_fm=a, projected_fm=b, difference_fm=e)
                         for name,a,b,e in zip(refs, result, projected, delta)})


if __name__ == "__main__":
    receipt = json.dumps(benchmark(), indent=2)+"\n"
    (HERE/"tosh_amt_receipt.json").write_text(receipt)
    print(receipt, end="")
