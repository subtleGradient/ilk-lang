"""ilk bud: run every column's \\bud workloads warm, per machine tier, and record medians in the ledger.

A \\bud cell lists workloads separated by "·": integer assignments (`I=96 J=768 K=256`), optionally followed by a
budget `≤ 30 µs` (or ms). A driver workload may end in `×N` (`golden gen256:chat-dfs ×3 ≤ 600000 ms`): time it N
times after one warm-up, instead of 20 + 31 runs, for items that take minutes. Array shapes and the remaining integers come from the column's first `rand` evidence line,
so a workload is just a point in the evidence domain. The driver column lists golden item ids instead.
Timings: one P-core (the caller pins it), 3 warm-up calls, median of 15.
"""
from __future__ import annotations

import ctypes
import json
import re
import statistics
import sys
import platform
import time


def ilk_os_arch():
    return f"{platform.system().lower()}-{platform.machine()}"


def _workloads(text):
    out = []
    for part in [p.strip() for p in text.replace("\n", " ").split("·") if p.strip()]:
        budget = None
        m = re.search(r"≤\s*([\d.]+)\s*(µs|ms)", part)
        if m:
            budget = float(m.group(1)) * (1000.0 if m.group(2) == "ms" else 1.0)
            part = part[: m.start()].strip()
        reps = re.search(r"×\s*(\d+)\s*$", part)
        if reps:
            part = part[: reps.start()].strip()
        out.append((part, dict((k, int(v)) for k, v in re.findall(r"(\w+)=(\d+)", part)), budget,
                    int(reps.group(1)) if reps else None))
    return out


def _args(ilk, c, ints, rng):
    import numpy as np
    ev = next(e for e in ilk.parse_ev(c.cell("ev")) if e["kind"].startswith("rand"))
    env = dict(ilk.law_namespace(c.home))
    dists, derived, picks = {}, [], {}
    for d in ev["domain"]:
        if "∈" in d:
            k, v = d.split("∈")
            items = [x.strip() for x in v.strip().strip("{}").split(",")]
            picks[k.strip()] = items[0] if items[0] not in ("null",) or len(items) == 1 else items[1]
        elif "~" in d:
            k, v = d.split("~")
            fn, a = re.match(r"(\w+)\((.*)\)", v.strip()).groups()
            dists[k.strip()] = ilk.DIST[fn](*[float(x) for x in a.split(",")])
        elif "=" in d:
            k, v = d.split("=", 1)
            derived.append((k.strip(), v.strip()))
    arrays = {p.name for p in c.sig if p.kind not in ("int",)}
    for k, v in picks.items():
        if k not in ints and k not in arrays:
            ints[k] = int(eval(v, {}, env))
    env.update(ints)
    for k, v in derived:
        if k not in ints:
            ints[k] = env[k] = eval(v, {}, env)
    keep, args = [], []
    for p in c.sig:
        if p.kind == "int":
            args.append(ctypes.c_long(int(ints[p.name])))
            continue
        if p.optional and picks.get(p.name, "null").startswith("="):
            src = picks[p.name][1:]
            args.append(args[[q.name for q in c.sig].index(src)])
            continue
        shape = tuple(int(eval(d, {}, env)) for d in p.dims)
        dt = {"f32": np.float32, "i32": np.int32, "f16": np.float16}[p.dtype]
        a = ilk.Arr(shape, dt, rng, dists.get(p.name, ilk.DIST["N"](0, 1)))
        keep.append(a)
        args.append(a.ptr())
    return keep, args


def _time(fn, args, n=15, warm=3):
    for _ in range(warm):
        fn(*args)
    ts = []
    for _ in range(n):
        t = time.perf_counter_ns()
        fn(*args)
        ts.append(time.perf_counter_ns() - t)
    return statistics.median(ts) / 1000.0


def run(prog, ilk):
    import numpy as np
    led = ilk.load_ledger(prog)
    bind = ilk.effective(prog, ilk.binding(prog, led))
    libs = ilk.write_build(prog, bind, ilk.scratch(prog))
    lib = ctypes.CDLL(str(libs["cpu"]))
    chain = ilk.cpu_chain(prog)
    rng = np.random.default_rng(7)
    over = 0
    print(f"{'column':12s} {'workload':28s} " + " ".join(f"{t:>10s}" for t in chain) + "   budget")
    for c in prog.columns:
        if not c.cell("bud"):
            continue
        impls = [t for t in chain if c.impl(t)]
        for label, ints, budget, reps in _workloads(c.cell("bud")):
            row = {}
            if label.startswith("golden"):
                work = ilk.hook(prog, "workload")      # the package's own items and binding (NAME.ilk/hooks.py)
                if work is None or c.name not in bind:
                    print(f"{c.name:12s} {label:28s} (no workload hook, or no bound cell: not measured)")
                    continue
                for ident in re.findall(r"golden\s+(\S+)", label):
                    # the driver has one tier and calls the bound cells, so its only honest row is "the bound
                    # build" (opposing counsel F21); Python call overhead is included, bench/bench.c is the C figure
                    what, fn, close = work(ilk.lib_for(libs, bind[c.name]), f"ilk_{c.name}", ident, ilk.weights_file(prog))
                    # a fresh handle copies 70 MB: warm up (×N: N timed runs after one warm-up)
                    row = {"bound": _time(fn, [], n=31, warm=20) if reps is None else _time(fn, [], n=reps, warm=1)}
                    close()
                    over += _report(led, c, f"{ident} ({what})", row, budget, chain, bind.get(c.name))
                continue
            keep, args = _args(ilk, c, dict(ints), rng)
            for t in impls:
                fn = getattr(lib, f"ilk_{c.name}__{t}")
                fn.restype = None
                row[t] = _time(fn, args)
            over += _report(led, c, label, row, budget, chain, bind.get(c.name))
    ilk.save_ledger(prog, led)
    return 1 if over else 0


def _report(led, c, label, row, budget, chain, bound):
    cells = " ".join(f"{row[t]:9.1f}µ" if t in row else f"{'—':>10s}" for t in chain)
    if set(row) == {"bound"}:
        cells = f"{'bound build (via ctypes)':>21s}"
    best = row.get("bound", row.get(bound, min(row.values())))   # the bound tier's figure, not the best tier's
    flag = ""
    if budget is not None:
        flag = f"≤ {budget:g} µs " + ("ok" if best <= budget else "OVER")
    print(f"{c.name:12s} {label:28s} {cells}   {flag}" + (f"  (bound {row['bound']:.1f}µ)" if "bound" in row else ""))
    led.setdefault("bud", {})[f"{c.pkg}:{c.name} {label} @{ilk_os_arch()}"] = {"us": row, "budget_us": budget,
                                                      "at": time.strftime("%Y-%m-%d %H:%M")}
    return int(budget is not None and best > budget)
