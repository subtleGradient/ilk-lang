#!/usr/bin/env python3
"""Tables and bit-identity from speed.sh's output directory:  speed_table.py DIR"""
import json
import sys
from pathlib import Path

D = Path(sys.argv[1])
arms = sorted(p for p in D.iterdir() if p.is_dir())
rows = {}
accs = {}
for p in arms:
    arm, rep = p.name.rsplit("-", 1)
    f = p / "m05.json"
    if f.exists():
        runs = json.loads(f.read_text())["runs"]
        assert all("error" not in r for r in runs) and len(runs) == 18, p
        for kind in ("call", "c1"):
            rs = [r for r in runs if r["kind"] == kind]
            rows.setdefault((f"M05 N=48, nine cores, {'all CPUs' if kind == 'call' else '1 thread'}", arm), []).append(
                (sum(r["wall_s"] for r in rs), sum(r["cpu_s"] for r in rs), max(r["peak_rss_MiB"] for r in rs),
                 max(r["load_before"][0] for r in rs)))
        for r in runs:
            accs.setdefault((r["core"], r["N"]), set()).add(tuple(float(x).hex() for x in r["acc"]))
    for name, label in (("c", "all CPUs"), ("c-1t", "1 thread")):
        f = p / "m04" / f"{name}.json"
        if f.exists():
            j = json.loads(f.read_text())
            rows.setdefault((f"M04 full main(), {label}", arm), []).append(j)

print("| run | code | wall s, each repetition | CPU s | peak RSS MiB | load before |")
print("|---|---|---|---|---|---|")
for (what, arm), got in sorted(rows.items()):
    if isinstance(got[0], tuple):
        walls, cpus, rss, load = zip(*got)
    else:
        walls, cpus, rss = ([g[k] for g in got] for k in ("wall_s", "cpu_s", "peak_rss_mib"))
        load = [g["load_before"][0] if isinstance(g["load_before"], list) else g["load_before"] for g in got]
    print(f"| {what} | {arm} | {', '.join(f'{w:.1f}' for w in walls)} | {', '.join(f'{c:.0f}' for c in cpus)} | "
          f"{max(rss):.0f} | {', '.join(f'{x:.0f}' for x in load)} |")
print()
print(f"M05 N=48: {len(accs)} cores, every run of both codes and both thread counts bit-identical: "
      f"{all(len(v) == 1 for v in accs.values())}")
