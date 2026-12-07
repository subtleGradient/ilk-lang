#!/usr/bin/env python3
"""Scorer for the trinucleon charge form factor (FINAL.md section 1; prereg trinucleon-ff-prereg.md).

Predictors per isotope (3H, 3He), each scored on |F| against Collard et al. HEPL-336 Table II:
  model      : trinucleon_ff.py --phase score, F_primary (M03 c_gs, lab coords, M01 free Sachs)
  gauss      : exp(-q^2 R^2/6),      R^2 = the model's own slope radius r2_ch_slope
  dipole     : (1 + q^2 R^2/12)^-2,  same R^2
  argonne    : Argonne AV18+UX VMC densities (17-Dec-12), each species normalised to one
               nucleon, folded with M01 kelly_empirical_sachs (M01 L2069-2080):
               F = [Z G_Ep^K rho_p(q) + N G_En^K rho_n(q)] / Z, rho_s(q) = sum rho j0(qr) r^2 / sum rho r^2
               (midpoint sums on the published 0.1 fm bins = the file's own TOTINT)
Diagnostics (never rescue a primary miss): M03 proton contraction, its neutron extension,
model x Kelly, Argonne x M01-free.

Stop rule (each isotope must satisfy all three, else STOP):
  C1 all-row median |rel err| < 0.15 and below both gauss and dipole
  C2 all-row mean |F - F_exp| < 0.05
  C3 median |rel err| <= 0.25 on resolved rows q > 1.75 fm^-1 with F_exp/sigma > 3
Practical promotion additionally: model all-row median < argonne all-row median, each isotope.

    python3 trinucleon_ff_score.py --ng DIR --collard CSV --argonne-dir DIR [--model score.json] --out X.json
Without --model only the argonne comparator is scored (allowed before the preregistration).
"""
import argparse
import csv
import importlib.util
import json
import math
import os
import statistics

ISO = {"3H": {"Z": 1, "N": 2, "col": "h3", "dens": "argonne-av18ux-h3.density"},
       "3He": {"Z": 2, "N": 1, "col": "he3", "dens": "argonne-av18ux-he3.density"}}
Q_RESOLVED = 1.75


def read_collard(path):
    rows = []
    with open(path) as fh:
        for r in csv.DictReader(line for line in fh if not line.startswith("#")):
            if r["prereg_row"] == "1":
                rows.append({k: float(v) for k, v in r.items()})
    assert len(rows) == 10, len(rows)
    return rows


def read_density(path):
    """First table only (total proton / neutron densities). The file goes on with spin-resolved
    tables (RHORP{D,U}T, RHORN{D,U}T ...) on the same R grid, which must not be appended."""
    pts, started = [], False
    for line in open(path):
        p = line.split()
        if len(p) == 5:
            try:
                pts.append(tuple(float(x) for x in p))
                started = True
                continue
            except ValueError:
                pass
        if started and p and p[0] == "R":
            break
    assert len(pts) == 201 and abs(pts[0][0] - 0.05) < 1e-9 and abs(pts[-1][0] - 20.05) < 1e-9
    return pts  # (r, rho_p, drho_p, rho_n, drho_n)


def header_norms(path, pts):
    """Reproduce the file's own '4*PI*TOTINT(rho r^2)' lines with the 0.1 fm midpoint sum."""
    want = [float(line.split("=")[1]) for line in open(path) if line.startswith("4*PI*TOTINT(RHO")]
    got = [4.0 * math.pi * 0.1 * sum(r[c] * r[0] ** 2 for r in pts) for c in (1, 3)]
    assert all(abs(g - w) < 2e-3 * w for g, w in zip(got, want)), (got, want)
    return got, want


def fold(pts, q, col):
    num = den = 0.0
    for row in pts:
        r, rho = row[0], row[col]
        j0 = math.sin(q * r) / (q * r) if q * r > 0 else 1.0
        num += rho * j0 * r * r
        den += rho * r * r
    return num / den


def metrics(pred, rows, col):
    rel, ab, res_rel, pulls = [], [], [], []
    for p, r in zip(pred, rows):
        fe, sg = r[f"fch_{col}"], r[f"dfch_{col}"]
        d = abs(p) - fe
        rel.append(abs(d) / fe)
        ab.append(abs(d))
        pulls.append(d / sg)
        if math.sqrt(r["q2_fm2"]) > Q_RESOLVED and fe / sg > 3.0:
            res_rel.append(abs(d) / fe)
    return {"median_abs_rel": statistics.median(rel), "mean_abs": sum(ab) / len(ab),
            "median_abs_rel_resolved": statistics.median(res_rel), "n_resolved": len(res_rel),
            "rel": rel, "pulls": pulls, "pred": list(pred)}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--ng", required=True)
    ap.add_argument("--collard", required=True)
    ap.add_argument("--argonne-dir", required=True)
    ap.add_argument("--model")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    spec = importlib.util.spec_from_file_location(
        "m01", os.path.join(a.ng, "trefoil_01_part1_hadron_and_static_suite.py"))
    m01 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m01)
    hbarc = m01.HBAR_C / 1000.0
    rows = read_collard(a.collard)
    model = json.load(open(a.model)) if a.model else None
    out = {"collard_rows_q2": [r["q2_fm2"] for r in rows], "isotopes": {}}
    for name, iso in ISO.items():
        z, n, col = iso["Z"], iso["N"], iso["col"]
        pts = read_density(os.path.join(a.argonne_dir, iso["dens"]))
        norms_got, norms_file = header_norms(os.path.join(a.argonne_dir, iso["dens"]), pts)
        preds = {"argonne": [], "diag_argonne_x_free": []}
        for k, r in enumerate(rows):
            q = math.sqrt(r["q2_fm2"])
            gep, _, gen = m01.kelly_empirical_sachs((hbarc * q) ** 2)
            fp, fn = fold(pts, q, 1), fold(pts, q, 3)
            preds["argonne"].append((z * gep * fp + n * gen * fn) / z)
            if model:
                mr = model["isotopes"][name]["rows"][k]
                assert abs(mr["q2_fm2"] - r["q2_fm2"]) < 1e-12
                preds["diag_argonne_x_free"].append(
                    (z * mr["GEp_free"] * fp + n * mr["GEn_free"] * fn) / z)
        res = {}
        if model:
            mi = model["isotopes"][name]
            r2 = mi["r2_ch_slope"]
            preds["model"] = [m["F_primary"] for m in mi["rows"]]
            preds["gauss"] = [math.exp(-r["q2_fm2"] * r2 / 6.0) for r in rows]
            preds["dipole"] = [(1.0 + r["q2_fm2"] * r2 / 12.0) ** -2 for r in rows]
            for d in ("diag_F_contract_p", "diag_F_contract_pn", "diag_F_model_kelly"):
                preds[d] = [m[d] for m in mi["rows"]]
        else:
            del preds["diag_argonne_x_free"]
        for key, p in preds.items():
            res[key] = metrics(p, rows, col)
        if model:
            mm, g, d, ar = res["model"], res["gauss"], res["dipole"], res["argonne"]
            c1 = mm["median_abs_rel"] < 0.15 and mm["median_abs_rel"] < g["median_abs_rel"] \
                and mm["median_abs_rel"] < d["median_abs_rel"]
            c2 = mm["mean_abs"] < 0.05
            c3 = mm["median_abs_rel_resolved"] <= 0.25
            res["verdict"] = {"C1": c1, "C2": c2, "C3": c3, "screen_pass": c1 and c2 and c3,
                              "beats_argonne": mm["median_abs_rel"] < ar["median_abs_rel"]}
        res["argonne_norms"] = {"midpoint_sum": norms_got, "file_header": norms_file}
        out["isotopes"][name] = res
    if model:
        v = [out["isotopes"][k]["verdict"] for k in ISO]
        out["verdict"] = {"screen_pass_both": all(x["screen_pass"] for x in v),
                          "promotion_both": all(x["screen_pass"] and x["beats_argonne"] for x in v)}
        # FINAL.md s1 "Stop unless ... A pass earns ... transfer to 4He": the pass is the
        # three-criterion screen on both isotopes; practical promotion is separate (prereg s5)
        out["verdict"]["he4_transfer_earned"] = out["verdict"]["screen_pass_both"]
    with open(a.out, "w") as fh:
        json.dump(out, fh, indent=1)
    for name in ISO:
        for key, m in out["isotopes"][name].items():
            if key in ("verdict", "argonne_norms"):
                print(name, key, m)
            else:
                print(f"{name:4s} {key:22s} med|rel| {m['median_abs_rel']:.4f}  mean|d| "
                      f"{m['mean_abs']:.4f}  hiq med|rel| {m['median_abs_rel_resolved']:.4f} "
                      f"(n={m['n_resolved']})")
    if model:
        print("verdict", out["verdict"])


if __name__ == "__main__":
    main()
