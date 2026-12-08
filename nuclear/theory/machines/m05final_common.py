"""Shared helpers for the M05-final audit (ours, not Binyamin's).

Loads the vendored upstream Module 05 at 03af72a *unmodified* (sha256 checked) and
reports host, wall time and peak RSS. Nothing here edits upstream code; wrappers
that record calls are installed on the imported module object only.
"""

import hashlib
import importlib.util
import os
import platform
import resource
import socket
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
def _pinned(name):
    """03af72a file `name` via nuclear/theory/machines/upstream_pin.py (vendored copy if it is the pin, else the
    pinned copy). repos/ moved to 22b2b43 on 2026-12-08."""
    import importlib.util as _u
    spec = _u.spec_from_file_location("upstream_pin", os.path.join(ROOT, "nuclear", "theory", "machines",
                                                                   "upstream_pin.py"))
    mod = _u.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return str(mod.path(name))


M05_PATH = _pinned("trefoil_05_supernucleon_periodic_ladder.py")
OUT_PATH = _pinned("trefoil_05_Output.txt")
PIN = "03af72a"
SHA256 = "f49585c12193a5d1c3b29949edcc0bf976c6e8d425407f8e97ee23587b0b94ff"


def load_m05(check=True):
    with open(M05_PATH, "rb") as fh:
        h = hashlib.sha256(fh.read()).hexdigest()
    if check and h != SHA256:
        raise SystemExit(f"M05 sha256 {h} != pinned {SHA256} ({PIN})")
    spec = importlib.util.spec_from_file_location("m05", M05_PATH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def peak_rss_mib(children=False):
    who = resource.RUSAGE_CHILDREN if children else resource.RUSAGE_SELF
    v = resource.getrusage(who).ru_maxrss
    return v / (1024.0 ** 2) if sys.platform == "darwin" else v / 1024.0


def env_info():
    import numpy as np
    import scipy
    return {"pin": PIN, "sha256": SHA256, "host": socket.gethostname(),
            "platform": platform.platform(), "python": platform.python_version(),
            "numpy": np.__version__, "scipy": scipy.__version__,
            "cpu_count": os.cpu_count(), "time_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
