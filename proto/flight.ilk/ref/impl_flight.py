#!/usr/bin/env python3
"""impl_flight: conform's --impl adapter for the machine-code encoder. Reads base64 arenas, one per line, on stdin;
runs each through the program's encode op (bin/linux-aarch64/flight, under $FLIGHT_RUN, e.g. qemu-aarch64-static);
writes each output in base64, one per line (an empty line when the cell refused the arena)."""
import base64
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cells  # noqa: E402

p = cells.Prog(os.environ.get("FLIGHT_RUN", ""))
out = []
for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    st, b = p.encode(base64.b64decode(line))
    out.append(base64.b64encode(b).decode() if st == 0 else "")
    if len(out) >= 4096:
        sys.stdout.write("\n".join(out) + "\n")
        out = []
if out:
    sys.stdout.write("\n".join(out) + "\n")
p.close()
