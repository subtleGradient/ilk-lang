#!/usr/bin/env python3
"""Replay upstream M05 at 22b2b43 with our m05core C kernel installed for su4_proj_alphasq; diff the printout
against the author's trefoil_05_Output.txt at 22b2b43.

The pinned binding (proto/m05core.ilk/m05core.py) sha-checks M05 against 03af72a in setup(); we bypass that by
loading the current vendored file ourselves and only calling m05core.Kernel / m05core.install, which don't check.
Usage: python3 replay05.py OUT.txt   (from the repo root; writes the printout and a JSON receipt beside it)
"""
import contextlib
import difflib
import hashlib
import importlib.util
import io
import json
import os
import re
import resource
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
M05 = ROOT / "repos/asymmetric-tensor/Nuclear Geometry/trefoil_05_supernucleon_periodic_ladder.py"
REF = ROOT / "repos/asymmetric-tensor/Nuclear Geometry/trefoil_05_Output.txt"
sys.path.insert(0, str(ROOT / "proto/m05core.ilk"))
import m05core  # noqa: E402


def norm(text):
    """The author's capture at 22b2b43 is hard-wrapped at 68 columns and starts with 'Loading scipy…'.
    Unwrap is impossible in general, so wrap ours the same way; drop timing and blank lines."""
    text = re.sub(r"Elapsed: [0-9.]+ s", "Elapsed: _ s", text)
    text = text.replace("** Process exited - Return Code: 0 **", "")
    out = []
    for line in text.splitlines():
        if line.startswith("Loading scipy"):
            continue
        out += [line[i:i + 68] for i in range(0, max(len(line), 1), 68)]
    return [x.rstrip() for x in out if x.strip()]


def main(out_path):
    spec = importlib.util.spec_from_file_location("m05", M05)
    m05 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m05)
    kernel = m05core.Kernel()
    m05core.install(m05, kernel)
    buf = io.StringIO()
    argv, sys.argv = sys.argv, ["m05"]
    t0, c0 = time.perf_counter(), time.process_time()
    try:
        with contextlib.redirect_stdout(buf):
            m05.main()
    finally:
        sys.argv = argv
    wall, cpu = time.perf_counter() - t0, time.process_time() - c0
    Path(out_path).write_text(buf.getvalue())
    ref = REF.read_text()
    a, b = norm(ref), norm(buf.getvalue())
    # The capture wraps at 68 columns, so long lines split differently if the printing changed; compare also
    # with all whitespace removed (wrap-independent).
    squash = lambda s: re.sub(r"\s+", "", "".join(s))
    diff = list(difflib.unified_diff(a, b, "trefoil_05_Output.txt@22b2b43", "with m05core", lineterm="", n=0))
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1024 ** 2 if sys.platform == "darwin" else 1024)
    rec = dict(m05_sha256=hashlib.sha256(M05.read_bytes()).hexdigest(),
               ref_sha256=hashlib.sha256(REF.read_bytes()).hexdigest(),
               binding_sha256=hashlib.sha256(Path(m05core.__file__).read_bytes()).hexdigest(),
               symbol=kernel.symbol, wall_s=wall, cpu_s=cpu, peak_rss_mib=rss, load=os.getloadavg(),
               host=os.uname().nodename, env={k: os.environ.get(k) for k in (
                   "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "M05CORE_THREADS")},
               identical_wrapped=not diff, identical_squashed=squash(a) == squash(b), diff=diff)
    Path(out_path).with_suffix(".json").write_text(json.dumps(rec, indent=1))
    print("\n".join(diff) or "== no differences from trefoil_05_Output.txt@22b2b43")
    print(f"== wall {wall:.1f} s, cpu {cpu:.1f} s, peak {rss:.0f} MiB, squashed-identical {rec['identical_squashed']}")


if __name__ == "__main__":
    main(sys.argv[1])
