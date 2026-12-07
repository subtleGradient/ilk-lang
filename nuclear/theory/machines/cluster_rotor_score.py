"""Scoring and output for machine #3 cluster-rotor (rules frozen in results/cluster-rotor-prereg.md).

Called by cluster_rotor.py --score. Reads measured E(2+_1) and B(E2; 2+_1 -> 0+) from the in-repo
ENSDF tables and model beta2 from data/models; writes
  results/cluster-rotor.csv, results/cluster-rotor-metrics.json,
  cards/data/derived/cluster-rotor-{e2plus,be2,q0,beta2}.json
"""
import csv
import json
import math
import os

import cluster_rotor as cr

HIT_B, NEAR_B = math.log(1.5), math.log(3.0)
HIT_E, NEAR_E = 0.20, 0.50
PRIMARY = ("raw", "BE2_obs", "E2_keV")
B_ZERO = 1e-3   # e2fm4; K=2 pairs give ~1e-6 from coords_fm rounding = "predicted zero" (prereg sec. 6)


def bpos(b):
    return b is not None and b > B_ZERO


VARIANTS = {   # name: (geometry, B key, E key, Plebanski?)
    "raw+T2 lowest (PRIMARY)": ("raw", "BE2_obs", "E2_keV"),
    "raw bare lowest": ("raw", "BE2_bare", "E2_keV"),
    "raw+T2 strongest": ("raw", "BE2s_obs", "E2s_keV"),
    "scaled+T2 lowest": ("scaled", "BE2_obs", "E2_keV"),
    "scaled bare lowest": ("scaled", "BE2_bare", "E2_keV"),
    "scaled+T2 strongest": ("scaled", "BE2s_obs", "E2s_keV"),
}


def grade(x, hit, near):
    if x is None:
        return "miss (absent)"
    return "hit" if abs(x) <= hit else ("near" if abs(x) <= near else "miss")


def summ(xs):
    xs = [x for x in xs if x is not None]
    if not xs:
        return {"n": 0}
    a = sorted(abs(x) for x in xs)
    med = cr.quantile(a, 0.5)
    return {"n": len(xs), "median_abs": med, "rms": math.sqrt(sum(x * x for x in xs) / len(xs)),
            "mean": sum(xs) / len(xs)}


def run(rows, geom_sha, meas, betas, outdir, resdir):
    by = {(r["card_id"], r["variant"]): r for r in rows}
    cards = sorted({r["card_id"] for r in rows}, key=lambda c: cr.zn(c)[0])
    table, metrics = [], {}
    for name, (geo, bk, ek) in VARIANTS.items():
        lb, re_, gb, ge = [], [], {}, {}
        for cid in cards:
            r, m = by[(cid, geo)], meas.get(cid)
            if r["n_alpha"] < 2 or m is None:
                continue
            e, b = r[ek], r[bk]
            if m.get("E"):
                x = None if e is None else (e - m["E"]) / m["E"]
                re_.append(x)
                ge[cid] = grade(x, HIT_E, NEAR_E)
            if m.get("BE2"):
                x = math.log(b / m["BE2"]) if bpos(b) else None
                lb.append(x)
                gb[cid] = grade(x, HIT_B, NEAR_B)
        metrics[name] = {"BE2_lnratio": summ(lb), "E2_relerr": summ(re_),
                         "BE2_grades": gb, "E2_grades": ge,
                         "BE2_absent": sum(1 for x in lb if x is None),
                         "E2_absent": sum(1 for x in re_ if x is None)}
    # conventional comparators: B(E2) from |beta2| (Raman convention), same nuclei
    conv = {}
    for src in ("FRDM2012", "HFB-24", "BSkG3"):
        lb, wins = [], {"cluster_better": 0, "model_better": 0, "both_absent": 0, "n": 0}
        for cid in cards:
            z, n = cr.zn(cid)
            m, bt = meas.get(cid), betas.get(cid, {}).get(src)
            if not m or not m.get("BE2") or bt is None:
                continue
            bm = cr.be2_from_beta(abs(bt), z, z + n)
            xm = math.log(bm / m["BE2"]) if bm > 0 else None
            lb.append(xm)
            rp = by[(cid, "raw")]
            xc = math.log(rp["BE2_obs"] / m["BE2"]) if bpos(rp.get("BE2_obs")) else None
            wins["n"] += 1
            if xc is None and xm is None:
                wins["both_absent"] += 1
            elif xc is not None and (xm is None or abs(xc) < abs(xm)):
                wins["cluster_better"] += 1
            else:
                wins["model_better"] += 1
        conv[src] = {"BE2_lnratio": summ(lb), "absent": sum(1 for x in lb if x is None),
                     "vs_primary": wins, "lnratio": {c: x for c, x in zip(
                         [c for c in cards if meas.get(c, {}).get("BE2") and betas.get(c, {}).get(src) is not None],
                         lb)}}
    metrics["conventional"] = conv
    # secondary: shape sign. Rotor K=0: Q_spec(2+) = -(2/7) Q0, so prolate <-> Q_spec < 0.
    qspec = {}
    with open(os.path.join(cr.ROOT, "nuclear/cards/data/ensdf/moments.csv"), newline="") as fh:
        for r in csv.DictReader(fh):
            if r["property"] == "quadrupole_moment" and r["value"]:
                qspec.setdefault(r["card_id"], (float(r["value"]), r["unc"], r["status"]))
    signs = {}
    for cid in cards:
        m, r = meas.get(cid), by[(cid, "raw")]
        if r["n_alpha"] < 2:
            continue
        row = {"cluster": r["Q0_efm2"] and (1 if r["Q0_efm2"] > 0 else -1)}
        for src in ("FRDM2012", "HFB-24"):
            bt = betas.get(cid, {}).get(src)
            row[src] = None if bt is None or bt == 0 else (1 if bt > 0 else -1)
        if m and m.get("level") in qspec:
            qv_, qu, st = qspec[m["level"]]
            row["measured_Qspec_b"] = qv_
            row["measured_shape_sign"] = None if qv_ == 0 else (-1 if qv_ > 0 else 1)
        signs[cid] = row
    metrics["shape_sign"] = signs
    # error model for the primary: calibration A <= 28
    cal_b, cal_e = [], []
    for cid in cards:
        z, n = cr.zn(cid)
        r, m = by[(cid, "raw")], meas.get(cid)
        if z + n > cr.CAL_MAX_A or not m or r["n_alpha"] < 2:
            continue
        if m.get("BE2") and bpos(r.get("BE2_obs")):
            cal_b.append((cid, abs(math.log(r["BE2_obs"] / m["BE2"]))))
        if m.get("E") and r.get("E2_keV"):
            cal_e.append((cid, abs((r["E2_keV"] - m["E"]) / m["E"])))
    qb = cr.quantile([x for _, x in cal_b], 0.68) if len(cal_b) >= 2 else None
    qe = cr.quantile([x for _, x in cal_e], 0.68) if len(cal_e) >= 2 else None
    cov = {}
    for key, q, kind in (("BE2", qb, "b"), ("E2", qe, "e")):
        held = []
        for cid in cards:
            z, n = cr.zn(cid)
            r, m = by[(cid, "raw")], meas.get(cid)
            if z + n <= cr.CAL_MAX_A or not m or not m.get(key if key == "BE2" else "E"):
                continue
            if kind == "b":
                x = abs(math.log(r["BE2_obs"] / m["BE2"])) if bpos(r.get("BE2_obs")) else None
            else:
                x = abs((r["E2_keV"] - m["E"]) / m["E"]) if r.get("E2_keV") else None
            held.append(x is not None and q is not None and x <= q)
        cov[key] = {"n_held_out": len(held), "covered": sum(held)}
    metrics["error_model"] = {"split": f"calibration A <= {cr.CAL_MAX_A}, held-out A > {cr.CAL_MAX_A}",
                              "BE2_q68_abs_lnratio": qb, "E2_q68_abs_relerr": qe,
                              "calibration_BE2": dict(cal_b), "calibration_E2": dict(cal_e),
                              "held_out_coverage": cov}
    # ---------------- CSV
    os.makedirs(resdir, exist_ok=True)
    cols = ["card_id", "A", "n_alpha", "variant", "group_order", "n_invariant", "Q0_efm2", "gamma_deg",
            "beta2_intr", "E2_keV", "BE2_bare", "BE2_obs", "E2s_keV", "BE2s_obs", "degenerate",
            "meas_E2_keV", "meas_jp", "meas_BE2_e2fm4", "meas_BE2_wu", "meas_level",
            "FRDM2012_beta2", "HFB-24_beta2", "BSkG3_beta2", "note"]
    with open(os.path.join(resdir, "cluster-rotor.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(cols)
        for cid in cards:
            m = meas.get(cid, {})
            for geo in ("raw", "scaled"):
                r = by[(cid, geo)]
                vals = {**r, "meas_E2_keV": m.get("E"), "meas_jp": m.get("jp"),
                        "meas_BE2_e2fm4": m.get("BE2"), "meas_BE2_wu": m.get("BE2_wu"),
                        "meas_level": m.get("level"),
                        **{f"{s}_beta2": betas.get(cid, {}).get(s) for s in ("FRDM2012", "HFB-24", "BSkG3")}}
                w.writerow(["" if vals.get(c) is None else
                            (f"{vals[c]:.6g}" if isinstance(vals[c], float) else vals[c]) for c in cols])
    with open(os.path.join(resdir, "cluster-rotor-metrics.json"), "w") as fh:
        json.dump(metrics, fh, indent=1, default=str)
        fh.write("\n")
    # ---------------- derived JSON (primary variant only)
    cal_cards_b, cal_cards_e = {c for c, _ in cal_b}, {c for c, _ in cal_e}
    common = {"upstream_rev": cr.UPSTREAM_REV, "assumptions": cr.ASSUMPTIONS, "label": "derived"}
    inputs = {"alpha_bond_geometry_sha256": geom_sha, "variant": "raw geometry, Plebanski Sigma_bar=0.240, "
              "lowest symmetry-allowed J=2 rotor state", "prereg": "nuclear/theory/results/cluster-rotor-prereg.md"}
    no_pred = [c for c in cards if by[(c, "raw")]["n_alpha"] >= 2 and by[(c, "raw")]["E2_keV"] is None]
    e2v, bv, qv, betav = {}, {}, {}, {}
    for cid in cards:
        r = by[(cid, "raw")]
        if r["n_alpha"] < 2:
            continue
        qv[cid] = {"value": round(r["Q0_efm2"] / 100.0, 5), "unc": None, "unit": "b", "in_fit": False,
                   "unc_calibrated": False}
        betav[cid] = {"value": round(r["beta2_intr"], 4), "unc": None, "unit": "1", "in_fit": False,
                      "unc_calibrated": False,
                      "gamma_deg": None if r["gamma_deg"] is None else round(r["gamma_deg"], 2)}
        if r["E2_keV"] is None:
            continue
        e2v[cid] = {"value": round(r["E2_keV"], 2),
                    "unc": None if qe is None else float(f"{qe * r['E2_keV']:.3g}"),
                    "unit": "keV", "in_fit": False, "unc_calibrated": cid in cal_cards_e}
        bv[cid] = {"value": round(r["BE2_obs"], 4) if bpos(r["BE2_obs"]) else 0.0,
                   "unc": None if qb is None else float(f"{(math.exp(qb) - 1) * r['BE2_obs']:.3g}"),
                   "unit": "e2fm4", "in_fit": False, "unc_calibrated": cid in cal_cards_b}
    em = metrics["error_model"]
    docs = {
        "cluster-rotor-e2plus": ("first_2plus_energy", e2v,
                                 {"split": em["split"], "n_calibration": len(cal_e), "rel_unc_q68": qe,
                                  "held_out_coverage": cov["E2"], "residuals": em["calibration_E2"],
                                  "no_2plus_in_ground_band": no_pred}),
        "cluster-rotor-be2": ("be2_2plus_to_0plus", bv,
                              {"split": "calibration A <= 28 (abs ln ratio), held-out A > 28",
                               "n_calibration": len(cal_b), "abs_lnratio_q68": qb,
                               "unc_note": "unc = (exp(q68) - 1) * value; the error is multiplicative",
                               "held_out_coverage": cov["BE2"], "residuals_abs_lnratio": em["calibration_BE2"],
                               "no_2plus_in_ground_band": no_pred}),
        "cluster-rotor-q0": ("intrinsic_quadrupole_moment", qv, None),
        "cluster-rotor-beta2": ("deformation_beta2", betav,
                                {"convention": "beta2 = sqrt(5 pi) Q0 / (3 Z R0^2), R0 = 1.2 A^(1/3) fm; "
                                 "Q0 = sqrt(2/3 Q_ij Q_ij), sign + prolate; gamma from eigenvalues"}),
    }
    os.makedirs(outdir, exist_ok=True)
    for stem, (prop, vals, audit) in docs.items():
        doc = {"machine": stem, "property": prop, **common, "inputs": inputs}
        if audit is not None:
            doc["audit"] = audit
        doc["values"] = vals
        with open(os.path.join(outdir, stem + ".json"), "w", encoding="utf-8") as fh:
            json.dump(doc, fh, indent=1)
            fh.write("\n")
    return metrics
