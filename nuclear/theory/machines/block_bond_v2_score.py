#!/usr/bin/env python3
"""Score block-bond v2 (prereg nuclear/theory/results/block-bond-v2-prereg.md, commit 7d4878f) and write
the card JSON.  Reads the optimiser cache written by block_bond_v2_run.py (merged *.jsonl under --cache).

  python3 -B block_bond_v2_score.py --cache nuclear/theory/results/block-bond-v2-work
Stdlib only (numpy not needed here).
"""
import argparse
import csv
import glob
import json
import math
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import block_bond as bb  # noqa: E402

ROOT = bb.ROOT
BANDS, BAND_NAMES, band_of = bb.BANDS, bb.BAND_NAMES, bb.band_of
stats, fold_of, lstsq = bb.stats, bb.fold_of, bb.lstsq
DN, DH = 8071.31806, 7288.971064
PREREG = "nuclear/theory/results/block-bond-v2-prereg.md (commit 7d4878f)"
FAMS = ["aa", "N", "2N", "d", "3N"]
CALIB = {(2, 2), (3, 3), (3, 4), (4, 3), (4, 4), (4, 5), (5, 5), (6, 6), (6, 7), (6, 8), (7, 7)}
VARIANTS = ["BB2-0", "BB2-greedy", "BB2-ng15", "BB2-lin", "BB2-clamp", "BB2-s06", "BB2-s24", "BB2-dress"]


def load_cache(cdir):
    out = {}
    import gzip
    fns = sorted(glob.glob(os.path.join(cdir, "**", "*.jsonl"), recursive=True)
                 + glob.glob(os.path.join(cdir, "**", "*.jsonl.gz"), recursive=True))
    for fn in fns:
        v = os.path.basename(fn).split(".jsonl")[0]
        op = gzip.open if fn.endswith(".gz") else open
        for line in op(fn, "rt"):
            line = line.strip()
            if not line:
                continue
            try:
                d = json.loads(line)
            except json.JSONDecodeError:
                continue
            out.setdefault(v, {})[(d["Z"], d["N"])] = d
    return out


def feats(d):
    pr = d["parts"]
    f = {"aa": pr["alpha_alpha"] - pr["aa_coulomb_part"]}
    for k in ("N", "2N", "d", "3N"):
        f[k] = pr["imm_by_family"].get(k, 0.0)
    return f, d["E"] - sum(f.values())


def fit5(recs):
    act = [f for f in FAMS if sum(1 for r in recs if abs(r["feat"][f]) > 1e-9) >= 3]
    rows, ys = [], []
    for r in recs:
        rows.append([r["feat"][f] for f in act])
        ys.append(-r["B_ame"] - r["fixed"] - sum(r["feat"][f] for f in FAMS if f not in act))
    sol = lstsq(rows, ys)
    c = dict.fromkeys(FAMS, 1.0)
    c.update(zip(act, sol))
    return c, act


def b_fit(r, c):
    return -(r["fixed"] + sum(c[f] * r["feat"][f] for f in FAMS))


def q68(xs):
    return bb.ab.quantile(xs, 0.68) if xs else None


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default=os.path.join(ROOT, "nuclear/theory/results/block-bond-v2-work"))
    ap.add_argument("--outdir", default=os.path.join(ROOT, "nuclear/cards/data/derived"))
    ap.add_argument("--resdir", default=os.path.join(ROOT, "nuclear/theory/results"))
    a = ap.parse_args(argv)
    cache = load_cache(a.cache)
    meas, est, rad_meas = bb.load_truth()
    models, model_rad = bb.load_models()
    keys = json.load(open(os.path.join(a.cache, "keys.json")))
    main_ = cache["BB2-0"]
    print({v: len(d) for v, d in cache.items()}, file=sys.stderr)
    missing = [tuple(k) for k in keys["all"] if tuple(k) not in main_]
    print(f"BB2-0 missing {len(missing)} of {len(keys['all'])}", file=sys.stderr)

    # v1 per-nuclide
    v1 = {}
    with open(os.path.join(ROOT, "nuclear/theory/results/block-bond-residuals.csv")) as fh:
        for r in csv.DictReader(fh):
            v1[(int(r["Z"]), int(r["N"]))] = {"B_v1": float(r["B_bb0_MeV"]) if r["B_bb0_MeV"] else None,
                                             "B_v1fitH": float(r["B_fitH_oos_MeV"]) if r["B_fitH_oos_MeV"] else None}

    recs = {}
    for k, d in main_.items():
        z, n = k
        f, fixed = feats(d)
        recs[k] = {"Z": z, "N": n, "A": z + n, "cid": f"nuc-{z}-{n}", "d": d, "feat": f, "fixed": fixed,
                   "B_bb2": -d["E"], "B_lat": -d["E_lattice"], "B_greedy0": -d["E_greedy"],
                   "B_ame": meas.get(k), "B_est": est.get(k), "r_bb2": d["r_E"], "r_meas": rad_meas.get(k),
                   "label": bb.label(d["na"], d["blocks"])}
        recs[k].update(v1.get(k, {"B_v1": None, "B_v1fitH": None}))
        for v in VARIANTS[1:]:
            dv = cache.get(v, {}).get(k)
            recs[k]["B_" + v] = -dv["E"] if dv else None
            recs[k]["Blat_" + v] = -dv["E_lattice"] if dv else None
        recs[k]["B_ldg4"] = bb.ld_eval([bb.LD_G4[x] for x in ("volume", "surface", "asymmetry", "coulomb", "pairing")],
                                       z + n, z)
    M = [r for r in recs.values() if r["B_ame"] is not None]
    print(f"measured with BB2-0: {len(M)} of {len(meas)}", file=sys.stderr)

    # ---------------- fits (split H, split R, all)
    fits = {}
    for f in (0, 1):
        tr = [r for r in M if fold_of(r["cid"]) != f]
        c, act = fit5(tr)
        ldc = bb.ld_fit(tr)
        fits[f"H{f}"] = {"c": c, "active": act, "ld": ldc, "n_train": len(tr)}
        for r in M:
            if fold_of(r["cid"]) == f:
                r["B_fitH"] = b_fit(r, c)
                r["B_ldH"] = bb.ld_eval(ldc, r["A"], r["Z"])
    trR = [r for r in M if r["A"] <= 40]
    cR, actR = fit5(trR)
    ldR = bb.ld_fit(trR)
    fits["R"] = {"c": cR, "active": actR, "ld": ldR, "n_train": len(trR)}
    cA, actA = fit5(M)
    ldA = bb.ld_fit(M)
    fits["all"] = {"c": cA, "active": actA, "ld": ldA, "n_train": len(M)}
    for r in recs.values():
        r["B_fitR"] = b_fit(r, cR)
        r["B_ldR"] = bb.ld_eval(ldR, r["A"], r["Z"])
        r["B_fit"] = b_fit(r, cA)
        r["B_ld"] = bb.ld_eval(ldA, r["A"], r["Z"])

    def table(sel, col, ref="B_ame"):
        out = {}
        for bi, name in [(None, "all")] + list(enumerate(BAND_NAMES)):
            res = [r[col] - r[ref] for r in sel if (bi is None or band_of(r["A"]) == bi)
                   and r.get(col) is not None and r.get(ref) is not None]
            out[name] = stats(res)
        return out

    metrics = {"prereg": PREREG, "counts": {v: len(d) for v, d in cache.items()}}
    cols = ["B_bb2", "B_lat", "B_v1", "B_ldg4", "B_fitH", "B_ldH", "B_v1fitH"] + ["B_" + v for v in VARIANTS[1:]]
    metrics["all_measured"] = {c: table(M, c) for c in cols}
    heavy = [r for r in M if r["A"] > 40]
    metrics["splitR_test_A>40"] = {c: table(heavy, c) for c in ("B_bb2", "B_v1", "B_ldg4", "B_fitR", "B_ldR")}
    metrics["splitR_train_A<=40"] = {c: table(trR, c) for c in ("B_bb2", "B_fitR", "B_ldR")}
    light = [r for r in M if r["A"] <= 19 and (r["Z"], r["N"]) not in CALIB]
    metrics["light_A<=19_without_calibration"] = {c: stats([r[c] - r["B_ame"] for r in light])
                                                  for c in ("B_bb2", "B_v1", "B_ldg4", "B_ldH")}
    # variants on the variants set (same nuclides for all)
    vs = [r for r in M if all(r.get("B_" + v) is not None for v in VARIANTS[1:])]
    metrics["variants_same_set"] = {"n": len(vs), **{c: table(vs, c) for c in ["B_bb2"] + ["B_" + v for v in VARIANTS[1:]]}}
    # post hoc (not preregistered): lattice-only optimum of every variant, i.e. before the continuous
    # relaxation that lets alpha pairs collapse through V_text's soft core
    metrics["variants_same_set_lattice_only_POSTHOC"] = {"n": len(vs), "B_lat": table(vs, "B_lat"),
                                                         **{"Blat_" + v: table(vs, "Blat_" + v) for v in VARIANTS[1:]}}
    # alpha-alpha core collapse (V_text core is soft, <= 10.1 MeV; prereg has no alpha-alpha steric term)
    def min_aa(d):
        P = [x for k_, x in zip(d["kinds"], d["X"]) if k_ == "a"]
        best = 99.0
        for i in range(len(P)):
            for j in range(i):
                best = min(best, math.dist(P[i], P[j]))
        return best
    col = {}
    mk = {(r["Z"], r["N"]) for r in M}
    for v, tab in cache.items():
        mins = [min_aa(d) for k, d in tab.items() if k in mk]
        if mins:
            col[v] = {"n": len(mins), "min_aa_lt_3fm": sum(x < 3.0 for x in mins), "min_aa_lt_2fm": sum(x < 2.0 for x in mins),
                      "min_aa_lt_1fm": sum(x < 1.0 for x in mins)}
    metrics["alpha_alpha_collapse_measured"] = col
    # immersion per non-alpha block, heavy nuclei
    per = {}
    for r in M:
        if r["A"] >= 200:
            for kk, sg in zip(r["d"]["kinds"], r["d"]["Sigma"]):
                if kk != "a":
                    per.setdefault(kk, []).append(sg)
    metrics["Sigma_nonalpha_A>=200"] = {k: {"n": len(v), "mean": statistics.mean(v), "max": max(v)} for k, v in per.items()}

    # optimiser residual
    chk = cache.get("BB2-0-check", {})
    dd = [(-chk[k]["E"]) - recs[k]["B_bb2"] for k in chk if k in recs]
    metrics["optimiser_check"] = {"n": len(dd), "mean_gain_MeV": statistics.mean(dd) if dd else None,
                                  "max_gain_MeV": max(dd) if dd else None,
                                  "rms_MeV": math.sqrt(sum(x * x for x in dd) / len(dd)) if dd else None}
    metrics["geometry_gain"] = {
        "anneal_vs_greedy_MeV": stats([r["B_lat"] - r["B_greedy0"] for r in M]),
        "relax_vs_lattice_MeV": stats([r["B_bb2"] - r["B_lat"] for r in M])}

    # neutron excess
    def nz_bins(col):
        bins = [(-999, -1, "<0"), (0, 9, "0-9"), (10, 19, "10-19"), (20, 29, "20-29"), (30, 39, "30-39"), (40, 999, ">=40")]
        out = {}
        for lo, hi, nm in bins:
            out[nm] = stats([r[col] - r["B_ame"] for r in M if lo <= r["N"] - r["Z"] <= hi and r.get(col) is not None])
        sel = [r for r in M if r["A"] >= 20 and r.get(col) is not None]
        xs = [((r["N"] - r["Z"]) / r["A"]) ** 2 * r["A"] for r in sel]
        ys = [r[col] - r["B_ame"] for r in sel]
        mx, my = statistics.mean(xs), statistics.mean(ys)
        out["slope_vs_I2A_MeV"] = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
        return out
    metrics["neutron_excess"] = {c: nz_bins(c) for c in ("B_bb2", "B_fitH", "B_v1", "B_ldg4", "B_ldH")}
    magic = {2, 8, 20, 28, 50, 82, 126}

    def gs(col, pred):
        return stats([r[col] - r["B_ame"] for r in M if pred(r) and r.get(col) is not None])
    metrics["diagnostics"] = {c: {
        "even-even": gs(c, lambda r: r["Z"] % 2 == 0 and r["N"] % 2 == 0),
        "odd-A": gs(c, lambda r: r["A"] % 2 == 1),
        "odd-odd": gs(c, lambda r: r["Z"] % 2 == 1 and r["N"] % 2 == 1),
        "N=Z": gs(c, lambda r: r["Z"] == r["N"]),
        "magic Z or N (A>40)": gs(c, lambda r: r["A"] > 40 and (r["Z"] in magic or r["N"] in magic)),
        "non-magic (A>40)": gs(c, lambda r: r["A"] > 40 and not (r["Z"] in magic or r["N"] in magic)),
        "has t": gs(c, lambda r: "t" in r["d"]["blocks"]),
        "has h": gs(c, lambda r: "h" in r["d"]["blocks"]),
        "has d": gs(c, lambda r: "d" in r["d"]["blocks"]),
        "has n or p": gs(c, lambda r: "n" in r["d"]["blocks"] or "p" in r["d"]["blocks"]),
    } for c in ("B_bb2", "B_fitH")}
    # energy budget on selected nuclei
    budget = {}
    for z, n in [(8, 8), (20, 20), (20, 28), (28, 28), (50, 82), (82, 126), (92, 146)]:
        r = recs.get((z, n))
        if r:
            budget[f"{z}-{n}"] = {"B_bb2": r["B_bb2"], "B_ame": r["B_ame"], "parts": r["d"]["parts"],
                                  "r_bb2": r["r_bb2"], "r_meas": r["r_meas"],
                                  "Sigma_nonalpha_mean": (statistics.mean([s for s, kk in zip(r["d"]["Sigma"], r["d"]["kinds"]) if kk != "a"])
                                                          if any(kk != "a" for kk in r["d"]["kinds"]) else None)}
    metrics["energy_budget"] = budget

    # model comparators on identical sets
    mt = {}
    for src, tab in sorted(models.items()):
        sel = [r for r in M if (r["Z"], r["N"]) in tab]
        if not sel:
            continue
        for r in sel:
            r["_m"] = tab[(r["Z"], r["N"])][0]
        mt[src] = {"model": table(sel, "_m")["all"], "bb2_same": table(sel, "B_bb2")["all"],
                   "fitH_same": table(sel, "B_fitH")["all"], "ldH_same": table(sel, "B_ldH")["all"],
                   "v1_same": table(sel, "B_v1")["all"]}
        oof = [r for r in sel if not tab[(r["Z"], r["N"])][1]]
        if any(v[1] for v in tab.values()):
            mt[src]["n_out_of_fit"] = len(oof)
            mt[src]["model_oof"] = table(oof, "_m")["all"]
            mt[src]["fitH_oof"] = table(oof, "B_fitH")["all"]
            mt[src]["bb2_oof"] = table(oof, "B_bb2")["all"]
        for r in sel:
            del r["_m"]
    metrics["models_same_sets"] = mt
    metrics["fits"] = {k: {"c": {f: round(v["c"][f], 4) for f in FAMS}, "active": v["active"],
                           "ld": [round(x, 4) for x in v["ld"]], "n_train": v["n_train"]} for k, v in fits.items()}

    # uncertainties: cross-fold q68 per band
    def unc_tab(col):
        u = {}
        for f in (0, 1):
            for bi in range(len(BANDS)):
                src = [abs(r[col] - r["B_ame"]) for r in M if band_of(r["A"]) == bi and fold_of(r["cid"]) != f]
                u[(f, bi)] = q68(src)
        allb = [q68([abs(r[col] - r["B_ame"]) for r in M if band_of(r["A"]) == bi]) for bi in range(len(BANDS))]
        cov = {}
        for bi, nm in enumerate(BAND_NAMES):
            cov[nm] = []
            for f in (0, 1):
                dst = [abs(r[col] - r["B_ame"]) for r in M if band_of(r["A"]) == bi and fold_of(r["cid"]) == f]
                cov[nm].append(sum(x <= u[(f, bi)] for x in dst) / len(dst) if dst else None)
        return u, allb, cov
    u0, u0all, cov0 = unc_tab("B_bb2")
    uF, uFall, covF = unc_tab("B_fitH")
    metrics["unc_q68_MeV"] = {"BB2-0": {"cross_fold": {f"fold{f}:{BAND_NAMES[b]}": v for (f, b), v in u0.items()},
                                        "all": dict(zip(BAND_NAMES, u0all)), "coverage": cov0},
                              "BB2-fit": {"cross_fold": {f"fold{f}:{BAND_NAMES[b]}": v for (f, b), v in uF.items()},
                                          "all": dict(zip(BAND_NAMES, uFall)), "coverage": covF}}

    # agreement with estimated / beyond
    E = [r for r in recs.values() if r["B_est"] is not None]
    agree = {"vs_AME#": {c: table(E, c, "B_est")["all"] for c in ("B_bb2", "B_fit", "B_v1", "B_ld")}}
    for src in ("model:WS4", "model:FRDM2012"):
        tab = models.get(src, {})
        bz = [recs[tuple(k)] for k in keys["beyond"] if tuple(k) in recs and tuple(k) in tab]
        for r in bz:
            r["_m"] = tab[(r["Z"], r["N"])][0]
        agree[f"beyond_vs_{src}"] = {c: table(bz, c, "_m")["all"] for c in ("B_bb2", "B_fit", "B_v1", "B_ld")}
        for r in bz:
            del r["_m"]
    metrics["agreement_estimated_and_beyond"] = agree

    # ---------------- radii
    RM = [r for r in recs.values() if r["r_meas"] is not None and r["r_bb2"] is not None]
    for f in (0, 1):
        tr = [r for r in RM if fold_of(r["cid"]) != f]
        r0 = sum(r["r_meas"] * r["A"] ** (1 / 3) for r in tr) / sum(r["A"] ** (2 / 3) for r in tr)
        for r in RM:
            if fold_of(r["cid"]) == f:
                r["r_a13"] = r0 * r["A"] ** (1 / 3)
    v1r = {}
    with open(os.path.join(ROOT, "nuclear/theory/results/block-bond-residuals.csv")) as fh:
        for r in csv.DictReader(fh):
            if r["r_bb_fm"]:
                v1r[(int(r["Z"]), int(r["N"]))] = float(r["r_bb_fm"])
    for r in RM:
        r["r_v1"] = v1r.get((r["Z"], r["N"]))
    rad = {"bb2": table(RM, "r_bb2", "r_meas"), "v1": table(RM, "r_v1", "r_meas"),
           "r0A13_refit_H": table(RM, "r_a13", "r_meas"),
           "bb2_rel_median": statistics.median((r["r_bb2"] - r["r_meas"]) / r["r_meas"] for r in RM)}
    for src, tab in sorted(model_rad.items()):
        sel = [r for r in RM if (r["Z"], r["N"]) in tab]
        if sel:
            rad[src] = {"model": stats([tab[(r["Z"], r["N"])] - r["r_meas"] for r in sel])["rms"],
                        "bb2_same": stats([r["r_bb2"] - r["r_meas"] for r in sel])["rms"], "n": len(sel)}
    runc = {}
    for f in (0, 1):
        for bi in range(len(BANDS)):
            runc[(f, bi)] = q68([abs(r["r_bb2"] - r["r_meas"]) for r in RM if band_of(r["A"]) == bi and fold_of(r["cid"]) != f])
    runc_all = [q68([abs(r["r_bb2"] - r["r_meas"]) for r in RM if band_of(r["A"]) == bi]) for bi in range(len(BANDS))]
    metrics["radius_fm"] = rad

    # ---------------- post-2020 blind masses, radii, drip line
    P = os.path.join(ROOT, "nuclear/cards/data/post2020")
    sys.path.insert(0, os.path.join(P, "scripts"))
    import score as sc  # noqa: E402  (functions only; its files are not rewritten)
    rows = [r for r in csv.DictReader(open(os.path.join(P, "post2020_masses.csv"))) if r["scoring_pick"] == "1"]
    odd = ("gs_reassigned", "derived_via", "unbound_resonance", "isomer_admixture")
    blind = [r for r in rows if "likely_in_ame2020" not in r["flags"] and r["ame2020_value"]]
    subsets = {"blind_clean": [r for r in blind if not any(o in r["flags"] for o in odd)],
               "was_est": [r for r in rows if r["ame2020_estimated"] == "1"],
               "was_meas_clean": [r for r in rows if r["ame2020_estimated"] == "0" and "likely_in_ame2020" not in r["flags"]
                                  and not any(o in r["flags"] for o in odd)]}

    def me_tab(col):
        t = {}
        for r in recs.values():
            if r.get(col) is not None:
                t[r["cid"]] = r["Z"] * DH + r["N"] * DN - r[col] * 1000.0
        return t
    p20 = {}
    tabs = {"BB2-0": me_tab("B_bb2"), "BB2-fit(all-data)": me_tab("B_fit"), "LD-refit(all-data)": me_tab("B_ld"),
            "Geant4-LD": me_tab("B_ldg4")}
    for v in VARIANTS[1:]:
        tabs[v] = me_tab("B_" + v)
    for nm, tab in tabs.items():
        p20[nm] = {}
        for sn, rs in subsets.items():
            d = [tab[r["card_id"]] - float(r["value"]) for r in rs if r["card_id"] in tab]
            p20[nm][sn] = {"n": len(d), "rms_keV": sc.rms(d) if d else None, "mean_keV": statistics.mean(d) if d else None,
                           "n_missing": len(rs) - len(d)}
    comp = {}
    with open(os.path.join(P, "scores_masses.csv")) as fh:
        for r in csv.DictReader(fh):
            if r["subset"] in subsets:
                comp.setdefault(r["source"], {})[r["subset"]] = {"n": int(r["n"]), "rms_keV": float(r["rms_keV"]) if r["rms_keV"] else None,
                                                                 "mean_keV": float(r["mean_keV"]) if r["mean_keV"] else None}
    metrics["post2020_masses"] = {"v2": p20, "comparators_scores_masses_csv": comp}
    # post-2020 radii
    rr = {}
    for r in csv.DictReader(open(os.path.join(P, "post2020_other.csv"))):
        if r["property"] == "charge_radius" and (r["card_id"] not in rr or float(r["unc"]) < float(rr[r["card_id"]]["unc"])):
            rr[r["card_id"]] = r
    byc = {r["cid"]: r for r in recs.values()}
    d = [byc[c]["r_bb2"] - float(r["value"]) for c, r in rr.items() if c in byc and byc[c]["r_bb2"]]
    metrics["post2020_radii"] = {"n": len(d), "rms_fm": sc.rms(d) if d else None, "mean_fm": statistics.mean(d) if d else None}
    # drip line (score.py conventions)
    disc = list(csv.DictReader(open(os.path.join(ROOT, "nuclear/cards/samples/post-2020-discoveries.csv"))))
    skip = set()
    with open(os.path.join(P, "scores_dripline_skipped.csv")) as fh:
        for r in csv.DictReader(fh):
            skip.add(r["card_id"])
    drip = {}
    for nm in ("BB2-0", "BB2-fit(all-data)", "LD-refit(all-data)"):
        tab = tabs[nm]
        b_n = b_s = b_t = u_n = u_h = 0
        miss_b, miss_u, na = [], [], []
        for r in disc:
            c = r["card_id"]
            if c in skip:
                continue
            _, z, n = c.split("-")[:3]
            Z, N = int(z), int(n)
            nr = sc.neutron_rich(Z, N)
            if r["observation"].startswith("unbound"):
                chans = [(0, k) for k in range(1, 5)] if nr else [(k, 0) for k in range(1, 5)]
                ss = [x for x in (sc.sep(tab, Z, N, dz, dn) for dz, dn in chans) if x is not None]
                if not ss:
                    na.append(r["nuclide"]); continue
                u_n += 1
                if min(ss) < 0:
                    u_h += 1
                else:
                    miss_u.append(f"{r['nuclide']}(minS={min(ss):.0f})")
            else:
                chans = [(0, 1), (0, 2)] if nr else [(1, 0), (2, 0)]
                ss = [sc.sep(tab, Z, N, dz, dn) for dz, dn in chans]
                if any(x is None for x in ss):
                    na.append(r["nuclide"]); continue
                b_n += 1
                ok_s = min(ss) > 0
                ok_t = ok_s if nr else min(ss) > -sc.P_TOL
                b_s += ok_s
                b_t += ok_t
                if not ok_t:
                    miss_b.append(f"{r['nuclide']}(minS={min(ss):.0f})")
        drip[nm] = {"n_bound": b_n, "bound_ok_strict": b_s, "bound_ok_tolerant": b_t, "n_unbound": u_n,
                    "unbound_predicted_unbound": u_h, "n_not_computable": len(na),
                    "bound_misses": miss_b, "unbound_misses": miss_u}
    dc = {}
    with open(os.path.join(P, "scores_dripline.csv")) as fh:
        for r in csv.DictReader(fh):
            dc[r["source"]] = {k: r[k] for k in ("n_bound", "bound_ok_strict", "bound_ok_tolerant", "n_unbound",
                                                 "unbound_predicted_unbound", "n_not_computable")}
    metrics["dripline"] = {"v2": drip, "comparators_scores_dripline_csv": dc}
    # neutron drip line position: last bound even N per even Z (S_2n > 0), BB2-0 vs WS4
    ws4 = models.get("model:WS4", {})
    dl = {}
    for Z in (8, 10, 20, 28, 40, 50, 82):
        last = None
        for N in range(Z, 3 * Z + 60, 2):
            a_, b_ = recs.get((Z, N)), recs.get((Z, N - 2))
            if a_ and b_ and a_["B_bb2"] - b_["B_bb2"] > 0:
                last = N
            elif a_ and b_:
                break
        lastw = None
        for N in range(Z, 3 * Z + 60, 2):
            if (Z, N) in ws4 and (Z, N - 2) in ws4:
                if ws4[(Z, N)][0] - ws4[(Z, N - 2)][0] > 0:
                    lastw = N
                else:
                    break
        dl[Z] = {"BB2-0_last_bound_N_in_table": last, "WS4_last_bound_N": lastw,
                 "max_N_in_table": max((n for (z, n) in recs if z == Z), default=None)}
    metrics["neutron_dripline_S2n"] = dl

    # ---------------- outputs
    os.makedirs(a.resdir, exist_ok=True)
    with open(os.path.join(a.resdir, "block-bond-v2-metrics.json"), "w") as fh:
        json.dump(metrics, fh, indent=1, default=lambda x: None)
        fh.write("\n")
    ks = sorted(recs)
    cols_csv = ["Z", "N", "A", "partition", "status", "B_ame_MeV", "B_ame_est_MeV", "B_bb2_MeV", "dB_bb2", "B_lattice_MeV",
                "B_greedy_start_MeV", "dB_fitH", "B_fit_all_MeV", "dB_v1", "dB_ldg4", "dB_ldH"] + \
               [f"dB_{v}" for v in VARIANTS[1:]] + ["E_alpha_alpha", "E_coulomb_other", "E_immersion", "E_steric",
                                                    "r_bb2_fm", "r_meas_fm", "dr_bb2"]
    with open(os.path.join(a.resdir, "block-bond-v2-residuals.csv"), "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(cols_csv)
        for k in ks:
            r = recs[k]
            st = "measured" if r["B_ame"] is not None else ("estimated" if r["B_est"] is not None else "beyond")
            fx = lambda v, p=3: "" if v is None else f"{v:.{p}f}"
            dd_ = lambda c: "" if r.get(c) is None or r["B_ame"] is None else f"{r[c] - r['B_ame']:.3f}"
            pr = r["d"]["parts"]
            w.writerow([r["Z"], r["N"], r["A"], r["label"], st, fx(r["B_ame"]), fx(r["B_est"]), fx(r["B_bb2"]), dd_("B_bb2"),
                        fx(r["B_lat"]), fx(r["B_greedy0"]), dd_("B_fitH"), fx(r["B_fit"]), dd_("B_v1"), dd_("B_ldg4"), dd_("B_ldH")]
                       + [dd_("B_" + v) for v in VARIANTS[1:]]
                       + [fx(pr["alpha_alpha"]), fx(pr["coulomb_other"]), fx(pr["immersion"]), fx(pr["steric"]),
                          fx(r["r_bb2"], 4), fx(r["r_meas"], 4),
                          "" if r["r_bb2"] is None or r["r_meas"] is None else f"{r['r_bb2'] - r['r_meas']:.4f}"])
    pan = lambda col: {(r["Z"], r["N"]): r[col] - r["B_ame"] for r in M if r.get(col) is not None}
    bb.residual_png(os.path.join(a.resdir, "block-bond-v2-residuals.png"),
                    [pan("B_bb2"), pan("B_fitH"), pan("B_ldH")], vmax=20.0)

    # ---------------- card JSON (schema section 7)
    common = ["A1", "A2", "A8", "A11", "A12", "A27", "A29", "A-AG-2"] + [f"A-BB2-{i}" for i in range(1, 12)]
    v0, vf, vr, vg = {}, {}, {}, {}
    for k in ks:
        r = recs[k]
        bi = band_of(r["A"])
        if bi is None:
            continue
        f = fold_of(r["cid"])
        if r["B_ame"] is not None:
            u, uf = u0[(f, bi)], uF[(f, bi)]
            uprov = f"q68 band {BAND_NAMES[bi]}, other H fold"
        else:
            u, uf = u0all[bi], uFall[bi]
            uprov = f"q68 band {BAND_NAMES[bi]}, all measured"
        v0[r["cid"]] = {"value": round(r["B_bb2"] / r["A"] * 1000, 1), "unc": round(u / r["A"] * 1000, 1), "unit": "keV",
                        "in_fit": False, "unc_calibrated": False, "unc_source": uprov}
        if r["B_ame"] is not None:
            vf[r["cid"]] = {"value": round(r["B_fitH"] / r["A"] * 1000, 1), "unc": round(uf / r["A"] * 1000, 1), "unit": "keV",
                            "in_fit": False, "unc_calibrated": False, "fit_fold": f"trained on H fold {1 - f}",
                            "unc_source": uprov}
        else:
            vf[r["cid"]] = {"value": round(r["B_fit"] / r["A"] * 1000, 1), "unc": round(uf / r["A"] * 1000, 1), "unit": "keV",
                            "in_fit": False, "unc_calibrated": False, "fit_fold": "all measured (card has no measured mass)",
                            "unc_source": uprov}
        if r["r_bb2"] is not None:
            ru = runc[(f, bi)] if r["r_meas"] is not None else runc_all[bi]
            vr[r["cid"]] = {"value": round(r["r_bb2"], 4), "unc": round(ru, 4) if ru else None, "unit": "fm",
                            "in_fit": False, "unc_calibrated": False}
        g = {"value": f"{r['label']}; annealed fcc d0=3.90 fm + relaxed", "unc": None, "unit": ""}
        if r["B_ame"] is not None or r["B_est"] is not None:
            g["blocks"] = [[kk] + x for kk, x in zip(r["d"]["kinds"], r["d"]["X"])]
        vg[r["cid"]] = g

    def jdoc(stem, prop, lab, vals, audit, assumptions):
        doc = {"machine": stem, "property": prop, "upstream_rev": bb.UPSTREAM_REV, "assumptions": assumptions,
               "label": lab, "audit": audit, "values": vals}
        os.makedirs(a.outdir, exist_ok=True)
        with open(os.path.join(a.outdir, stem + ".json"), "w", encoding="utf-8") as fh:
            if stem.endswith("geometry"):
                json.dump(doc, fh, separators=(",", ":"))
            else:
                json.dump(doc, fh, indent=1)
            fh.write("\n")
    split = "2-fold hash split H (sha256('nuc-Z-N')[0] % 2): measured cards get unc from the other fold's residuals"
    jdoc("block-bond-v2-binding", "binding_energy_per_nucleon", "derived", v0,
         {"prereg": PREREG, "fitted_parameters": 0, "split": split,
          "unc": "per A band q68 of |B_model - B_AME| (MeV) over the other H fold (measured cards) or all measured (others), / A",
          "metrics_all_measured_MeV": metrics["all_measured"]["B_bb2"]["all"],
          "calibration": "chi1/chi2 from NG's own light-nucleus energies (prereg 3.4); no measured mass enters a value"},
         common)
    jdoc("block-bond-v2-fit-binding", "binding_energy_per_nucleon", "derived", vf,
         {"prereg": PREREG, "fitted_parameters": 5, "split": split,
          "fit": metrics["fits"],
          "note": ("5 scale factors fitted to AME2020 masses. Every measured card carries its split-H out-of-sample value "
                   "(the fit never saw that card's mass), so per value in_fit=false (A-BB2-11). Cards without a measured "
                   "mass use the all-data fit. The machine as a whole is mass-fitted: compare with k=5 models."),
          "metrics_splitH_oos_MeV": metrics["all_measured"]["B_fitH"]["all"]},
         common + ["A-BB2-11"])
    jdoc("block-bond-v2-radius", "charge_radius", "derived", vr,
         {"prereg": PREREG, "fitted_parameters": 0, "split": split, "metrics_fm": rad["bb2"]["all"]},
         common + ["A16", "A30", "A-BB-5"])
    jdoc("block-bond-v2-geometry", "cluster_geometry", "derived", vg,
         {"prereg": PREREG, "coords": "blocks = [kind, x, y, z] fm, centre-of-mass frame; AME nuclides only"}, common)
    print(json.dumps({"all": metrics["all_measured"]["B_bb2"]["all"], "fitH": metrics["all_measured"]["B_fitH"]["all"]}),
          file=sys.stderr)
    return metrics


if __name__ == "__main__":
    main()
