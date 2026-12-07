#!/usr/bin/env python3
"""Run upstream M04 (unmodified) once, capture main()'s locals, and replay the
3-alpha Jacobi Hoyle block under four variants with one state-selection rule.

OUR harness. Upstream file is imported read-only from repos/asymmetric-tensor/;
the variants are applied at runtime here (see nuclear/theory/patches/
m04-hoyle-coulomb-k2.patch for the same change written as a diff). Nothing under
repos/ is edited.

Variants (all on the upstream 12.5 fm / 180-point hyperradial grid, 40-node
theta quadrature, upstream V_BO mesh r8_h = 1.50 + 0.78 k, k < 15):
  control   : as pushed: v2a -= v2a[-1]; interp right=0.0; k_modes=(0,2,4,6)
  coul      : v2a -= v2a[-1] - e2_4/r8_h[-1]; beyond r8_h[-1] use e2_4/r
              (the join M04 already uses for v_bo8, L1846/L1852)
  nok2      : k_modes=(0,4,6) only
  both      : coul + nok2
State-selection rule (fixed before any variant was run, = upstream L1905):
  eigenvalue index 1 (second-lowest) of h_hyp. Indices 0..3 are also printed.
Diagnostics only (Hoyle energy is exposed calibration):
  *_helm    : same four with the Gordon term's Helmholtz element (dgh, the
              second return of delta_t_gordon_perp) in place of Soldner (dgs)
  coul_shift_only : shift fixed but tail beyond r8_h[-1] still 0

Also dumps the A=7 quantities M04 computed (for the gamma-a7 replay).
"""
import argparse
import importlib.util
import json
import os
import platform
import resource
import sys
import time

import numpy as np

UPSTREAM = os.path.join(os.path.dirname(__file__), "..", "..", "..", "repos", "asymmetric-tensor",
                        "Nuclear Geometry", "trefoil_04_part2_quantum_gcm_z3_to_z7.py")


def load(path):
    spec = importlib.util.spec_from_file_location("m04", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def hoyle_solve(mod, r_mesh, v2a, e_4he, k_modes, tail, rho_max=12.5):
    """Copy of M04 L1878-1905 (01ada1f) with k_modes and the r > r_mesh[-1] tail as arguments.
    rho_max != 12.5 keeps upstream's step drho = 12.5/180 and extends the box (diagnostic only)."""
    np_ = np
    xg_h, wg_h = mod.leggauss(40)
    th_h, dth_w = 0.25 * np_.pi * (xg_h + 1.0), 0.25 * np_.pi * wg_h
    phi_k = np_.array([
        np_.sin(2.0 * (km // 2 + 1) * th_h) /
        np_.sqrt(float(np_.sum(dth_w * (np_.sin(2.0 * (km // 2 + 1) * th_h) ** 2))))
        for km in k_modes
    ])
    cas_k = np_.array([(km + 1.5) * (km + 2.5) for km in k_modes])
    n_rho, drho = 180, 12.5 / 180.0
    if rho_max != 12.5:
        n_rho = int(round(rho_max / drho))
    rho_g = (np_.arange(n_rho) + 0.5) * drho
    r_pair = np_.sqrt(2.0) * rho_g[:, None] * np_.sin(th_h)[None, :]
    v_in = np_.interp(r_pair, r_mesh, v2a, left=v2a[0], right=0.0)
    if tail == "coulomb":
        e2_4 = 4.0 * mod.ALPHA * mod.HBAR_C
        v_in = np_.where(r_pair <= r_mesh[-1], v_in, e2_4 / np_.maximum(r_pair, 1e-12))
    v_pair_g = 3.0 * v_in
    v_kk = np_.einsum("ai,ri,bi,i->rab", phi_k, v_pair_g, phi_k, dth_w)
    hb2_2ma = (mod.HBAR_C ** 2) / (2.0 * (2.0 * mod.M_P + 2.0 * mod.M_N + e_4he))
    nk_h = len(k_modes)
    h_hyp = np_.zeros((n_rho * nk_h, n_rho * nk_h))
    for ir in range(n_rho):
        b0 = ir * nk_h
        h_hyp[b0:b0 + nk_h, b0:b0 + nk_h] = (
            v_kk[ir] + np_.diag(hb2_2ma * (2.0 / (drho ** 2) + cas_k / (rho_g[ir] ** 2)))
        )
        if ir + 1 < n_rho:
            b1 = (ir + 1) * nk_h
            off = -hb2_2ma / (drho ** 2) * np_.eye(nk_h)
            h_hyp[b0:b0 + nk_h, b1:b1 + nk_h] = off
            h_hyp[b1:b1 + nk_h, b0:b0 + nk_h] = off
    return mod.eigh(h_hyp)[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m04", default=UPSTREAM)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    t_start = time.time()
    mod = load(args.m04)

    # Code-path receipt: wrap delta_t_gordon_perp (looked up as a module global by main()).
    calls = {}
    orig = mod.delta_t_gordon_perp

    def wrapped(*a, **kw):
        rot_only = kw.get("rot_only", a[9] if len(a) > 9 else False)
        line = sys._getframe(1).f_lineno
        res = orig(*a, **kw)
        kind = "rot_only_return(1-f_bar)*raw_g" if rot_only else "tuple_return(soldner,helmholtz)"
        calls.setdefault(f"L{line}:{kind}", 0)
        calls[f"L{line}:{kind}"] += 1
        return res
    mod.delta_t_gordon_perp = wrapped

    captured = {}
    main_code = mod.main.__code__

    def prof(frame, event, arg):
        if event == "return" and frame.f_code is main_code:
            captured.update(frame.f_locals)
    sys.setprofile(prof)
    t0 = time.time()
    mod.main()
    sys.setprofile(None)
    t_main = time.time() - t0
    mod.delta_t_gordon_perp = orig

    L = captured
    e_4he, e12_gs, r8_h = float(L["e_4he"]), float(np.real(L["e12_gs"])), np.array(L["r8_h"])
    e2_4 = 4.0 * mod.ALPHA * mod.HBAR_C

    # Recompute raw V_BO on the Hoyle mesh with both Gordon elements (same calls as L1863-1875).
    t1 = time.time()
    raw_s, raw_h = np.zeros(len(r8_h)), np.zeros(len(r8_h))
    eng, ie = L["eng"], L["ie"]
    av8, bq8, pv8, w8_0, sig_a0 = L["av8"], L["bq8"], L["pv8"], L["w8_0"], L["sig_a0"]
    for u in range(len(r8_h)):
        c, f = L["cfgs8_h"][u], L["fm8_h"][u]
        ns, hc3, _, vl = mod.slater_ie_covariant(eng, ie, c, f, c, f, av8, bq8, av8, pv8)
        dtb = mod.delta_t_box_unified(eng, c, f, c, f, av8, bq8, av8, pv8, sig_a0, 4, False)
        dgs, dgh = orig(eng, c, f, c, f, av8, bq8, av8, pv8)
        den = np.sum(w8_0 * ns)
        raw_s[u] = float(np.real(np.sum(w8_0 * (hc3 + dtb + dgs + vl)) / den)) - 2.0 * e_4he
        raw_h[u] = float(np.real(np.sum(w8_0 * (hc3 + dtb + dgh + vl)) / den)) - 2.0 * e_4he
    # Binyamin #106 quotes V_BO at these R (Soldner vs pure Helmholtz); evaluate at exactly these R.
    r_q = [1.50, 3.00, 4.20, 7.50, 10.50]
    q_s, q_h = [], []
    b4, sp4 = L["b4"], L["sp4"]
    for r in r_q:
        z = mod.make_2alpha_dumbbell(r)
        c = eng.prep_config(z, b4, sp4, z.copy(), b4, sp4)
        f = mod.orb_f_mats(eng, c)
        ns, hc3, _, vl = mod.slater_ie_covariant(eng, ie, c, f, c, f, av8, bq8, av8, pv8)
        dtb = mod.delta_t_box_unified(eng, c, f, c, f, av8, bq8, av8, pv8, sig_a0, 4, False)
        dgs, dgh = orig(eng, c, f, c, f, av8, bq8, av8, pv8)
        den = np.sum(w8_0 * ns)
        q_s.append(float(np.real(np.sum(w8_0 * (hc3 + dtb + dgs + vl)) / den)) - 2.0 * e_4he)
        q_h.append(float(np.real(np.sum(w8_0 * (hc3 + dtb + dgh + vl)) / den)) - 2.0 * e_4he)
    t_vbo = time.time() - t1
    v2a_up = np.array(L["v2a"])
    soldner_match = float(np.max(np.abs((raw_s - raw_s[-1]) - v2a_up)))
    helm_match = float(np.max(np.abs((raw_h - raw_h[-1]) - v2a_up)))

    def shifted(raw, coul):
        return raw - (raw[-1] - (e2_4 / r8_h[-1] if coul else 0.0))

    K4, K3 = (0, 2, 4, 6), (0, 4, 6)
    specs = {
        "control": ("s", False, K4, "zero"),
        "coul": ("s", True, K4, "coulomb"),
        "nok2": ("s", False, K3, "zero"),
        "both": ("s", True, K3, "coulomb"),
        "coul_shift_only": ("s", True, K4, "zero"),
        "both_shift_only": ("s", True, K3, "zero"),
        "control_helm": ("h", False, K4, "zero"),
        "coul_helm": ("h", True, K4, "coulomb"),
        "nok2_helm": ("h", False, K3, "zero"),
        "both_helm": ("h", True, K3, "coulomb"),
    }
    out_var = {}
    for name, (g, coul, km, tail) in specs.items():
        raw = raw_s if g == "s" else raw_h
        ev = hoyle_solve(mod, r8_h, shifted(raw, coul), e_4he, km, tail)
        sel = float(ev[1])  # rule: index 1, as upstream L1905
        out_var[name] = {
            "gordon": "soldner" if g == "s" else "helmholtz", "coulomb_shift": coul,
            "k_modes": list(km), "tail_beyond_12.42": tail,
            "eig_rel_3alpha_MeV_0to3": [float(x) for x in ev[:4]],
            "E_hoyle_MeV": 3.0 * e_4he + sel, "E_rel_3alpha_MeV": sel,
            "Ex_vs_computed_e12gs_MeV": 3.0 * e_4he + sel - e12_gs,
            "Ex_vs_literal_-92.288_MeV": 3.0 * e_4he + sel + 92.288,
        }
    ctrl_repro = abs(out_var["control"]["E_hoyle_MeV"] - float(L["e_hoyle_3a"]))

    def scal(k):
        v = L.get(k)
        if v is None:
            return None
        v = np.asarray(v)
        return float(np.real(v)) if v.ndim == 0 else [float(np.real(x)) for x in v.ravel()]

    a7_keys = ["e_4he", "e_3h", "e_3he", "e_2h", "e7li", "e7li_x", "e7be", "e7be_x", "re7li",
               "re7be", "eg_7li", "eg_7be", "bm1_7li", "bm1_7be", "tau_7li_fs", "mu_7li_emp",
               "mu_7be_emp", "gl_li", "gl_be", "dmu_iv", "e12_gs", "e_hoyle_3a", "ex_hoyle"]
    ru = resource.getrusage(resource.RUSAGE_SELF)
    peak_kib = ru.ru_maxrss // (1024 if sys.platform == "darwin" else 1)
    res = {
        "upstream_file": os.path.relpath(args.m04),
        "upstream_sha256": __import__("hashlib").sha256(open(args.m04, "rb").read()).hexdigest(),
        "host": platform.node(), "machine": platform.machine(), "python": platform.python_version(),
        "numpy": np.__version__, "scipy": __import__("scipy").__version__,
        "started_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t_start)),
        "wall_upstream_main_s": t_main, "wall_vbo_recompute_s": t_vbo,
        "wall_total_s": time.time() - t_start, "peak_rss_MiB": peak_kib / 1024.0,
        "gordon_calls_by_main_line": calls,
        "v2a_upstream_shifted": v2a_up.tolist(), "r8_h": r8_h.tolist(),
        "raw_vbo_soldner_minus_2Ealpha": raw_s.tolist(), "raw_vbo_helmholtz_minus_2Ealpha": raw_h.tolist(),
        "max_abs_recomputed_soldner_vs_upstream_v2a": soldner_match,
        "max_abs_recomputed_helmholtz_vs_upstream_v2a": helm_match,
        "vbo_quote_R_fm": r_q,
        "vbo_quote_raw_soldner": q_s, "vbo_quote_raw_helmholtz": q_h,
        "vbo_quote_soldner_coulomb_join_12.42": [x - (raw_s[-1] - e2_4 / r8_h[-1]) for x in q_s],
        "vbo_quote_helmholtz_coulomb_join_12.42": [x - (raw_h[-1] - e2_4 / r8_h[-1]) for x in q_h],
        "vbo_quote_soldner_zero_at_12.42": [x - raw_s[-1] for x in q_s],
        "vbo_quote_helmholtz_zero_at_12.42": [x - raw_h[-1] for x in q_h],
        "binyamin_106_quote_soldner": [9.06, -0.25, -2.43, 0.20, 0.48],
        "binyamin_106_quote_helmholtz": [12.33, 1.27, -1.94, 0.20, 0.48],
        "subtracted_constant_upstream_MeV": float(raw_s[-1]), "e2_4_over_rlast_MeV": e2_4 / r8_h[-1],
        "control_reproduces_upstream_e_hoyle_abs_MeV": ctrl_repro,
        "state_rule": "eigenvalue index 1 of h_hyp (upstream L1905)",
        "variants": out_var,
        "a7": {k: scal(k) for k in a7_keys},
        "lab_rows": [[str(r[0]), str(r[1]), float(np.real(r[2])), float(r[3]), str(r[4]), str(r[5])]
                     for r in L["lab_rows"]],
    }
    with open(args.out, "w") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps({k: res[k] for k in ("wall_total_s", "peak_rss_MiB", "max_abs_recomputed_soldner_vs_upstream_v2a",
                                          "control_reproduces_upstream_e_hoyle_abs_MeV")}, indent=1))
    for n, v in out_var.items():
        print(f"{n:16s} E={v['E_hoyle_MeV']:+.4f} rel3a={v['E_rel_3alpha_MeV']:+.4f} "
              f"Ex(calc gs)={v['Ex_vs_computed_e12gs_MeV']:.4f} eig0-3={[round(x, 4) for x in v['eig_rel_3alpha_MeV_0to3']]}")


if __name__ == "__main__":
    main()
