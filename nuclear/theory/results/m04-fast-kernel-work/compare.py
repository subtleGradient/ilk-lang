#!/usr/bin/env python3
"""Compare two fullrun.py runs of the same host: block matrices, spectra, B(E2) results and the printout.

    compare.py REF_PREFIX NEW_PREFIX [OUT.json]       e.g. compare.py runs/cake/py runs/cake/c

A matrix's difference is its largest elementwise difference over its largest magnitude. The V_LS and I_Lambda
matrices can vanish identically, so their scale is floored at 1e-6 of the Hamiltonian matrix's.
"""
import difflib
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "proto/m04core.ilk"))
import m04core  # noqa: E402

BLOCKS = {(1, 1): "2H", (1, 2): "3H", (2, 1): "3He", (2, 2): "4He", (3, 3): "6Li", (3, 4): "7Li", (4, 3): "7Be",
          (4, 4): "8Be", (4, 5): "9Be", (5, 5): "10B", (6, 6): "12C", (6, 7): "13C", (6, 8): "14C", (7, 7): "14N"}
MATS = ("N", "H", "V_LS", "r_p^2", "I_Lambda")


def main(ref, new, out=None):
    a, b = (json.loads(Path(f"{p}.json").read_text()) for p in (ref, new))
    za, zb = np.load(f"{ref}.npz"), np.load(f"{new}.npz")
    assert len(a["solves"]) == len(b["solves"]), "different numbers of solves"
    worst = defaultdict(lambda: {"solves": 0, "matrix_rel": 0.0, "energy_rel": 0.0, "other_rel": 0.0})
    for k, (sa, sb) in enumerate(zip(a["solves"], b["solves"])):
        assert (sa["n_p"], sa["n_n"], sa["dim"], sa["state"]) == (sb["n_p"], sb["n_n"], sb["dim"], sb["state"])
        w = worst[BLOCKS[(sa["n_p"], sa["n_n"])]]
        w["solves"] += 1
        hscale = float(np.max(np.abs(za[f"s{k}m1"])))
        for i in range(5):
            x, y = za[f"s{k}m{i}"], zb[f"s{k}m{i}"]
            scale = float(np.max(np.abs(x)))
            if i in (2, 4):
                scale = max(scale, 1e-6 * hscale)
            w["matrix_rel"] = max(w["matrix_rel"], float(np.max(np.abs(x - y))) / scale)
        e, f = sa["result"][0], sb["result"][0]
        w["energy_rel"] = max(w["energy_rel"], abs(e - f) / abs(e))
        for x, y in zip(sa["result"][1:], sb["result"][1:]):  # radius, <V_LS>, <I_Lambda>
            w["other_rel"] = max(w["other_rel"], abs(x - y) / max(abs(x), 1.0))
    be2 = 0.0
    assert len(a["be2"]) == len(b["be2"])
    for x, y in zip(a["be2"], b["be2"]):
        for u, v in zip(x["result"], y["result"]):
            be2 = max(be2, abs(u - v) / max(abs(u), 1e-12))
    ta, tb = (m04core.normalized(Path(f"{p}.txt").read_text()) for p in (ref, new))
    diff = list(difflib.unified_diff(ta, tb, "reference", "new", lineterm="", n=0))
    res = {"reference": ref, "new": new, "blocks": dict(worst), "be2_max_rel": be2, "printout_lines": len(ta),
           "printout_diff": diff}
    print(f"{'block':5s} {'solves':>6s} {'matrices':>10s} {'energy':>10s} {'r, V_LS, I':>11s}")
    for name, w in res["blocks"].items():
        print(f"{name:5s} {w['solves']:6d} {w['matrix_rel']:10.2e} {w['energy_rel']:10.2e} {w['other_rel']:11.2e}")
    print(f"B(E2) results: max relative difference {be2:.2e}")
    print(f"printout: {len(ta)} lines, " + ("identical apart from times" if not diff else "DIFFERS:"))
    for line in diff:
        print("  " + line)
    if out:
        Path(out).write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:])
