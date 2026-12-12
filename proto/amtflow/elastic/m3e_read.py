#!/usr/bin/env python3
"""The A-006 runs read by the campaign's own judge (report/build.py and verdicts.py, unmodified), kept apart from the report.

    python elastic/m3e_read.py [--data ~/amtflow-data/m3e] [--out elastic/receipts/m3e-read-strict-2.json]

Three things are told to the judge: that a level called M3e exists; that the run `box4.005514` is the scaled-box twin of A-005 (a run
started outside the loop labels itself ladder:box); and that a variant may contain a dot (schema.RUN_ID refuses `box4.005514`).
Everything else, thresholds included, is the campaign's."""
import argparse
import json
import math
import re
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "report"), str(HERE.parent.parent / "amtstream")]
import build as B, products as P, schema as S, verdicts as V  # noqa: E402

S.LEVELS.append("M3e")
S.RUN_ID = re.compile(S.RUN_ID.pattern.replace("[A-Za-z0-9_:+-]+))?$", "[A-Za-z0-9_:+.-]+))?$"))
ST = ("M3e", "R1", "A2")
EXTRA = ["E_elastic", "detC_min", "V_det_below_1", "V_not_spd", "stress_max", "energy_budget_err", "E_lost_filter"]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--data", default="~/amtflow-data/m3e"); ap.add_argument("--out", default=str(HERE / "receipts" / "m3e-read-strict-2.json"))
    a = ap.parse_args(); D = Path(a.data).expanduser()
    B.summarize_root(D / "streams", D / "summaries")
    sums = B.load_summaries([D / "summaries"])
    for s in sums:
        if ".box4.005514" in s["run"]:
            s["meta"]["params"]["control"] = "pmed_scaled"
    pool = B.Pool(sums)
    health = []
    for s in pool.real:
        d = {k: np.asarray(v, float) for k, v in s["diag"].items()}
        t, at = d["t"], lambda m, x: float(d[m][int(np.argmin(abs(d["t"] - x)))])
        e = V.events_from_series(s["diag"]["t"], s["diag"], s["diag"]["sigma_core"][0], 10.0)
        late = t > 1
        health.append(dict(run=s["run"], status=s["status"], commit=s["meta"].get("provenance", {}).get("git_commit"), device=s["meta"].get("device"), t_end=float(t[-1]), problems=s["problems"],
                           energy_err_max=float(np.nanmax(abs(d["energy_budget_err"][late]))) if late.any() else None, detC_min=float(np.nanmin(d["detC_min"])), V_det_below_1_max=float(np.nanmax(d["V_det_below_1"])),
                           V_not_spd_max=float(np.nanmax(d["V_not_spd"])), stress_max_over_mu=float(np.nanmax(d["stress_max"])) / 0.0072973525693, filter_loss_over_E0=float(d["E_lost_filter"][-1] / d["E"][0]),
                           E_over_E0={x: at("E", x) / d["E"][0] for x in (2, 4, 6, 8, 10) if x <= t[-1] + 1e-3}, Eel_over_E0={x: at("E_elastic", x) / d["E"][0] for x in (2, 4, 6, 8, 10) if x <= t[-1] + 1e-3}, events=e))
        h = health[-1]
        print(f"{h['run']:34s} {h['status']:7s} energy err {h['energy_err_max'] or math.nan:.1e}  det C min {h['detC_min']:.4f}  not positive {h['V_not_spd_max']:.1g} fm^3  peak stress {h['stress_max_over_mu']:.3f} mu  E/E0(10) {h['E_over_E0'].get(10, math.nan):.4f}  "
              f"untie {e['t_untie']}  rec {e['t_rec']}  core {e['t_core']}  {'; '.join(h['problems'])}")
    pool.precision = B.mirror_precision_test(sums)          # as build.assemble does
    ev = B.stratum_evidence(pool, ST)
    ids = {s["run"]: s for s in pool.real}; k = "{}.M3e.R1.A2.N144.s0{}".format
    sc = None
    if k("p_med", ".box4.005514") in ids and k("n", "") in ids:
        t, x = B.distance_series(ids[k("n", "")], ids[k("p_med", ".box4.005514")], "D_sh"); sc = {float(q): float(v) for q, v in zip(t, x)}
        print("D_sh of n against the scaled-box p_med, N 144: largest up to 2.5 tau0", f"{max(v for q, v in sc.items() if q <= 2.5):.1e}", " over the run", f"{max(sc.values()):.1e}")
    out = dict(scaled_box_D_sh=sc, stratum=S.stratum_id(ST), health=health, rejected=pool.rejected)
    if ev:
        T = B.real_tables(pool, {ST: ev}); rows = B.real_verdicts(pool, {ST: ev}, T)
        out.update(controls=ev.controls, converged=ev.converged, negative_control_pass=ev.negative_control_pass, pmed_scaled_explains=ev.pmed_scaled_explains, lifetimes=T.get("lifetimes"), verdicts=rows, distances=[])
        print("controls", ev.controls, " negative control", ev.negative_control_pass, " scaled box explains it", ev.pmed_scaled_explains)
        for r in ev.res:
            for m, x in r.D.items():
                q = {k: (None if x.get(k) is None else [float(np.interp(z, r.t, x[k])) for z in (1, 2, 4, 6, 10) if z <= r.t[-1] + 1e-3]) for k in ("pn", "pp", "nn", "num")}
                q["pmed"] = [float(np.interp(z, r.t, r.pmed_D[m])) for z in (1, 2, 4, 6, 10)] if m in r.pmed_D else None
                out["distances"].append(dict(grid=r.grid, distance=m, at_tau0=[1, 2, 4, 6, 10], **q))
                if m == "D_sh":
                    print(f"N {r.grid} D_sh at 1, 2, 4, 6, 10 tau0:", {k: v and [float(f'{z:.2g}') for z in v] for k, v in q.items()})
            out.setdefault("mirror_max", {})[r.grid] = {m: float(np.nanmax(v)) if np.isfinite(v).any() else None for m, v in r.mirror_lr.items()}
        for r in rows:
            print({k: r.get(k) for k in ("hypothesis", "verdict", "reason", "detail", "grade", "deciding_metric", "value", "n_seeds") if k in r})
    Path(a.out).write_text(json.dumps(P._clean(out), indent=1, default=str) + "\n"); print("wrote", a.out)


if __name__ == "__main__":
    main()
