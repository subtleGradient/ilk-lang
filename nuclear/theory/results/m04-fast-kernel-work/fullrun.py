#!/usr/bin/env python3
"""One full run of the upstream M04 main(), as is (py) or with the m04core kernels installed (c).

    fullrun.py py|c OUTDIR

Python's BLAS is limited to one thread (set here, before NumPy loads). In c mode the kernels use one thread per CPU
unless M04CORE_THREADS says otherwise. Writes OUTDIR/NAME.{json,txt,npz}: wall and CPU time, peak RSS, per-function
self time, the printout, and every solve_hw_spectrum input matrix and result (the block matrices of the paper's
nuclei), plus the B(E2) results. NAME = py, c, or c-<threads>t.
"""
import os
import sys

for _v in ("VECLIB_MAXIMUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = os.environ.get("M04_BLAS_THREADS", "1")

import contextlib  # noqa: E402
import io  # noqa: E402
import json  # noqa: E402
import platform  # noqa: E402
import resource  # noqa: E402
import subprocess  # noqa: E402
import time  # noqa: E402
from collections import defaultdict  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "proto/m04core.ilk"))
import m04core  # noqa: E402

TIMED = ("slater_ie_covariant", "delta_t_box_unified", "delta_t_gordon_perp", "r2_ilam_cov", "q2_slater_batch",
         "orb_f_mats", "solve_hw_spectrum", "eval_be2_gcm", "eval_be2_full_k", "run_full_k_cov",
         "batch_euler_states", "det_and_minors", "c3_full_svd", "batch_4center_mw")


def rss_mib():
    v = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return v / (1024.0 ** 2) if sys.platform == "darwin" else v / 1024.0


def cpu_name():
    try:
        if sys.platform == "darwin":
            return subprocess.run(["sysctl", "-n", "machdep.cpu.brand_string"], capture_output=True,
                                  text=True).stdout.strip()
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor()


def main(mode, outdir):
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    m04 = m04core.load_upstream()
    threads = int(os.environ.get("M04CORE_THREADS", "0"))
    name, tier = mode, None
    if mode == "c":
        kernels = m04core.Kernels(m04)
        m04core.install(m04, kernels)
        tier = kernels.tier
        name = f"c-{threads}t" if threads else "c"

    stack, own, calls = [], defaultdict(float), defaultdict(int)

    def wrap(fname, fn):
        def timed(*args, **kw):
            frame = [0.0]
            stack.append(frame)
            t = time.perf_counter()
            try:
                return fn(*args, **kw)
            finally:
                dt = time.perf_counter() - t
                stack.pop()
                if stack:
                    stack[-1][0] += dt
                calls[fname] += 1
                own[fname] += dt - frame[0]
        return timed

    arrays, solves, be2 = {}, [], []
    solve = m04.solve_hw_spectrum

    def record_solve(*args, **kw):
        res = solve(*args, **kw)
        k = len(solves)
        for i, mat in enumerate(args[:5]):
            arrays[f"s{k}m{i}"] = np.array(mat)
        solves.append({"n_p": args[5], "n_n": args[6], "dim": len(args[0]),
                       "state": args[7] if len(args) > 7 else kw.get("state_idx", 0), "result": [float(x) for x in res]})
        return res

    m04.solve_hw_spectrum = record_solve
    for fname in ("eval_be2_gcm", "eval_be2_full_k"):
        def record_be2(*args, _fn=getattr(m04, fname), _name=fname, **kw):
            res = _fn(*args, **kw)
            be2.append({"fn": _name, "result": [float(x) for x in res]})
            return res
        setattr(m04, fname, record_be2)
    for fname in TIMED:
        setattr(m04, fname, wrap(fname, getattr(m04, fname)))
    m04.MultiWidthGCMEngine.prep_config = wrap("prep_config", m04.MultiWidthGCMEngine.prep_config)
    m04.MultiWidthGCMEngine.__init__ = wrap("engine_init", m04.MultiWidthGCMEngine.__init__)

    stages = []
    real_print = print

    def tee(*a, **k):
        if a and str(a[0]).startswith("[Stage"):
            stages.append({"line": str(a[0]), "rss_mib": rss_mib()})
            real_print(*a, f"rss {rss_mib():.0f} MiB", file=sys.stderr, flush=True)
        real_print(*a, **k)

    m04.print = tee
    load0 = os.getloadavg()
    buf = io.StringIO()
    t, c = time.perf_counter(), time.process_time()
    with contextlib.redirect_stdout(buf):
        m04.main()
    wall, cpu = time.perf_counter() - t, time.process_time() - c
    res = {"mode": mode, "tier": tier, "kernel_threads": (threads or os.cpu_count()) if mode == "c" else None,
           "blas_threads": int(os.environ["OMP_NUM_THREADS"]), "host": platform.node(), "cpu": cpu_name(),
           "platform": platform.platform(), "python": platform.python_version(), "numpy": np.__version__,
           "cpus": os.cpu_count(), "load_before": load0, "load_after": os.getloadavg(), "wall_s": wall, "cpu_s": cpu,
           "peak_rss_mib": rss_mib(), "stages": stages, "calls": dict(calls),
           "self_s": dict(sorted(own.items(), key=lambda kv: -kv[1])), "solves": solves, "be2": be2,
           "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    (outdir / f"{name}.txt").write_text(buf.getvalue())
    (outdir / f"{name}.json").write_text(json.dumps(res, indent=1))
    np.savez_compressed(outdir / f"{name}.npz", **arrays)
    real_print(json.dumps({k: res[k] for k in ("mode", "tier", "wall_s", "cpu_s", "peak_rss_mib", "self_s")},
                          indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
