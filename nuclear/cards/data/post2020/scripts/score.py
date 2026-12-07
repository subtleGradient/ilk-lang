#!/usr/bin/env python3
"""Blind scores: published models (data/models/*.csv) vs post-AME2020 measurements.

Run from data/post2020/:  python3 -I scripts/score.py
Writes scores_masses.csv, scores_radii.csv, scores_dripline.csv, residuals_masses.csv.

Mass subsets (one value per nuclide = the row flagged scoring_pick: smallest unc,
superseded/misassigned rows excluded):
  all        every pick
  blind      picks without flag likely_in_ame2020 (value not already inside AME2020)
  was_est    AME2020 had only an estimate ('#'); the strictest blind set
  was_meas   AME2020 had a measured value, and the pick is not likely_in_ame2020
"""
import csv, glob, gzip, math, os, statistics as st

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS = os.path.join(HERE, "..", "models")
NUC = os.path.join(HERE, "..", "measured", "nuclides.csv")
DN, DH = 8071.31806, 7288.971064  # AME2020 mass excesses of n and 1H (keV)


def load_models():
    me, rch, fit = {}, {}, {}
    for f in sorted(glob.glob(os.path.join(MODELS, "*.csv"))):
        b = os.path.basename(f)
        if b in ("rms.csv", "sources.csv"):
            continue
        with open(f) as fh:
            r0 = fh.readline()
            if not r0.startswith("card_id,property"):
                continue
            fh.seek(0)
            for r in csv.DictReader(fh):
                p = r["property"]
                if p not in ("mass_excess", "charge_radius"):
                    continue
                m = r["source_id"].split(":", 1)[1]
                try:
                    v = float(r["value"])
                except ValueError:
                    continue
                if p == "mass_excess":
                    me.setdefault(m, {})[r["card_id"]] = v
                    if "exp_in_fit_base" in r["flags"]:
                        fit.setdefault(m, set()).add(r["card_id"])
                else:
                    rch.setdefault(m, {})[r["card_id"]] = v
    # Binyamin-theory machines (data/derived/*.json): B/A (keV, AME convention) -> atomic mass excess
    import json
    for f in sorted(glob.glob(os.path.join(HERE, "..", "derived", "*.json"))):
        d = json.load(open(f))
        name = "derived:" + d.get("machine", os.path.basename(f)[:-5]) + ("" if d.get("label") == "derived" else f" ({d.get('label')})")
        if d.get("property") == "binding_energy_per_nucleon":
            for c, v in d["values"].items():
                _, z, n = c.split("-")[:3]
                Z, N = int(z), int(n)
                me.setdefault(name, {})[c] = Z * DH + N * DN - (Z + N) * float(v["value"])
        elif d.get("property") == "charge_radius":
            for c, v in d["values"].items():
                rch.setdefault(name, {})[c] = float(v["value"])
    return me, rch, fit


def rms(xs):
    return math.sqrt(sum(x * x for x in xs) / len(xs)) if xs else float("nan")


def fmt(x, d=0):
    return "" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{x:.{d}f}"


def main():
    me, rch, fit = load_models()
    rows = [r for r in csv.DictReader(open(os.path.join(HERE, "post2020_masses.csv"))) if r["scoring_pick"] == "1"]
    subsets = {
        "all": rows,
        "blind": [r for r in rows if "likely_in_ame2020" not in r["flags"] and r["ame2020_value"]],
        "was_est": [r for r in rows if r["ame2020_estimated"] == "1"],
        "was_meas": [r for r in rows if r["ame2020_estimated"] == "0" and "likely_in_ame2020" not in r["flags"]],
    }
    odd = ("gs_reassigned", "derived_via", "unbound_resonance", "isomer_admixture")
    subsets["blind_clean"] = [r for r in subsets["blind"] if not any(o in r["flags"] for o in odd)]
    subsets["was_est_clean"] = [r for r in subsets["was_est"] if not any(o in r["flags"] for o in odd)]
    subsets["was_meas_clean"] = [r for r in subsets["was_meas"] if not any(o in r["flags"] for o in odd)]
    out = []
    # AME2020 itself
    for sname, rs in subsets.items():
        d = [float(r["value"]) - float(r["ame2020_value"]) for r in rs if r["ame2020_value"]]
        z = [(float(r["value"]) - float(r["ame2020_value"])) / math.hypot(float(r["unc"]), float(r["ame2020_unc"]))
             for r in rs if r["ame2020_value"] and float(r["ame2020_unc"]) > 0]
        out.append(dict(source="AME2020", subset=sname, n=len(d), rms_keV=fmt(rms(d)), mean_keV=fmt(st.mean(d)) if d else "",
                        median_abs_keV=fmt(st.median([abs(x) for x in d])) if d else "", max_abs_keV=fmt(max(abs(x) for x in d)) if d else "",
                        rms_z=fmt(rms(z), 2), frac_within_1sigma=fmt(sum(abs(x) <= 1 for x in z) / len(z), 2) if z else "",
                        n_in_fit_base="", n_missing=len(rs) - len(d)))
    res = []
    for m in sorted(me):
        tab = me[m]
        for sname, rs in subsets.items():
            have = [r for r in rs if r["card_id"] in tab]
            d = [tab[r["card_id"]] - float(r["value"]) for r in have]
            nfit = sum(r["card_id"] in fit.get(m, set()) for r in have)
            out.append(dict(source=m, subset=sname, n=len(d), rms_keV=fmt(rms(d)), mean_keV=fmt(st.mean(d)) if d else "",
                            median_abs_keV=fmt(st.median([abs(x) for x in d])) if d else "",
                            max_abs_keV=fmt(max(abs(x) for x in d)) if d else "", rms_z="", frac_within_1sigma="",
                            n_in_fit_base=nfit, n_missing=len(rs) - len(d)))
        for r in subsets["all"]:
            if r["card_id"] in tab:
                res.append(dict(card_id=r["card_id"], nuclide=r["nuclide"], source=m, model_keV=fmt(tab[r["card_id"]], 1),
                                measured_keV=r["value"], unc_keV=r["unc"], model_minus_measured_keV=fmt(tab[r["card_id"]] - float(r["value"]), 1),
                                ame2020_estimated=r["ame2020_estimated"], in_fit_base=int(r["card_id"] in fit.get(m, set())),
                                arxiv=r["arxiv"]))
    for r in subsets["all"]:
        if r["ame2020_value"]:
            res.append(dict(card_id=r["card_id"], nuclide=r["nuclide"], source="AME2020", model_keV=r["ame2020_value"],
                            measured_keV=r["value"], unc_keV=r["unc"],
                            model_minus_measured_keV=fmt(float(r["ame2020_value"]) - float(r["value"]), 1),
                            ame2020_estimated=r["ame2020_estimated"], in_fit_base="", arxiv=r["arxiv"]))
    cols = list(out[0].keys())
    with open(os.path.join(HERE, "scores_masses.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(out)
    with open(os.path.join(HERE, "residuals_masses.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(res[0].keys()))
        w.writeheader()
        w.writerows(res)

    # radii: one value per nuclide (smallest unc)
    rr = {}
    for r in csv.DictReader(open(os.path.join(HERE, "post2020_other.csv"))):
        if r["property"] != "charge_radius":
            continue
        if r["card_id"] not in rr or float(r["unc"]) < float(rr[r["card_id"]]["unc"]):
            rr[r["card_id"]] = r
    rsub = {"all": list(rr.values()), "new": [r for r in rr.values() if not r["prior_value"]]}
    rout = []
    for sname, rs in rsub.items():
        d = [float(r["prior_value"]) - float(r["value"]) for r in rs if r["prior_value"]]
        if d:
            rout.append(dict(source="Angeli-Marinova2013", subset=sname, n=len(d), rms_fm=fmt(rms(d), 4), mean_fm=fmt(st.mean(d), 4), n_missing=len(rs) - len(d)))
    for m in sorted(rch):
        for sname, rs in rsub.items():
            d = [rch[m][r["card_id"]] - float(r["value"]) for r in rs if r["card_id"] in rch[m]]
            rout.append(dict(source=m, subset=sname, n=len(d), rms_fm=fmt(rms(d), 4), mean_fm=fmt(st.mean(d), 4) if d else "", n_missing=len(rs) - len(d)))
    with open(os.path.join(HERE, "scores_radii.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rout[0].keys()))
        w.writeheader()
        w.writerows(rout)

    # drip line: post-2020 discoveries (sampler list) predicted bound?
    disc = os.path.join(HERE, "..", "..", "samples", "post-2020-discoveries.csv")
    dout = []
    if os.path.exists(disc):
        D = list(csv.DictReader(open(disc)))
        for m in sorted(me):
            tab = me[m]
            n = nb = nmiss = 0
            unbound = []
            for r in D:
                _, z, nn = r["card_id"].split("-")[:3]
                Z, N = int(z), int(nn)
                c = r["card_id"]
                # in-flight identification needs a lifetime >~ 100 ns: bound to 1n/2n (n-rich) or 1p (p-rich)
                if N > Z * 1.25:
                    k1, k2 = f"nuc-{Z}-{N-1}", f"nuc-{Z}-{N-2}"
                    if c in tab and k1 in tab and k2 in tab:
                        s1 = tab[k1] + DN - tab[c]
                        s2 = tab[k2] + 2 * DN - tab[c]
                        n += 1
                        if s1 > 0 and s2 > 0:
                            nb += 1
                        else:
                            unbound.append(f"{r['nuclide']}(Sn={s1:.0f},S2n={s2:.0f})")
                    else:
                        nmiss += 1
            if n:
                dout.append(dict(source=m, n_neutron_rich_discoveries=n, predicted_bound=nb, frac_bound=fmt(nb / n, 2),
                                 n_not_in_table=nmiss, predicted_unbound=" ".join(unbound)))
        with open(os.path.join(HERE, "scores_dripline.csv"), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(dout[0].keys()))
            w.writeheader()
            w.writerows(dout)
    # print summary
    print("source,subset,n,rms_keV,mean_keV,median_abs,rms_z,n_in_fit")
    for o in out:
        if o["subset"] in ("blind_clean", "was_est", "was_est_clean", "was_meas_clean"):
            print(o["source"], o["subset"], o["n"], o["rms_keV"], o["mean_keV"], o["median_abs_keV"], o["rms_z"], o["frac_within_1sigma"], o["n_in_fit_base"], sep=",")
    for o in rout:
        print(o["source"], o["subset"], o["n"], o["rms_fm"], o["mean_fm"], sep=",")


if __name__ == "__main__":
    main()
