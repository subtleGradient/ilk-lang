#!/usr/bin/env python3
"""peek.py RUN_DIR...: one line of events per run and a short table. For looking, not for verdicts."""
import json, sys
K = ("E", "Z", "H", "wmax", "w999", "s999", "Gc", "dmin", "Wr", "ncomp", "adet", "tail", "energy_budget_err")
for d in sys.argv[1:]:
    R = [json.loads(l) for l in open(d + "/records.jsonl")]
    ev = [(r["name"], round(r["t"] / 0.37758, 2)) for r in R if r["kind"] == "event" and r["name"] != "start_check" and r["t"] is not None]
    end = next((r["data"] for r in R if r["kind"] == "end"), {})
    print("==", d.rstrip("/").split("/")[-1], ev, {k: end.get(k) for k in ("status", "t_untie", "t_rec", "t_core", "wall_s", "steps")})
    for r in R:
        t = (r["t"] or 0) / 0.37758
        if r["name"] == "diag" and abs(t - round(t)) < 1e-3:
            v = r["values"]
            print(f"  {t:5.1f} " + " ".join(f"{k} {v[k] if isinstance(v.get(k), str) else format(v.get(k, float('nan')), '.4g')}" for k in K))
