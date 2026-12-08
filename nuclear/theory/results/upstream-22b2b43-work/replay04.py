#!/usr/bin/env python3
"""Run upstream M04 main() at 22b2b43, either unmodified (py) or with our m04core C kernels installed (c).

The author's trefoil_04_Output.txt was committed upstream (230f2e0, 04:17Z) *before* both M04 code commits
(3eb88d1, 8f9b0ba), and it reproduces our 03af72a run, so it is not a reference for this code. The py run is.
Usage: python3 replay04.py py|c OUT.txt   (from the repo root)
"""
import contextlib
import hashlib
import io
import json
import os
import resource
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "proto/m04core.ilk"))
import m04core  # noqa: E402


def main(mode, out_path):
    m04 = m04core.load_upstream(pin="22b2b43")
    if mode == "c":
        kernels = m04core.Kernels(m04)
        m04core.install(m04, kernels)
    buf = io.StringIO()
    t0, c0 = time.perf_counter(), time.process_time()
    with contextlib.redirect_stdout(buf):
        m04.main()
    wall, cpu = time.perf_counter() - t0, time.process_time() - c0
    Path(out_path).write_text(buf.getvalue())
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1024 ** 2 if sys.platform == "darwin" else 1024)
    rec = dict(mode=mode, m04_sha256=hashlib.sha256(m04core.upstream_path("22b2b43").read_bytes()).hexdigest(),
               binding_sha256=hashlib.sha256(Path(m04core.__file__).read_bytes()).hexdigest(),
               wall_s=wall, cpu_s=cpu, peak_rss_mib=rss, load=os.getloadavg(), host=os.uname().nodename,
               env={k: os.environ.get(k) for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
                                                   "VECLIB_MAXIMUM_THREADS", "M04CORE_THREADS")})
    Path(out_path).with_suffix(".json").write_text(json.dumps(rec, indent=1))
    print(buf.getvalue())
    print(f"== {mode}: wall {wall:.1f} s, cpu {cpu:.1f} s, peak {rss:.0f} MiB")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
