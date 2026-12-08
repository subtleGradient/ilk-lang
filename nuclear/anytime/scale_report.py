"""Summarise scale_sweep.py and scale_ladder.py outputs (ours). Pure Python + NumPy; reads no measured value.

    python3 nuclear/anytime/scale_report.py SWEEP.json LADDER.json [REPLAY.json] > summary.json
"""
import json
import sys

import numpy as np

ORDER = ["16O", "20Ne", "24Mg", "28Si", "32S", "36Ar", "40Ca", "52Fe", "56Ni"]
NA = dict(zip(ORDER, (4, 5, 6, 7, 8, 9, 10, 13, 14)))
# F5 deadlines per tier, single thread, value without the bar (set after the 6-config smoke test).
DEADLINE = {"T0": 1e-3, "T1": 1e-2, "T2": 1e-1, "T3": 1.0, "T4": 10.0}


def parabola_min(x, y, i):
    """Vertex of the parabola through points i-1, i, i+1 (discrete argmin i)."""
    if i == 0 or i == len(x) - 1:
        return float(x[i]), float(y[i]), False
    a, b, c = np.polyfit(x[i - 1:i + 2], y[i - 1:i + 2], 2)
    xv = -b / (2 * a)
    return float(xv), float(np.polyval([a, b, c], xv)), True


def local_slope(x, y, x0, k=5):
    idx = np.argsort(np.abs(x - x0))[:k]
    p = np.polyfit(x[idx] - x0, y[idx], 2)
    return float(p[1]), float(np.polyval(p, 0.0))


def sweep_summary(sw, replay=None):
    out = {}
    for core in sw["his_grid"]:
        rows = [r for r in sw["rows"] if r["core"] == core]
        lo, mid, hi = sw["his_grid"][core]
        his = {round(r["sc"], 6): r for r in rows if r["kind"] == "his"}
        hp = [his[round(s, 6)] for s in (lo, mid, hi)]
        rule_grid = "final" if NA[core] <= 5 else "qual"
        pick = min(hp, key=lambda r: r[rule_grid]["E_LOCV4"])
        pos = ["lower edge", "interior", "upper edge"][[lo, mid, hi].index(pick["sc"])]
        res = dict(arch=sw["arch"][core], his_grid=[lo, mid, hi], rule_grid=rule_grid,
                   his_E_rule=[r[rule_grid]["E_LOCV4"] for r in hp], pick_sc=pick["sc"], pick_pos=pos,
                   upstream_exact=dict(E_C3=pick["final"]["E_C3"], E_LOCV4=pick["final"]["E_LOCV4"],
                                       r_E=pick["final"]["r_E"], r2=pick["final"]["r2"]),
                   conv_n=sw["conv_n"][core])
        if replay is not None:
            arch = sw["arch"][core]
            b = [x for x in replay["board"] if x["na"] == NA[core] and arch.startswith(x["arch"][:15])
                 and abs(x["sc"] - pick["sc"]) < 1e-9 and x["n_rot"] in (360, 432)]
            if b:
                res["F3_r2_vs_replay"] = abs(b[0]["r2"] - pick["final"]["r2"])
                res["F3_E4_vs_replay"] = abs(b[0]["E_LOCV4"] - pick["final"]["E_LOCV4"])
        sw_rows = [r for r in rows if r["kind"] == "sweep"] + hp
        sw_rows.sort(key=lambda r: r["sc"])
        x = np.array([r["sc"] for r in sw_rows])
        for g in ("qual", "final", "conv"):
            e = np.array([r[g]["E_LOCV4"] for r in sw_rows])
            rE = np.array([r[g]["r_E"] for r in sw_rows])
            i = int(np.argmin(e))
            xm, em, interior = parabola_min(x, e, i)
            nloc = int(np.sum((e[1:-1] < e[:-2]) & (e[1:-1] < e[2:])))
            dr, r_at_pick = local_slope(x, rE, pick["sc"])
            de, _ = local_slope(x, e, pick["sc"])
            rmin = float(np.interp(xm, x, rE))
            res[g] = dict(sc_min=xm, f_min=xm / mid, E_min=em, interior_in_sweep=interior,
                          n_local_minima=nloc, r_E_at_min=rmin, r_E_at_pick=r_at_pick,
                          drE_dsc_at_pick=dr, dlnr_dlnsc_at_pick=dr * pick["sc"] / r_at_pick,
                          dE_dsc_at_pick=de, min_inside_his_grid=lo <= xm <= hi,
                          sc_range=[float(x[0]), float(x[-1])])
        out[core] = res
    return out


def ladder_summary(ld):
    rows = ld["rows"]
    tiers = ["T0", "T1", "T2", "T3", "T4"]
    out = {"n_configs": len(rows), "tiers": {}}
    for t in tiers:
        err = np.array([abs(r[t]["r_E"] - r["REF"]["r_E"]) for r in rows])
        sig = np.array([r[t]["sigma"] for r in rows])
        cov = err <= 2 * sig
        tb = np.array([r[t]["t_base_s"] for r in rows])
        tw = np.array([r[t]["t_with_bar_s"] for r in rows])
        per_core = {}
        for c in ORDER:
            m = np.array([r["core"] == c for r in rows])
            if m.any():
                per_core[c] = dict(max_err=float(err[m].max()), median_err=float(np.median(err[m])),
                                   coverage=float(cov[m].mean()), median_t_s=float(np.median(tb[m])),
                                   max_t_s=float(tb[m].max()), median_sigma=float(np.median(sig[m])))
        out["tiers"][t] = dict(median_err=float(np.median(err)), p95_err=float(np.quantile(err, .95)),
                               max_err=float(err.max()), F4_coverage_2sigma=float(cov.mean()),
                               median_t_s=float(np.median(tb)), max_t_s=float(tb.max()),
                               median_t_with_bar_s=float(np.median(tw)),
                               F5_deadline_ok=float((tb <= DEADLINE[t]).mean()), per_core=per_core)
    mono = []
    for r in rows:
        s = [r[t]["sigma"] for t in tiers[1:]]
        mono.append(all(s[i + 1] <= s[i] * (1 + 1e-9) + 1e-15 for i in range(len(s) - 1)))
    out["F5_sigma_nonincreasing_T1_to_T4"] = float(np.mean(mono))
    ref_sig = np.array([abs(r["REF"]["orient"][0] - r["REF"]["r_E"]) for r in rows])
    out["REF_orientation_diff_max"] = float(ref_sig.max())
    out["REF_orientation_diff_by_core"] = {c: float(max(abs(r["REF"]["orient"][0] - r["REF"]["r_E"])
                                                       for r in rows if r["core"] == c))
                                           for c in ORDER if any(r["core"] == c for r in rows)}
    return out


if __name__ == "__main__":
    sw = json.load(open(sys.argv[1]))
    ld = json.load(open(sys.argv[2])) if len(sys.argv) > 2 and sys.argv[2] != "-" else None
    rp = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else None
    res = dict(sweep=sweep_summary(sw, rp), sweep_env=sw["env"])
    if ld:
        res["ladder"] = ladder_summary(ld)
        res["ladder_env"] = ld["env"]
    json.dump(res, sys.stdout, indent=1)
