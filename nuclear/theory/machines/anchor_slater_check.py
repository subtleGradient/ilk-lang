"""Cross-checks for anchor_slater.py against M05's own SU(4) kernel (01ada1f), M05's cores only.

Brink limit: as the alpha polyhedron shrinks, the antisymmetrised 4N_alpha-fermion determinant of
M05 Stage 2 becomes the HO closed shell with b = b_core = 1.43 fm (16O: (0s)^4(0p)^12; 40Ca: + 1s0d).
So at small scale M05's kernel and our HO calculator evaluate the same determinant, and any
difference is an operator difference, not a wavefunction difference.

  (a) compliance off (s_* fits zeroed in a copy of the engine): kinetic, CM, two-body even/odd
      traces at Sigma = 0. Must agree to quadrature accuracy if our traces are right.
  (b) compliance on: M05's secant / IE4 three-body terms vs our poly[ch](Sigma_pair), plus M05's
      cluster-only kinetic corrections (df, dt). Expected to differ; the size is the point.

Usage: python3 anchor_slater_check.py [--json OUT]
"""
import copy
import json
import pathlib
import socket
import sys
import time

import numpy as np

import anchor_slater as AS


def m05_kernel(m, eng, ie4, na, scale, kill_cluster_terms=False):
    """kill_cluster_terms: False | True (df, dt, P_tan) | "df" | "dt" (dt and P_tan)."""
    rm, w0 = m.euler_grid_o3(4, 4, 4)
    cfg = list(m.prep_su4_cfg(eng, m.polyhedron_alpha(na, scale)))
    kill = {True: (5, 6, 7, 8, 9), "df": (5, 6), "dt": (7, 8, 9)}.get(kill_cluster_terms, ())
    for i in kill:   # 5,6 df_p,df_n; 7,8 dt_p,dt_n; 9 tangential projector
        cfg[i] = np.zeros_like(cfg[i])
    cfg = tuple(cfg)
    nv, hc3, hie4, rv, nr = m.su4_proj_alphasq(eng, ie4, cfg, cfg, rm, w0)
    return hc3 / nv, hie4 / nv, 0.5 * (cfg[11] + cfg[12])


def main():
    m, eng = AS.engine()
    ie4 = m.build_ie4_ext(eng)
    eng0 = copy.copy(eng)
    eng0.fits = {k: (0.0 * v if k.startswith("s_") else v) for k, v in eng.fits.items()}
    out = {"host": socket.gethostname()}
    for name, na, Z in (("16O", 4, 8), ("40Ca", 10, 20)):
        t0 = time.perf_counter()
        rows = []
        for sc in (0.2, 0.3, 0.45):
            c3_0, i4_0, _ = m05_kernel(m, eng0, ie4, na, sc)
            c3, i4, sg = m05_kernel(m, eng, ie4, na, sc)
            c3k, i4k, _ = m05_kernel(m, eng, ie4, na, sc, kill_cluster_terms=True)
            rows.append({"scale": sc, "m05_sigma_off": c3_0, "m05_sigma_off_ie4": i4_0,
                         "m05_C3": c3, "m05_IE4": i4, "m05_C3_no_cluster_terms": c3k,
                         "m05_IE4_no_cluster_terms": i4k, "m05_Sigma": sg})
        ours0 = AS.AnchorSlater(Z, Z, zero_compliance=True).energy(1.43, 1.43, detail=True)
        ours = AS.AnchorSlater(Z, Z).energy(1.43, 1.43, detail=True)
        ours_bar = AS.AnchorSlater(Z, Z, sigma_mode="bar").energy(1.43, 1.43)
        out[name] = {"m05_brink": rows, "ours_sigma_off_b1.43": ours0, "ours_b1.43": ours,
                     "ours_sigma_bar_b1.43": ours_bar, "wall_s": time.perf_counter() - t0}
        print(name, json.dumps(rows, indent=None))
        print(f"  ours Sigma off E={ours0['E']:.3f}  ours E={ours['E']:.3f} (Sigma_bar={ours['Sigma_bar']:.3f})"
              f"  ours[bar]={ours_bar:.3f}", flush=True)
    # Which cluster-only term family drives the small-scale runaway? (M05's own cores, assigned scale and 1.0)
    split = {}
    for name, na, sc0 in (("16O", 4, 1.60), ("20Ne", 5, 1.85), ("40Ca", 10, 2.42), ("56Ni", 14, 2.68)):
        for sc in (sc0, 1.0):
            r = {k: m05_kernel(m, eng, ie4, na, sc, k)[:2] for k in (False, "df", "dt", True)}
            split[f"{name}@{sc}"] = {str(k): v for k, v in r.items()}
            print(name, sc, {str(k): tuple(round(x, 2) for x in v) for k, v in r.items()}, flush=True)
    out["cluster_term_split"] = split
    return out


if __name__ == "__main__":
    res = main()
    if "--json" in sys.argv:
        pathlib.Path(sys.argv[sys.argv.index("--json") + 1]).write_text(json.dumps(res, indent=1, default=float))
