#!/usr/bin/env python3
# demo: a local worker that keeps the weights loaded between completions. ARGS: [start|status|preload|unload|stop] [--engine E] [--idle S|--keep]
"""serve: one persistent local worker per engine, so separate `bin/dllm complete` calls reuse one loaded model
(2.4 GB of fp32 weights: loading them is most of a short completion's time).

    bin/dllm serve [start] [--engine E] [--idle SECONDS | --keep]   run the worker (foreground; add & to background)
    bin/dllm serve status [--engine E]     loaded?, tier, loads/unloads/evictions, preload cost, RSS
    bin/dllm serve preload [--engine E]    load now (after an unload or eviction)
    bin/dllm serve unload [--engine E]     release the weights now; the worker stays, the next call reloads
    bin/dllm serve stop [--engine E]       shut the worker down

The worker listens on a Unix socket ($DLLM_WORKER, else $XDG_RUNTIME_DIR/dllm-ilk/ENGINE.sock; mode 0600).
`bin/dllm complete` uses it when one is running for the same engine, platform folder and weights (it says
"via worker"); otherwise, or with --no-worker, it loads its own. --idle unloads after SECONDS without calls (default
$DLLM_IDLE, else 600); --keep keeps the weights until unload, stop, or exit. One model per host: gold has 16 GB.
"""
import os
import sys

if "DLLM_BIN" not in os.environ and "oracle" not in sys.argv:
    runner = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bin", "dllm")
    os.execv(runner, [runner, "serve", *sys.argv[1:]])

import argparse  # noqa: E402
import json  # noqa: E402
from pathlib import Path  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "dllm"))
import dllm_resident as resident  # noqa: E402

ap = argparse.ArgumentParser(prog="serve", description=__doc__.split("\n")[0],
                             formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__.split("\n", 1)[1])
ap.add_argument("cmd", nargs="?", default="start", choices=["start", "status", "preload", "unload", "stop"])
usable = os.environ.get("DLLM_ENGINES", "").split()
ap.add_argument("--engine", choices=[e for e in usable if not e.startswith("generate")] + ["oracle"])
ap.add_argument("--idle", type=float, help="seconds without calls before the weights are unloaded")
ap.add_argument("--keep", action="store_true", help="keep the weights loaded until unload or stop")
ap.add_argument("--socket", help="the socket path (default: see above)")
a = ap.parse_args()
engine = a.engine or next((e for e in ("auto", "cpu") if e in usable), "oracle")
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
