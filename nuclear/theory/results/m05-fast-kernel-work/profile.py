#!/usr/bin/env python3
"""Line-level wall time of the upstream su4_proj_alphasq (unmodified; sys.settrace line events)."""
import linecache
import sys
import time
from collections import defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "proto/m05core.ilk"))
import m05core  # noqa: E402

m05, eng, ie = m05core.setup()
code = m05.su4_proj_alphasq.__code__
for label in sys.argv[1:] or ["16O@16", "28Si@6", "40Ca@6", "56Ni@6"]:
    cu, cv, rm, w0 = m05core.case(label)
    spent, last = defaultdict(float), [None, 0.0]

    def local(frame, event, arg):
        now = time.perf_counter()
        if last[0] is not None:
            spent[last[0]] += now - last[1]
        last[0] = None if event == "return" else frame.f_lineno
        last[1] = time.perf_counter()
        return local

    def trace(frame, event, arg):
        return local if frame.f_code is code else None

    t = time.perf_counter()
    sys.settrace(trace)
    out = m05.su4_proj_alphasq(eng, ie, cu, cv, rm, w0)
    sys.settrace(None)
    wall = time.perf_counter() - t
    print(f"\n== {label}: {wall:.2f} s, {out[4]} representatives")
    for line, s in sorted(spent.items(), key=lambda kv: -kv[1])[:8]:
        print(f"  {100 * s / wall:5.1f}%  L{line}: {linecache.getline(code.co_filename, line).strip()[:90]}")
