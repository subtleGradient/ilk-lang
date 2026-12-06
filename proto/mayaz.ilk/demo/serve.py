#!/usr/bin/env python3
# demo: a local worker that keeps the model loaded between calls. ARGS: [start|status|preload|unload|stop] [--engine E] [--idle S|--keep]
"""serve: one persistent local worker per engine, so separate `bin/mayaz decide` calls reuse one loaded model.

    bin/mayaz serve [start] [--engine E] [--idle SECONDS | --keep]   run the worker (foreground; add & to background)
    bin/mayaz serve status [--engine E]     loaded?, handle, loads/unloads/evictions, preload cost, RSS
    bin/mayaz serve preload [--engine E]    load now (after an unload or eviction)
    bin/mayaz serve unload [--engine E]     release the model now; the worker stays, the next call reloads
    bin/mayaz serve stop [--engine E]       shut the worker down

The worker listens on a Unix socket ($MAYAZ_WORKER, else $XDG_RUNTIME_DIR/mayaz-ilk/ENGINE.sock; mode 0600).
`bin/mayaz decide` uses it when one is running for the same engine, platform folder and weights (it says
"via worker"); otherwise, or with --no-worker, it loads its own model as before. --idle unloads the model after
SECONDS without calls (default $MAYAZ_IDLE, else 600); --keep keeps it until unload, stop, or exit. A call after an
unload or eviction reloads; a change to the weights file reloads instead of reusing stale state.
"""
import os
import sys

if "MAYAZ_BIN" not in os.environ:       # not started by bin/mayaz: let it pick the binaries and the Python
    runner = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bin", "mayaz")
    os.execv(runner, [runner, "serve", *sys.argv[1:]])

import argparse
import json
from pathlib import Path

sys.path.insert(0, str(Path(os.environ["MAYAZ_PKG"]).parent))
import mayaz_resident as resident  # noqa: E402

ap = argparse.ArgumentParser(prog="serve", description=__doc__.split("\n")[0],
                             formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__.split("\n", 1)[1])
ap.add_argument("cmd", nargs="?", default="start", choices=["start", "status", "preload", "unload", "stop"])
ap.add_argument("--engine", choices=["cpu", "gpu", "auto", "npu"])
ap.add_argument("--idle", type=float, help="seconds without calls before the model is unloaded")
ap.add_argument("--keep", action="store_true", help="keep the model loaded until unload or stop")
ap.add_argument("--socket", help="the socket path (default: see above)")
a = ap.parse_args()
gpu, npu = os.environ.get("MAYAZ_GPU"), os.environ.get("MAYAZ_NPU")
engine = a.engine or ("auto" if gpu else "cpu")
if engine != "cpu" and not {"gpu": gpu, "auto": gpu, "npu": npu}[engine]:
    ap.error(f"no usable {'NPU' if engine == 'npu' else 'GPU'} tier on this machine, so no {engine} engine")
path = Path(a.socket) if a.socket else resident.socket_path(engine)

if a.cmd == "start":
    idle = None if a.keep else (a.idle if a.idle is not None else "env")
    resident.serve(engine, path, idle=idle, log=lambda s: print(f"serve: {s}", flush=True))
    sys.exit(0)

c = resident.connect(engine, path)
if c is None:
    sys.exit(f"serve: no worker for {engine} with these weights and platform at {path}")
try:
    print(json.dumps(getattr(c, {"status": "stats", "stop": "shutdown"}.get(a.cmd, a.cmd))(), indent=1))
finally:
    c.close()
