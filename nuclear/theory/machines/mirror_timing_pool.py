"""Run P concurrent mirror_timing.py workers and measure aggregate tile throughput.

Each worker is a separate process pinned to T BLAS threads (env vars set before NumPy
loads). Aggregate seconds per tile = pool wall time over the timed window divided by
the number of timed tiles across all workers. Warm-up and setup are excluded by using
each worker's own per-tile timings; the pool wall time is reported alongside.
Timing only; no Hill-Wheeler solve and no binding energies.
"""

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, required=True)
    ap.add_argument("--threads", type=int, default=1)
    ap.add_argument("--pairs", type=int, default=6)
    ap.add_argument("--tiles-per-pair", type=int, default=1)
    ap.add_argument("--nuclei", nargs="+", default=["13C", "13N"])
    ap.add_argument("--out", required=True)
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    env = dict(os.environ)
    for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
        env[k] = str(a.threads)
    outdir = Path(a.out).with_suffix("")
    outdir.mkdir(parents=True, exist_ok=True)
    load0 = os.getloadavg()
    t0 = time.time()
    procs = []
    for w in range(a.workers):
        wo = outdir / f"w{w}.json"
        cmd = [sys.executable, str(HERE / "mirror_timing.py"), "--out", str(wo),
               "--pairs", str(a.pairs), "--tiles-per-pair", str(a.tiles_per_pair),
               "--nuclei", *a.nuclei, "--tag", f"{a.tag}-w{w}"]
        procs.append((wo, subprocess.Popen(cmd, env=env, stdout=subprocess.DEVNULL)))
    rcs = [p.wait() for _, p in procs]
    wall = time.time() - t0
    load1 = os.getloadavg()
    ws = [json.loads(wo.read_text()) for wo, _ in procs if wo.exists()]
    tiles, tile_s, rss = 0, [], []
    windows = []
    for w in ws:
        rss.append(w["peak_rss_mib"])
        t_sum = 0.0
        for r in w["nuclei"].values():
            for d in r["diag"] + r["off"]:
                tiles += 1
                tile_s.append(d["s"])
                t_sum += d["s"]
        windows.append(t_sum)
    mean_tile = sum(tile_s) / len(tile_s) if tile_s else None
    out = {
        "tool": "nuclear/theory/machines/mirror_timing_pool.py", "tag": a.tag,
        "workers": a.workers, "threads_per_worker": a.threads, "exit_codes": rcs,
        "host": ws[0]["host"] if ws else None, "loadavg_start": load0, "loadavg_end": load1,
        "pool_wall_s": wall, "timed_tiles": tiles,
        "mean_worker_tile_s": mean_tile,
        "min_worker_tile_s": min(tile_s) if tile_s else None,
        "max_worker_tile_s": max(tile_s) if tile_s else None,
        "aggregate_s_per_tile": (mean_tile / a.workers) if mean_tile else None,
        "worker_peak_rss_mib": rss, "sum_peak_rss_mib": sum(rss),
        "worker_timed_window_s": windows,
    }
    Path(a.out).write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
