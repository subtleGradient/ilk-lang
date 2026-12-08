#!/usr/bin/env python3
"""alpha-gas-3b: collect runs and apply the preregistered rules (results/alpha-gas-3b-prereg.md).

Selection is alpha_gas_collect.pick, unchanged: candidates are CAP states with E_R below the
K = 0 barrier top and inner c-norm fraction > 0.5; rule "lowest" (D1, the card value) or "prereg"
(largest inner rms). Stdlib only.

  python3 -B alpha_gas_3b_collect.py [--work DIR] [--json OUT]
"""
import argparse
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alpha_gas_collect import pick  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
WORK = os.path.join(ROOT, "nuclear/theory/results/alpha-gas-3b-work")
PRIMARY_K, SECOND_K = "10", "6"          # K <= 20 primary; K <= 12 for sigma_K
CONV_TOL = 0.10                          # MeV, |E(K<=20) - E(K<=12)|
CAND = {5: 4.43, 6: 4.82}                # FINAL.md frozen candidates (MeV above n-alpha threshold)
PAIRWISE = {"lowest": {5: -0.020, 6: -0.397}, "prereg": {5: 2.549, 6: 2.594}}   # results/alpha-gas.md
HOYLE_THR = 7.6541 - 7.2747
ORDER = ["a", "b", "c", "c_lit", "c_x", "d", "e2.0", "e3.0", "e4.5"]


def load_runs(work):
    runs = {}
    for f in glob.glob(os.path.join(work, "run_*_n*.json")):
        d = json.load(open(f))
        tag = d["variant"] + (str(d["a3"]) if d["variant"] == "e" else "")
        for n, per in d["n"].items():
            runs.setdefault(tag, {})[int(n)] = per
    h10 = {}
    for f in glob.glob(os.path.join(work, "h10_*_n*.json")):
        d = json.load(open(f))
        tag = d["variant"] + (str(d["a3"]) if d["variant"] == "e" else "")
        for n, per in d["n"].items():
            h10.setdefault(tag, {})[int(n)] = per
    return runs, h10


def row(per, rule, h10per=None):
    p = pick(per[PRIMARY_K], rule) if PRIMARY_K in per else None
    s = pick(per[SECOND_K], rule) if SECOND_K in per else None
    hh = pick(h10per[SECOND_K], rule) if (h10per and SECOND_K in h10per) else None
    out = {"E": p["E_R"] if p else None, "Gamma": p["Gamma"] if p else None,
           "rms": p["rms_rho_inside"] if p else None,
           "E_K12": s["E_R"] if s else None,
           "sigma_K": abs(p["E_R"] - s["E_R"]) if (p and s) else None,
           "h10_K12": hh["E_R"] if hh else None,
           "lowest_real": per[PRIMARY_K]["lowest_real_box40"] if PRIMARY_K in per else None,
           "barrier": per[PRIMARY_K]["cap_meta"]["barrier_top"] if PRIMARY_K in per else None}
    out["converged"] = out["sigma_K"] is not None and out["sigma_K"] <= CONV_TOL
    # post-prereg qualifiers (deviation D3b-2/3 in results/alpha-gas-3b.md); they do not change "score"
    if PRIMARY_K in per:
        m = per[PRIMARY_K]["meta"]
        out["barrier_found"] = m["barrier_rho"] < 0.95 * max(float(b) for b in m["boxes"]) and m["barrier_top"] > m["pocket_U"]
        st = per[PRIMARY_K]["states"]
        near = min(st, key=lambda t: abs(t["E"] - out["E"])) if (st and out["E"] is not None) else None
        out["box_dE_nearest"] = near["dE_box"] if near else None
        out["box_stable_nearest"] = bool(near and near["stable"] and abs(near["E"] - out["E"]) < 0.05)
        lr = out["lowest_real"] or []
        out["E_true_lowest"] = min([out["E"]] + lr) if out["E"] is not None else (min(lr) if lr else None)
    return out


def score(tab, rule):
    """FINAL.md rule: converged, positive, and closer to BOTH candidates than the pairwise result."""
    res = {}
    for n, cand in CAND.items():
        r = tab.get(n)
        if not r or r["E"] is None:
            res[n] = {"pass": False, "why": "no state"}
            continue
        base = PAIRWISE[rule][n]
        closer = abs(r["E"] - cand) < abs(base - cand)
        ok = r["converged"] and r["E"] > 0 and closer
        res[n] = {"pass": ok, "E": r["E"], "cand": cand, "pairwise": base,
                  "dist": abs(r["E"] - cand), "dist_pairwise": abs(base - cand),
                  "converged": r["converged"], "positive": r["E"] > 0, "closer": closer}
    res["both"] = all(res[n]["pass"] for n in CAND)
    # qualified score (post-prereg): also require that alpha_gas.barrier() found an interior crest
    # (not the box edge) and that the selected state is box-stable (moves < 10 keV, 40/50/60 fm).
    # barrier() takes the global minimum beyond 2 fm, so it misses a pocket shallower than the
    # far-box potential; diag.py checks that case directly.
    for n in CAND:
        r = tab.get(n)
        if r and r.get("E") is not None:
            res[n]["qualified_pass"] = bool(res[n]["pass"] and r.get("barrier_found") and r.get("box_stable_nearest"))
            res[n]["barrier_found"], res[n]["box_stable"] = r.get("barrier_found"), r.get("box_stable_nearest")
            res[n]["E_true_lowest"] = r.get("E_true_lowest")
        else:
            res[n]["qualified_pass"] = False
    res["both_qualified"] = all(res[n]["qualified_pass"] for n in CAND)
    return res


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", default=WORK)
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    runs, h10 = load_runs(a.work)
    out = {}
    for tag in [t for t in ORDER if t in runs] + [t for t in runs if t not in ORDER]:
        out[tag] = {}
        for rule in ("lowest", "prereg"):
            tab = {n: row(per, rule, h10.get(tag, {}).get(n)) for n, per in sorted(runs[tag].items())}
            out[tag][rule] = {"rows": tab, "score": score(tab, rule)}
        print(f"== {tag}")
        for rule in ("lowest", "prereg"):
            for n, r in out[tag][rule]["rows"].items():
                f = lambda x: "  -   " if x is None else f"{x:+.3f}"
                print(f"  {rule:6s} n={n} E={f(r['E'])} K12={f(r['E_K12'])} sK={f(r['sigma_K'])}"
                      f" h10={f(r['h10_K12'])} G={f(r['Gamma'])} rms={f(r['rms'])}"
                      f" conv={r['converged']} barrier_found={r.get('barrier_found')} boxstable={r.get('box_stable_nearest')}"
                      f" boxdE={f(r.get('box_dE_nearest'))} low3={[round(x, 3) for x in (r['lowest_real'] or [])]}")
            sc = out[tag][rule]["score"]
            print(f"  {rule:6s} SCORE both={sc['both']} qualified={sc['both_qualified']} " + " ".join(
                f"n{n}:{'PASS' if sc[n]['pass'] else 'fail'}" for n in CAND))
    if a.json:
        json.dump(out, open(a.json, "w"), indent=1, default=str)


if __name__ == "__main__":
    main()
