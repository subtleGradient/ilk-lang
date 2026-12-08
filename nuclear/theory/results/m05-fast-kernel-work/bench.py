#!/usr/bin/env python3
"""m05core speed receipt and converged runs. Ours; the physics evaluated is Binyamin's M05 at 03af72a.

  bench.py speed OUT.json [--grids 32,48] [--cores ...]   Python vs C (1 thread, all CPUs), one process per run
  bench.py converged OUT.json [--grids 40,48]             all nine cores with the C kernel: printed winners and
                                                          the audit's variational winners
  bench.py one KIND CORE N                                one measured run (KIND: py | c1 | call); prints JSON

OUT.json is rewritten after every run and finished runs are skipped on a restart.
"""
import argparse
import json
import math
import os
import platform
import resource
import socket
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "proto/m05core.ilk"))
sys.dont_write_bytecode = True
import m05core  # noqa: E402

# audit section 3 (nuclear/theory/results/m05-final-audit.md): label -> (N_alpha, architecture index, scale fm)
VARIATIONAL = {"16O": (4, 0, 1.60), "20Ne": (5, 1, 1.45), "24Mg": (6, 0, 1.90), "28Si": (7, 2, 2.10),
               "32S": (8, 0, 1.90), "36Ar": (9, 0, 1.78), "40Ca": (10, 0, 2.07), "52Fe": (13, 0, 2.20),
               "56Ni": (14, 1, 2.38)}


def load():
    try:
        return [round(x, 1) for x in os.getloadavg()]
    except OSError:
        return None


def observables(m05, cfg, n, hc3, hl, r2):
    sig_m = 0.5 * (cfg[11] + cfg[12])
    lam = (1.0 - m05.ETA_CAV_PKT * (sig_m / (1.0 + sig_m))) ** (-0.5)
    return {"E_C3": hc3 / n, "E_LOCV4": hl / n, "r_E": math.sqrt(r2 / n + lam * (m05.R2_EP + m05.RE2_N))}


def one(kind, core, n, which="printed"):
    """kind: py (upstream), c1 (C, one thread), call (C, one thread per online CPU)."""
    m05, eng, ie = m05core.setup()
    na, arch, sc = (m05core.CORES if which == "printed" else VARIATIONAL)[core]
    label, builder = m05.candidate_architectures(na)[arch]
    cfg = m05.prep_su4_cfg(eng, builder(sc))
    rm, w0 = m05.euler_grid_o3(n, n, n)
    kernel = None if kind == "py" else m05core.Kernel(nthreads=1 if kind == "c1" else 0)
    before = load()
    u0 = resource.getrusage(resource.RUSAGE_SELF)
    t0 = time.perf_counter()
    if kind == "py":
        nn, hc3, hl, rr, nrep = m05.su4_proj_alphasq(eng, ie, cfg, cfg, rm, w0)
        stats = {"representatives": int(nrep)}
    else:
        (nn, hc3, hl, rr), st = kernel.run(m05, eng, ie, cfg, cfg, rm, w0)
        stats = dict(zip(m05core.STAT_NAMES, st))
        stats["symbol"] = kernel.symbol
    wall = time.perf_counter() - t0
    u1 = resource.getrusage(resource.RUSAGE_SELF)
    peak = u1.ru_maxrss / (1024.0 ** 2 if sys.platform == "darwin" else 1024.0)
    return {"kind": kind, "core": core, "set": which, "na": na, "arch": label, "scale_fm": sc, "N": n,
            "wall_s": wall, "cpu_s": (u1.ru_utime + u1.ru_stime) - (u0.ru_utime + u0.ru_stime),
            "peak_rss_MiB": round(peak, 1), "load_before": before, "load_after": load(), "stats": stats,
            "acc": [float(nn), float(hc3), float(hl), float(rr)],
            **observables(m05, cfg, float(nn), float(hc3), float(hl), float(rr))}


def env():
    import numpy
    import scipy
    cc = subprocess.run([os.environ.get("CC", "cc"), "--version"], capture_output=True, text=True).stdout
    return {"host": socket.gethostname(), "platform": platform.platform(), "machine": platform.machine(),
            "cpus": os.cpu_count(), "python": platform.python_version(), "numpy": numpy.__version__,
            "scipy": scipy.__version__, "cc": cc.splitlines()[0], "upstream": "03af72a",
            "thread_env": {k: v for k, v in os.environ.items() if k.endswith("_NUM_THREADS")},
            "started_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}


def child(kind, core, n, which):
    p = subprocess.run([sys.executable, __file__, "one", kind, core, str(n), "--set", which],
                       capture_output=True, text=True)
    if p.returncode:
        return {"kind": kind, "core": core, "set": which, "N": n, "error": p.stderr[-2000:]}
    return json.loads(p.stdout.splitlines()[-1])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["speed", "converged", "one"])
    ap.add_argument("args", nargs="+")
    ap.add_argument("--grids")
    ap.add_argument("--cores", default=",".join(m05core.CORES))
    ap.add_argument("--kinds", default="call,c1,py")
    ap.add_argument("--set", default="printed")
    a = ap.parse_args()
    if a.mode == "one":
        kind, core, n = a.args
        print(json.dumps(one(kind, core, int(n), a.set)))
        return
    out = Path(a.args[0])
    data = json.loads(out.read_text()) if out.exists() else {"env": env(), "runs": []}
    done = {(r["kind"], r["core"], r["set"], r["N"]) for r in data["runs"] if "error" not in r}
    cores = a.cores.split(",")
    if a.mode == "speed":
        grids = [int(x) for x in (a.grids or "32,48").split(",")]
        # all C runs first, then Python, so the quick half exists even if the slow half is cut off
        jobs = [(k, c, n, "printed") for k in a.kinds.split(",") for n in grids for c in cores]
    else:
        grids = [int(x) for x in (a.grids or "40,48").split(",")]
        jobs = [("call", c, n, s) for s in ("printed", "variational") for n in grids for c in cores]
    t0 = time.time()
    for kind, core, n, which in jobs:
        if (kind, core, which, n) in done:
            continue
        r = child(kind, core, n, which)
        data["runs"] = [x for x in data["runs"] if (x["kind"], x["core"], x["set"], x["N"]) != (kind, core, which, n)]
        data["runs"].append(r)
        out.write_text(json.dumps(data, indent=1) + "\n")
        print(f"{kind:5s} {core:5s} {which:11s} N={n}: " +
              (r["error"][-300:] if "error" in r else
               f"{r['wall_s']:9.2f} s wall {r['cpu_s']:9.2f} s cpu {r['peak_rss_MiB']:7.0f} MiB  "
               f"E_LOCV4 {r['E_LOCV4']:.3f}  load {r['load_before']}"), flush=True)
    print(f"total {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
