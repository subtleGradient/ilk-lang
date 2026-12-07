#!/usr/bin/env python3
"""Machine #2 step 3: collect alpha_gas.py runs, apply the preregistered selection rule and
error model (nuclear/theory/results/alpha-gas-prereg.md), write the derived card JSON and the
V_BO curve file, and print the tables used in results/alpha-gas.md. Stdlib only.

  python3 -B alpha_gas_collect.py --work nuclear/theory/results/alpha-gas-work [--outdir DIR]
"""
import argparse
import glob
import json
import math
import os

UPSTREAM_REV = "d2bda8d83b861568d0b79c8ab5d3c7d25769c766"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
R_E_ALPHA = 1.690
S_NALPHA = {2: -0.0918, 3: 7.2747, 4: 14.4367, 5: 19.1665, 6: 28.4831, 7: 38.4672}   # AME2020
HOYLE_THR = 7.6541 - 7.2747          # ENSDF nuc-6-6-L2 minus AME 3alpha threshold
PRIMARY_K, SECOND_K = "10", "6"       # kmax_k: K <= 20 primary, K <= 12 for sigma_K
ASSUMPTIONS = ["A1", "A2", "A11", "A27", "A-AG-1", "A-AG-2", "A-AG-3", "A-AG-4", "A-AG-5", "A-AG-6"]


def load(path):
    with open(path) as fh:
        return json.load(fh)


def candidates(block):
    btop = block["cap_meta"]["barrier_top"]
    return [c for c in block["cap"] if c["E_R"] < btop and c["p_inside"] > 0.5]


def pick(block, rule="prereg"):
    c = candidates(block)
    if not c:
        return None
    if rule == "prereg":
        return max(c, key=lambda s: s["rms_rho_inside"])
    return min(c, key=lambda s: s["E_R"])           # 'lowest' (0-node) alternative


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", default=os.path.join(ROOT, "nuclear/theory/results/alpha-gas-work"))
    ap.add_argument("--outdir", default=os.path.join(ROOT, "nuclear/cards/data/derived"))
    a = ap.parse_args(argv)
    W = a.work
    main_ = {n: load(f"{W}/main_text_n{n}.json")["run"] for n in range(3, 8)
             if os.path.exists(f"{W}/main_text_n{n}.json")}
    rm = {n: load(f"{W}/sec_rm105_n{n}.json")["run"] for n in range(3, 8)
          if os.path.exists(f"{W}/sec_rm105_n{n}.json")}
    ng = {n: load(f"{W}/sec_ng15_n{n}.json")["run"] for n in range(3, 8)
          if os.path.exists(f"{W}/sec_ng15_n{n}.json")}
    h10 = {n: load(f"{W}/sec_h10_n{n}.json")["run"] for n in (3, 7)
           if os.path.exists(f"{W}/sec_h10_n{n}.json")}
    rows = {}
    for rule in ("prereg", "lowest"):
        for n, run in sorted(main_.items()):
            ks = run["n"][str(n)]
            conv = {k: pick(ks[k], rule) for k in ks}
            pk = PRIMARY_K if PRIMARY_K in ks else max(ks, key=int)
            p = conv[pk]
            s2 = conv.get(SECOND_K)
            sig_k = abs(p["E_R"] - s2["E_R"]) if (p and s2) else None
            r_rm = pick(rm[n]["n"][str(n)][SECOND_K], rule) if n in rm else None
            sig_c = abs(r_rm["E_R"] - s2["E_R"]) if (r_rm and s2) else None
            r_h = pick(h10[n]["n"][str(n)][SECOND_K], rule) if n in h10 else None
            r_ng = ng[n]["n"][str(n)][SECOND_K] if n in ng else None
            rows[(rule, n)] = dict(
                n=n, K=pk, sel=p, conv={k: (v["E_R"] if v else None) for k, v in sorted(conv.items(), key=lambda t: int(t[0]))},
                sig_K=sig_k, sig_conv=sig_c, h10=(r_h["E_R"] if r_h else None),
                h15_K12=(s2["E_R"] if s2 else None),
                all_states=[(round(c["E_R"], 4), round(c["Gamma"], 4), round(c["rms_rho_inside"], 2))
                            for c in candidates(ks[pk])],
                barrier=(ks[pk]["cap_meta"]["barrier_top"], ks[pk]["cap_meta"]["barrier_rho"]),
                ng15=[(round(c["E_R"], 4), round(c["Gamma"], 4), round(c["rms_rho_inside"], 2))
                      for c in r_ng["cap"]][:4] if r_ng else None)
    # error model (prereg section 4)
    d12 = rows[("prereg", 3)]["sel"]["E_R"] - HOYLE_THR
    out_thr, out_ex = {}, {}
    print(f"Delta_12C = {d12:+.4f} MeV (model {rows[('prereg', 3)]['sel']['E_R']:.4f} vs {HOYLE_THR:.4f})")
    for rule in ("prereg", "lowest"):
        print(f"\n== rule {rule}")
        for n in range(3, 8):
            r = rows.get((rule, n))
            if not r:
                continue
            s = r["sel"]
            sig = math.sqrt(d12 ** 2 + (r["sig_K"] or 0) ** 2 + (r["sig_conv"] or 0) ** 2)
            r["sigma_pred"] = sig
            if s:
                rc = s["rms_rho_inside"] / math.sqrt(n)
                r["r_c"], r["size"] = rc, math.sqrt(rc ** 2 + R_E_ALPHA ** 2)
            print(f"n={n} K<={2 * int(r['K'])} E_thr={s['E_R'] if s else None} Gamma={s['Gamma'] if s else None}"
                  f" rms_rho={s['rms_rho_inside'] if s else None} conv={r['conv']} sigK={r['sig_K']}"
                  f" sigconv={r['sig_conv']} h10={r['h10']} sigma={sig:.3f}\n   states={r['all_states']}"
                  f" barrier={r['barrier']}\n   ng15(K<=12)={r['ng15']}")
            if rule == "lowest" and s:
                pr = rows[("prereg", n)]
                cid = f"nuc-{2 * n}-{2 * n}"
                out_thr[cid] = {"value": round(s["E_R"] * 1000.0, 1), "unc": round(sig * 1000.0, 0), "unit": "keV",
                                "width_keV": round(s["Gamma"] * 1000.0, 2), "rms_hyperradius_fm": round(s["rms_rho_inside"], 3),
                                "alpha_centre_rms_fm": round(r["r_c"], 3), "size_rms_fm": round(r["size"], 3),
                                "K_max": 2 * int(r["K"]), "sigma_K_MeV": r["sig_K"], "sigma_conv_MeV": r["sig_conv"],
                                "calibration": n == 3,
                                "prereg_rule_value_keV": round(pr["sel"]["E_R"] * 1000.0, 1),
                                "prereg_rule_width_keV": round(pr["sel"]["Gamma"] * 1000.0, 1),
                                "prereg_rule_sigma_keV": round(pr["sigma_pred"] * 1000.0, 0)}
                out_ex[cid] = {"value": round((s["E_R"] + S_NALPHA[n]) * 1000.0, 1), "unc": round(sig * 1000.0, 0),
                               "unit": "keV", "threshold_keV_AME2020": round(S_NALPHA[n] * 1000.0, 1),
                               "calibration": n == 3}
    be8 = main_[3]["be8"]
    out_thr["nuc-4-4"] = {"value": round(be8["E_R"] * 1000.0, 1), "unc": None, "unit": "keV",
                          "width_keV": round(be8["Gamma"] * 1000.0, 2), "calibration": True,
                          "method": "s-wave Numerov, peak of interior probability; width = FWHM"}
    print(f"8Be: E_R={be8['E_R']:.4f} MeV Gamma={be8['Gamma'] * 1000:.2f} keV")
    audit = {"split": "calibration A <= 12 (8Be, 12C Hoyle), held-out A > 12; preregistered in "
                      "nuclear/theory/results/alpha-gas-prereg.md (commit 990ec1a)",
             "fitted_parameters": 0,
             "unc": "sigma = sqrt(Delta_12C^2 + sigma_K^2 + sigma_conv^2) per card",
             "Delta_12C_MeV": d12,
             "selection_rule": "DEVIATION D1 (post hoc, see results/alpha-gas.md): lowest quasi-bound 0+ state. "
                               "The preregistered rule (largest inner rms below the K=0 barrier, no width cut) picks broad, "
                               "K-unconverged CAP pseudo-resonances for n >= 4; its values are kept per card as prereg_rule_*."}
    os.makedirs(a.outdir, exist_ok=True)
    for stem, prop, vals, extra in (
            ("alpha-gas-0plus", "alpha_condensate_0plus_energy[above_nalpha_threshold]", out_thr, []),
            ("alpha-gas-0plus-ex", "alpha_condensate_0plus_energy[excitation]", out_ex, ["A-AG-7"])):
        doc = {"machine": stem, "property": prop, "upstream_rev": UPSTREAM_REV,
               "assumptions": ASSUMPTIONS + extra, "label": "derived", "audit": audit, "values": vals}
        with open(os.path.join(a.outdir, stem + ".json"), "w") as fh:
            json.dump(doc, fh, indent=1)
            fh.write("\n")
    # V_BO curve product (not a card property; build.py skips files without 'machine')
    vd = load(f"{W}/vbo_dense.json")
    c = vd["rows"]
    VC = 4.0 / 137.035999084 * 197.3269804
    e1242 = [x["e"] for x in c if abs(x["R"] - 12.42) < 1e-6][0]
    cinf = e1242 - VC / 12.42
    curve = {
        "what": "theory 2-alpha potential V_BO(R) (MeV) from the pinned Module 04 kernel; not a card property",
        "format": "rows [R_fm, V_MeV, e_raw_MeV]; V = e_raw - c for R <= 12.42 fm; use bare Coulomb 4*alpha*hbar*c/R beyond",
        "c_MeV": cinf, "join_R_fm": 12.42, "coulomb_MeV_fm": VC,
        "validity": "R in [0.5, 12.42] fm: kernel values, beta-quadrature converged < 2 keV; R > 12.42 fm: bare Coulomb "
                    "(kernel's sum-of-Gaussians Coulomb is not 1/R and not quadrature-converged there; raw values kept for audit). "
                    "R < 0.5 fm: not computed; we hold V(0.5) constant. Linear interpolation on 0.05 fm is adequate.",
        "checks": {"NG_L1204": {"1.50": [9.14, round(e_at(c, 1.5) - cinf, 4)], "4.20": [-2.405, round(e_at(c, 4.2) - cinf, 4)],
                                "6.0": [0.0, round(e_at(c, 6.0) - cinf, 4)], "10.50": [0.486, round(e_at(c, 10.5) - cinf, 4)]},
                   "true_minimum": [3.9, round(min(x["e"] for x in c if x["R"] < 8) - cinf, 4)]},
        "e_alpha_MeV": vd["e_4he"], "m04_sha256": vd["m04_sha256"], "upstream_rev": UPSTREAM_REV,
        "host": vd["host"], "started_utc": vd["started_utc"], "wall_seconds": vd["wall_seconds"],
        "producer": "nuclear/theory/machines/alpha_gas_vbo.py",
        "rows": [[x["R"], round(x["e"] - cinf, 6), round(x["e"], 6)] for x in c],
    }
    with open(os.path.join(a.outdir, "alpha-gas-vbo-curve.json"), "w") as fh:
        json.dump(curve, fh, indent=0)
        fh.write("\n")
    with open(os.path.join(W, "collected.json"), "w") as fh:
        json.dump({f"{k[0]}:{k[1]}": v for k, v in rows.items()}, fh, indent=1, default=str)


def e_at(rows, r):
    return min(rows, key=lambda x: abs(x["R"] - r))["e"]


if __name__ == "__main__":
    main()
