#!/usr/bin/env python3
"""Hold the torch tier to amtflow.ilk: run every \\ev line on this host's device, against the float64 laws.

    python proto/amtflow/check.py [--device cuda|mps|cpu] [--col NAME] [--seeds 3]

ilk's own parser and law namespace are used; only the cell call differs (ilk's checker calls C symbols)."""
import argparse, itertools, json, platform, random, re, sys, time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent.parent / "ilk")]
import ilk, solver, prov  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--device"); ap.add_argument("--col"); ap.add_argument("--seeds", type=int, default=3)
    a = ap.parse_args()
    dev = solver.pick_device(a.device)
    prog = ilk.parse(HERE.parent / "amtflow.ilk")
    cells, out, bad = solver.columns(dev), {}, 0
    for c in prog.columns:
        if a.col and c.name != a.col:
            continue
        ns = ilk.law_namespace(c.home)
        lhs, rhs = [s.strip() for s in c.cell("law").strip().split("=", 1)]
        for ev in ilk.parse_ev(c.cell("ev")):
            n, worst, t0 = 0, 0.0, time.time()
            enum = {k.strip(): [eval(x) for x in v.strip().strip("{}").split(",")] for k, v in
                    (d.split("∈") for d in ev["domain"] if "∈" in d)}
            dist = {}
            for d in ev["domain"]:
                if "~" in d:
                    k, v = d.split("~")
                    f, args = re.match(r"(\w+)\((.*)\)", v.strip()).groups()
                    dist[k.strip()] = ilk.DIST[f](*[float(x) for x in args.split(",")])
            cases = [dict(zip(enum, v)) for v in itertools.product(*enum.values())]      # the whole list, every seed
            for seed in range(a.seeds):
                rng = np.random.default_rng(seed)
                for ints in cases:
                    env = dict(ns, **ints)
                    arr = {p.name: dist[p.name](rng, tuple(int(eval(q, {}, env)) for q in p.dims)).astype(np.float32)
                           for p in c.sig if p.kind == "in"}
                    got = np.asarray(cells[c.name](**arr, **ints), np.float64).ravel()
                    want = np.asarray(eval(rhs, {}, dict(env, **{k: v.astype(np.float64) for k, v in arr.items()})))
                    err = abs(got - want) / (ev["tol"]["abs"] + ev["tol"]["rel"] * abs(want))
                    worst = max(worst, float(np.nan_to_num(err, nan=np.inf).max()))
                    n += 1
            ok = worst <= 1
            bad += not ok
            out.setdefault(c.name, []).append(dict(ev=ev["line"], cases=n, worst_over_tol=worst, ok=ok))
            print(f"{'PASS' if ok else 'FAIL'}  {c.name:7s} {n:4d} cases  worst {worst:.3g} of the tolerance  ({time.time()-t0:.1f} s)", flush=True)
    if not a.col:
        prov.write(HERE / "receipts" / f"check-{platform.node().split('.')[0]}-{dev.type}.json",
                   dict(columns=out, passed=not bad), dev)
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
