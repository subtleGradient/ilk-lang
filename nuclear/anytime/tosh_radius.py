"""Run with ilk-python tosh_radius.py {synthetic,dev}; import predict on tosh."""
import argparse
import csv
import ctypes as ct
import hashlib
import json
import platform
import socket
import statistics
import subprocess
import time
from pathlib import Path

import numpy as np
from radius import baseline as base


HERE = Path(__file__).resolve().parent
PTX = HERE / "tosh_radius.ptx"


def kernel(rows, repetitions=1, queries=None):
    """Synchronous CUDA driver launch; no CPU fallback. Context owns allocations."""
    cuda = ct.CDLL("libcuda.so.1")
    ptr = ct.c_void_p
    ref = ct.byref

    def call(name, *args):
        rc = getattr(cuda, name)(*args)
        if rc:
            message = ct.c_char_p()
            cuda.cuGetErrorString(rc, ref(message))
            raise RuntimeError(f"{name}: {rc} {message.value!r}")

    call("cuInit", 0)
    context, module, fn = ptr(), ptr(), ptr()
    call("cuCtxCreate_v2", ref(context), 0, 0)
    try:
        call("cuModuleLoadData", ref(module), PTX.read_bytes())
        call("cuModuleGetFunction", ref(fn), module, b"radius")
        x = np.ascontiguousarray(rows, dtype=np.float32)
        q = x if queries is None else np.ascontiguousarray(queries, dtype=np.float32)
        y = np.empty(len(q), dtype=np.float32)
        src, dst, query = ct.c_uint64(), ct.c_uint64(), ct.c_uint64()
        call("cuMemAlloc_v2", ref(src), ct.c_size_t(x.nbytes))
        call("cuMemAlloc_v2", ref(dst), ct.c_size_t(y.nbytes))
        call("cuMemcpyHtoD_v2", src, ptr(x.ctypes.data), ct.c_size_t(x.nbytes))
        if q is x:
            query = src
        else:
            call("cuMemAlloc_v2", ref(query), ct.c_size_t(q.nbytes))
            call("cuMemcpyHtoD_v2", query, ptr(q.ctypes.data), ct.c_size_t(q.nbytes))
        count = ct.c_uint(len(x))
        args = (ptr * 4)(*(ct.addressof(a) for a in (src, query, dst, count)))
        ms = []
        for _ in range(repetitions):
            start = time.perf_counter_ns()
            call("cuLaunchKernel", fn, len(q), 1, 1, 32, 1, 1, 0, None, args, None)
            call("cuCtxSynchronize")
            ms.append((time.perf_counter_ns() - start) / 1e6)
        call("cuMemcpyDtoH_v2", ptr(y.ctypes.data), dst, ct.c_size_t(y.nbytes))
        return y, ms
    finally:
        call("cuCtxDestroy_v2", context)


def predict(train, queries):
    """Return predicted charge radii in fm, preserving the query order."""
    train = np.asarray(train, dtype=float).reshape(-1, 3)
    queries = np.asarray(queries, dtype=float).reshape(-1, 2)
    if not len(queries):
        return np.empty(0)
    z, n, r = train.T
    train_rows = np.column_stack((z, n, r - base(z, n), np.zeros(len(z))))
    query_rows = np.column_stack((queries, np.zeros(len(queries)), -np.ones(len(queries))))
    if not len(train_rows):
        return base(*queries.T)
    offsets, _ = kernel(train_rows, queries=query_rows)
    return base(*queries.T) + offsets


def load(mode):
    if mode == "synthetic":
        rng = np.random.default_rng(1701)
        return [(z, n, base(z, n) + .07*np.sin(z/9) + .02*np.cos(n/7)
                 + rng.normal(0, .007), (z + 3*n) % 5)
                for z in range(10, 85) for n in range(z, z + 20)]
    rows = []
    with (HERE / "dev.csv").open() as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != ["Z", "N", "r_fm", "fold"]:
            raise ValueError("expected Z,N,r_fm,fold")
        for row in reader:
            fold = int(row["fold"])
            if fold < -1:
                raise ValueError("invalid fold")
            if fold >= 0:
                rows.append((int(row["Z"]), int(row["N"]), float(row["r_fm"]), fold))
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("synthetic", "dev"))
    mode = parser.parse_args().mode
    rows = load(mode)
    z, n, r, fold = np.array(rows).T
    if len(set(fold)) < 2 or not np.isfinite(r).all():
        raise ValueError("need multiple folds with finite radii")
    if len(set(zip(z, n))) != len(r) or min(r) <= 0:
        raise ValueError("invalid training rows")
    start = time.perf_counter_ns()
    baseline = base(z, n)
    baseline_ms = (time.perf_counter_ns() - start) / 1e6
    start = time.perf_counter_ns()
    offsets, ms = kernel(np.column_stack((z, n, r - baseline, fold)), 21)
    wall_ms = (time.perf_counter_ns() - start) / 1e6
    start = time.perf_counter_ns()
    train_rows = np.column_stack((z, n, r - base(z, n), np.zeros(len(z))))
    fit_ms = (time.perf_counter_ns() - start) / 1e6
    gz, gn = np.indices((118, 185)).reshape(2, -1)
    gz += 1
    grid = np.column_stack((gz, gn, np.zeros(len(gz)), -np.ones(len(gz))))
    start = time.perf_counter_ns()
    grid_offsets, grid_launch = kernel(train_rows, queries=grid)
    grid_result = base(gz, gn) + grid_offsets
    grid_ms = (time.perf_counter_ns() - start) / 1e6
    assert np.isfinite(grid_result).all()
    # Independent scalar-row checks against the kernel's fold exclusion and weights.
    for i in np.linspace(0, len(z)-1, min(9, len(z)), dtype=int):
        weights = np.exp(-.5 * (((z-z[i])/2)**2 + ((n-n[i])/4)**2)) * (fold != fold[i])
        reference = np.sum(weights * (r-baseline)) / (.1 + weights.sum())
        np.testing.assert_allclose(offsets[i], reference, atol=1e-6)
    def metrics(pred, mask=slice(None)):
        e = (pred - r)[mask]
        return {"rmse_fm": np.sqrt(np.mean(e**2)), "mae_fm": np.mean(abs(e))}
    gpu = subprocess.check_output(["nvidia-smi", "--id=0",
          "--query-gpu=name,uuid,driver_version", "--format=csv,noheader"], text=True).strip()
    receipt = dict(data=mode, rows=len(r), folds={int(k): int(sum(fold==k)) for k in set(fold)},
                   used_rows_sha256=hashlib.sha256(np.asarray(rows, dtype="<f8").tobytes()).hexdigest(),
                   host=socket.gethostname(), system=platform.platform(), gpu=gpu,
                   backend="CUDA driver PTX sm_61; fp32; one warp/query",
                   baseline="sqrt(3/5)*1.2*(Z+N)^(1/3) fm", baseline_scores=metrics(baseline),
                   per_fold={int(k): {"baseline": metrics(baseline, fold==k),
                       "residual": metrics(baseline+offsets, fold==k)} for k in set(fold)},
                   fit_ms=fit_ms, grid_rows=len(gz), grid_inference_wall_ms=grid_ms,
                   grid_launch_sync_ms=grid_launch[0],
                   residual_scores=metrics(baseline + offsets), baseline_ms=baseline_ms,
                   launches=len(ms), warm_launch_sync_median_ms=statistics.median(ms[1:]),
                   all_launches_setup_transfer_teardown_ms=wall_ms,
                   reference_checks=min(len(z), 9))
    print(json.dumps(receipt, indent=2, sort_keys=True))
    (HERE / f"tosh_{mode}.json").write_text(json.dumps(receipt, indent=2, sort_keys=True)+"\n")


if __name__ == "__main__":
    main()
