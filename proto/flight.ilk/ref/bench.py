#!/usr/bin/env python3
"""bench: the machine-code encoder against React's own (Node), on the same values. Run on the machine measured
(renegade, cake), never on gold:

    python3 bench.py [--node PATH] [--run "qemu-aarch64-static"] [--seconds S] [--only NAME,...] [--out FILE]

The corpus (`corpus()`, deterministic): realistic trees and adversarial ones. For each value:
  react   React's encoder (react/bench.mjs: renderToPipeableStream until the stream ends, production), timed in Node
  a64     the encode cell (the program's op 5: `reps` encodes timed inside with CLOCK_MONOTONIC, no I/O in the loop)
Both encode the same value (React from the JS value readArena builds once; the cell from the arena) and must write
the same bytes (checked once per value). Reported: values/s, output MB/s, the speedup, the RSS high-water marks, and
what writeArena (JS) costs to build the arena from the JS value, the price a JavaScript host pays before the cell runs.
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import platform
import random
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cells  # noqa: E402
import flight_ref as F  # noqa: E402


def words(r, n, alphabet="abcdefghijklmnopqrstuvwxyz"):
    return " ".join("".join(r.choice(alphabet) for _ in range(r.randint(2, 9))) for _ in range(n))


def corpus():
    r = random.Random(20261211)
    out = {}
    # realistic: a product listing page's props (the shape of a typical RSC payload)
    items = []
    for i in range(500):
        items.append({"id": i + 1000, "slug": f"item-{i}", "name": words(r, r.randint(2, 5)).title(),
                      "price": round(r.uniform(1, 500), 2), "currency": "USD", "inStock": r.random() < 0.8,
                      "rating": round(r.uniform(1, 5), 1), "reviews": r.randint(0, 5000),
                      "tags": [words(r, 1) for _ in range(r.randint(1, 4))],
                      "description": words(r, r.randint(10, 40)) + ". — “quoted” café",
                      "image": {"src": f"/img/{i}.jpg", "width": 640, "height": 480, "alt": words(r, 3)},
                      "discount": None if r.random() < 0.7 else round(r.random() * 0.5, 2)})
    out["listing (500 products)"] = {"page": 1, "total": 12345, "items": items, "filters": {"sort": "$price"}}
    # realistic: a comment thread, nested
    def thread(d):
        return {"author": words(r, 2), "body": words(r, r.randint(5, 60)) + "\n" + words(r, r.randint(0, 20)),
                "likes": r.randint(0, 999), "replies": [thread(d + 1) for _ in range(r.randint(0, 3 if d < 5 else 0))]}
    out["comment thread (nested)"] = [thread(0) for _ in range(40)]
    # adversarial
    deep = None
    for _ in range(63):
        deep = [deep, 1]
    out["deep (100 chains x 64 levels)"] = [deep] * 100
    out["wide (100 000 small ints)"] = list(range(100000))
    out["numbers (50 000 random doubles)"] = [struct_double(r) for _ in range(50000)]
    out["escapes (1000 x 500 chars, half escaped)"] = [
        "".join(r.choice('"\\\n\t\x01ab<>/$') for _ in range(500)) for _ in range(1000)]
    out["text rows (100 x 10 KB)"] = [words(r, 1700)[:10240] for _ in range(100)]
    out["unicode (1000 x 300 CJK/emoji)"] = ["".join(r.choice("中文日本안녕\U0001F600é") for _ in range(300))
                                             for _ in range(1000)]
    out["small props (one element's)"] = {"className": "card", "title": "Hello", "count": 3, "open": False}
    return out


def struct_double(r):
    import struct
    while True:
        b = r.getrandbits(64)
        x = struct.unpack("<d", struct.pack("<Q", b))[0]
        if x == x and abs(x) != float("inf"):
            return F.Num(b)


def vmhwm(pid):
    try:
        for line in open(f"/proc/{pid}/status"):
            if line.startswith("VmHWM:"):
                return int(line.split()[1]) * 1024
    except OSError:
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--node", default="node")
    ap.add_argument("--run", default="")
    ap.add_argument("--bin", help="another build of the program (an A/B variant)")
    ap.add_argument("--no-react", action="store_true", help="the cell only (an A/B variant); React's columns are left out")
    ap.add_argument("--seconds", type=float, default=2.0)
    ap.add_argument("--only")
    ap.add_argument("--out")
    a = ap.parse_args()
    cases = corpus()
    if a.only:
        cases = {k: v for k, v in cases.items() if any(o in k for o in a.only.split(","))}
    arenas = {k: F.arena(v) for k, v in cases.items()}
    # React
    lines = "".join(json.dumps({"name": k, "arena": base64.b64encode(x).decode(), "seconds": a.seconds}) + "\n"
                    for k, x in arenas.items())
    env = dict(os.environ, NODE_ENV="production")
    if a.no_react:
        react = {k: None for k in arenas}
    else:
        pr = subprocess.run([a.node, "--conditions=react-server", "bench.mjs"], input=lines.encode(), cwd=HERE / "react",
                            env=env, capture_output=True)
        if pr.returncode:
            sys.stderr.write(pr.stderr.decode())
            return 1
        react = {d["name"]: d for d in map(json.loads, pr.stdout.decode().split("\n")[:-1])}
    # the cell
    p = cells.Prog(a.run, a.bin)
    rows = []
    for k, x in arenas.items():
        st, out = p.encode(x)
        assert st == 0 and out == F.encode(x), k
        ns1, _, _ = p.bench(x, 1)
        reps = max(3, int(a.seconds * 1e9 / max(ns1, 1)))
        ns, st, _ = p.bench(x, reps)
        rx = react[k]
        if rx is None:
            row = {"name": k, "out_bytes": len(out), "a64_values_s": reps / ns * 1e9, "a64_MB_s": len(out) * reps / ns * 1e3}
            rows.append(row)
            print(f"{k:42s} out {len(out):>9} B  a64 {row['a64_MB_s']:9.1f} MB/s {row['a64_values_s']:11.1f}/s", flush=True)
            continue
        wa = base64.b64decode(rx["written_arena"])
        assert F.validate(wa) is None and F.encode(wa) == out, ("writeArena", k)
        assert rx["bytes"] == len(out), (k, rx["bytes"], len(out))
        row = {"name": k, "arena_bytes": len(x), "out_bytes": len(out),
               "a64_values_s": reps / ns * 1e9, "a64_MB_s": len(out) * reps / ns * 1e3,
               "react_values_s": rx["reps"] / rx["ns"] * 1e9, "react_MB_s": len(out) * rx["reps"] / rx["ns"] * 1e3,
               "write_arena_us": rx["write_arena_ns"] / 1e3, "react_rss_hwm": rx["rss_hwm"]}
        row["speedup"] = row["a64_values_s"] / row["react_values_s"]
        rows.append(row)
        print(f"{k:42s} out {len(out):>9} B  a64 {row['a64_MB_s']:9.1f} MB/s {row['a64_values_s']:11.1f}/s  "
              f"react {row['react_MB_s']:7.2f} MB/s {row['react_values_s']:9.1f}/s  x{row['speedup']:7.1f}  "
              f"writeArena {row['write_arena_us']:9.1f} us", flush=True)
    a64_rss = vmhwm(p.p.pid)
    p.close()
    res = {"date": time.strftime("%Y-%m-%d %H:%M:%S %z"), "host": platform.node(), "machine": platform.machine(),
           "run": a.run, "node": None if a.no_react else subprocess.run([a.node, "--version"], capture_output=True, text=True).stdout.strip(),
           "seconds_per_case": a.seconds, "a64_rss_hwm": a64_rss, "rows": rows}
    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
    print("a64 program RSS high-water mark:", a64_rss)
    return 0


if __name__ == "__main__":
    sys.exit(main())
