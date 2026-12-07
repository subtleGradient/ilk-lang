"""M05 singlet-pair crossing replay + box / mesh refinement, and alpha-response trace.

Ours (this project), not Binyamin's. Imports the vendored upstream Module 05 at
01ada1f *unmodified* and calls its own `singlet_pair_eos` / `alpha_immersion_eos`.

Part A  replay: the author's Stage 1 printout and Sigma_crit(B_2n), Sigma_crit(B_2p)
        at the author's defaults (r_box = 22 fm, n_grid = 300, dr = 0.0733 fm).
Part B  refinement, each axis separately, calling the author's function with
        different (r_box, n_grid):
          box doubling at fixed spacing : (44, 600), (88, 1200)
          spacing halving at fixed box  : (22, 600), (22, 1200)
        plus an infinite-box extrapolation of Sigma_crit (ours; see note in output).
Part C  alpha response: the chi_1/chi_2 fit exactly as M05 438-455 does it, the
        closed form E(0) + chi1*L + chi2*L^2/2 + Sigma*<V_C> evaluated at the
        table points, against the direct `alpha_immersion_eos` table (M05 469-470).

Writes JSON to the path given as argv[1] (default: stdout only).
Run where NumPy/SciPy exist, e.g. tools/ilk-remote tosh -- ilk-python nuclear/theory/machines/m05_crossing.py OUT
"""

import contextlib
import importlib.util
import io
import json
import os
import platform
import resource
import socket
import sys
import time

import numpy as np
from scipy.optimize import brentq

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
M05_PATH = os.path.join(ROOT, "repos", "asymmetric-tensor", "Nuclear Geometry",
                        "trefoil_05_supernucleon_periodic_ladder.py")
PIN = "01ada1f"


def load_m05():
    spec = importlib.util.spec_from_file_location("m05", M05_PATH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else None
    t_start = time.time()
    m05 = load_m05()
    t0 = time.time()
    eng = m05.SuperNucleonEngine()
    t_init = time.time() - t0
    res = {"pin": PIN, "m05_path": os.path.relpath(M05_PATH, ROOT),
           "host": socket.gethostname(), "python": platform.python_version(),
           "numpy": np.__version__, "engine_init_s": round(t_init, 2)}

    # ---- Part A: author's own Stage 1 printout, unmodified --------------------------
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        m05.run_stage1_supernucleon_eos(eng)
    res["stage1_printout"] = buf.getvalue()
    print(res["stage1_printout"])

    # ---- Part B: refinement --------------------------------------------------------
    sx_tab = (0.00, 0.15, 0.30, 0.50, 0.75)
    grids = [
        ("author", 22.0, 300),
        ("box x2 (fixed dr)", 44.0, 600),
        ("box x4 (fixed dr)", 88.0, 1200),
        ("dr /2 (fixed box)", 22.0, 600),
        ("dr /4 (fixed box)", 22.0, 1200),
    ]
    rows = []
    for label, rb, ng in grids:
        t1 = time.time()
        row = {"label": label, "r_box_fm": rb, "n_grid": ng, "dr_fm": rb / ng}
        for is_pp, tag, hi in ((False, "2n", 0.8), (True, "2p", 1.5)):
            row[f"E_{tag}_MeV"] = [eng.singlet_pair_eos(s, is_pp, rb, ng)[0] for s in sx_tab]
            row[f"rrms_{tag}_fm"] = [eng.singlet_pair_eos(s, is_pp, rb, ng)[1] for s in sx_tab]
            row[f"sigma_crit_{tag}"] = float(brentq(
                lambda s: eng.singlet_pair_eos(s, is_pp, rb, ng)[0], 0.0, hi, xtol=1e-7))
        row["wall_s"] = round(time.time() - t1, 2)
        rows.append(row)
        print(f"{label:20s} R={rb:5.1f} n={ng:5d} dr={rb/ng:.4f}  "
              f"Sc(2n)={row['sigma_crit_2n']:.5f}  Sc(2p)={row['sigma_crit_2p']:.5f}  "
              f"E2n(0)={row['E_2n_MeV'][0]:+.4f}  E2n(.75)={row['E_2n_MeV'][-1]:+.4f}  "
              f"[{row['wall_s']} s]", flush=True)
    res["refinement"] = rows

    # Free Dirichlet box reference (ours): lowest free level hb2*(pi/R)^2 with hb2 = (hbar c)^2/M_N,
    # i.e. hbar^2/(2 mu) for mu = M_N/2, as in the author's kinetic term at Sigma = 0 far outside range.
    hb2n = m05.HBAR_C ** 2 / m05.M_N
    res["free_box_level_MeV"] = {str(R): hb2n * (np.pi / R) ** 2 for R in (22.0, 44.0, 88.0)}
    # Zero crossing of a Dirichlet box of radius R occurs where the zero-energy scattering
    # length a = +R (bound state of ~hbar^2/(m a^2) already exists).  So Sigma_crit(R) -> the
    # true threshold (1/a = 0) only as R -> inf, linearly in 1/R if 1/a is smooth in Sigma.
    fx = [r for r in rows if r["n_grid"] / r["r_box_fm"] == 300 / 22.0]
    inv_r = np.array([1.0 / r["r_box_fm"] for r in fx])
    for tag in ("2n", "2p"):
        sc = np.array([r[f"sigma_crit_{tag}"] for r in fx])
        p1 = np.polyfit(inv_r, sc, 1)
        p2 = np.polyfit(inv_r, sc, 2)
        res[f"sigma_crit_{tag}_inf_box_extrap"] = {"linear_in_1/R": float(p1[-1]),
                                                   "quadratic_in_1/R": float(p2[-1])}
        print(f"Sigma_crit({tag}) R->inf extrapolation (fixed dr): linear {p1[-1]:.4f}, "
              f"quadratic {p2[-1]:.4f}")

    # ---- Part C: alpha-response trace ---------------------------------------------
    e4_0, _, _, _, vc4 = eng.alpha_immersion_eos(0.0)
    sx_fit = np.array([0.05, 0.15, 0.30, 0.50, 0.80, 1.10])
    lt_fit = sx_fit / (1.0 + eng.sig_a0 + sx_fit)
    de_fit = np.array([eng.alpha_immersion_eos(s)[0] - e4_0 - s * vc4 for s in sx_fit])
    a_mat = np.column_stack([lt_fit, 0.5 * lt_fit ** 2])
    (chi1, chi2), *_ = np.linalg.lstsq(a_mat, de_fit, rcond=None)
    fit_resid = de_fit - a_mat @ np.array([chi1, chi2])
    trace = []
    for s in sx_tab:
        lam = s / (1.0 + eng.sig_a0 + s)
        direct = eng.alpha_immersion_eos(s)[0]
        closed = e4_0 + chi1 * lam + 0.5 * chi2 * lam ** 2 + s * vc4
        # same formula with the rounded values quoted in the #106 reply
        quoted = -28.243249 + (-9.439) * (s / (1.0 + 0.21271 + s)) \
            + 0.5 * (-40.531) * (s / (1.0 + 0.21271 + s)) ** 2 + s * 0.728
        trace.append({"sigma_ext": s, "Lambda": lam, "chi1_term_MeV": chi1 * lam,
                      "chi2_term_MeV": 0.5 * chi2 * lam ** 2, "coul_term_MeV": s * vc4,
                      "E_closed_form_MeV": closed, "E_closed_form_quoted_consts_MeV": quoted,
                      "E_direct_solver_MeV": direct, "closed_minus_direct_MeV": closed - direct})
    res["alpha"] = {"E0_MeV": e4_0, "sig_a0": eng.sig_a0, "sig_a0_p": eng.sig_a0_p,
                    "sig_a0_n": eng.sig_a0_n, "Vcoul_pp_MeV": vc4, "chi1_MeV": float(chi1),
                    "chi2_MeV": float(chi2), "fit_points": sx_fit.tolist(),
                    "fit_residuals_MeV": fit_resid.tolist(), "trace": trace}
    print(f"\nalpha: E0={e4_0:.6f} sig_a0={eng.sig_a0:.5f} chi1={chi1:+.4f} chi2={chi2:+.4f} "
          f"<Vc>={vc4:.4f}")
    print("fit residuals at", sx_fit.tolist(), ":", np.round(fit_resid, 4).tolist())
    for t in trace:
        print(f"  s={t['sigma_ext']:.2f} L={t['Lambda']:.5f}  chi1L={t['chi1_term_MeV']:+.4f} "
              f"chi2L2/2={t['chi2_term_MeV']:+.4f} sVc={t['coul_term_MeV']:+.4f}  "
              f"closed={t['E_closed_form_MeV']:+.4f} (quoted consts {t['E_closed_form_quoted_consts_MeV']:+.4f})"
              f"  direct={t['E_direct_solver_MeV']:+.4f}  diff={t['closed_minus_direct_MeV']:+.4f}")

    # ---- G_M units ------------------------------------------------------------------
    res["G_M_value"] = 0.9 * np.sqrt(m05.ALPHA) * m05.HBAR_C
    res["wall_total_s"] = round(time.time() - t_start, 2)
    ru = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    res["peak_rss_MB"] = round(ru / (1024.0 * 1024.0) if sys.platform == "darwin" else ru / 1024.0, 1)
    print(f"\nG_M = {res['G_M_value']:.4f} | wall {res['wall_total_s']} s | peak RSS {res['peak_rss_MB']} MB "
          f"| host {res['host']}")
    if out_path:
        with open(out_path, "w") as fh:
            json.dump(res, fh, indent=1)


if __name__ == "__main__":
    main()
