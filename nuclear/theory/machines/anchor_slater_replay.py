"""Replay M05 Stage 2 (the nine alpha-cluster macro-cores) at upstream 01ada1f, with timing.

Imports Binyamin's module from the vendored tree (never edited, never copied) and re-runs
`run_stage2_macro_cores`'s per-core loop so each core gets its own wall time and the
intermediate quantities (both energy columns, r_E, Sigma, zeta, number of distinct
rotations). The loop body mirrors M05:862-891 line for line; the physics calls are his.

Usage:  python3 anchor_slater_replay.py [--gcm] [--json OUT]
Scope:  only M05's own nine cores. No other nucleus is computed here.
"""
import os as _os
_os.environ.setdefault("OMP_NUM_THREADS", "1")
_os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import hashlib
import importlib.util
import json
import pathlib
import platform
import resource
import socket
import sys
import os
import time

import numpy as np
from scipy.linalg import eigh

ROOT = pathlib.Path(__file__).resolve().parents[3]
M05_PATH = ROOT / "repos/asymmetric-tensor/Nuclear Geometry/trefoil_05_supernucleon_periodic_ladder.py"
M05_SHA256 = "7fa7671365965f611f41602f1d87c07e6f72ceac0cb2db21dc85f992a77a0b41"  # 01ada1f


def load_m05():
    digest = hashlib.sha256(M05_PATH.read_bytes()).hexdigest()
    if digest != M05_SHA256:
        raise SystemExit(f"M05 hash {digest} != pinned {M05_SHA256} (01ada1f)")
    spec = importlib.util.spec_from_file_location("m05", M05_PATH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# The specs table of M05:845-855, reproduced so it can be reported per row. The scale tuples
# are per-nucleus inputs; E_exp and r_exp only enter the residual printout.
def specs(use_gcm):
    return [
        ("16O", 4, (1.60,) if not use_gcm else (1.45, 1.80), -127.619, 2.699),
        ("20Ne", 5, (1.85,) if not use_gcm else (1.70, 2.05), -160.645, 3.006),
        ("24Mg", 6, (1.98,) if not use_gcm else (1.80, 2.15), -198.257, 3.057),
        ("28Si", 7, (2.18,) if not use_gcm else (2.00, 2.35), -236.537, 3.122),
        ("32S", 8, (2.18,) if not use_gcm else (2.00, 2.35), -271.781, 3.261),
        ("36Ar", 9, (2.32,) if not use_gcm else (2.15, 2.50), -306.717, 3.390),
        ("40Ca", 10, (2.42,) if not use_gcm else (2.25, 2.60), -342.052, 3.478),
        ("52Fe", 13, (2.62,) if not use_gcm else (2.45, 2.80), -447.698, 3.600),
        ("56Ni", 14, (2.68,) if not use_gcm else (2.50, 2.85), -483.996, 3.750),
    ]

POLYHEDRON = {4: "regular tetrahedron", 5: "D3h trigonal bipyramid (axial 1.18 s)",
              6: "D2h bitetrahedron/octahedron (0.92 s, 1.28 s)",
              7: "centre + puckered hexagon (1.18 s, z=+-0.32 s)",
              8: "D4d square antiprism (z=+-0.62 s)", 9: "centre + cube (0.72 s)",
              10: "tetrahedron 0.58 s + octahedron 1.22 s",
              13: "centre + icosahedron (1.22 s)",
              14: "octahedron 0.88 s + cube 0.76 s"}


def run(use_gcm):
    m = load_m05()
    t0 = time.perf_counter()
    eng = m.SuperNucleonEngine(b_core=1.43)
    t_eng = time.perf_counter() - t0
    ie4 = m.build_ie4_ext(eng)
    rm_o3, w0_o3 = m.euler_grid_o3(4, 4, 4)
    rows = []
    for nm, na, sc_tup, ex_e, ex_r in specs(use_gcm):
        t1 = time.perf_counter()
        cfgs = [m.prep_su4_cfg(eng, m.polyhedron_alpha(na, sc)) for sc in sc_tup]
        nc = len(cfgs)
        nm_m, hc3_m, hie4_m, rm_m = (np.zeros((nc, nc)) for _ in range(4))
        nreps = []
        for u in range(nc):
            for v in range(u, nc):
                nv, hc3, hie4, rv, nr = m.su4_proj_alphasq(eng, ie4, cfgs[u], cfgs[v], rm_o3, w0_o3)
                nm_m[u, v] = nm_m[v, u] = nv
                hc3_m[u, v] = hc3_m[v, u] = hc3
                hie4_m[u, v] = hie4_m[v, u] = hie4
                rm_m[u, v] = rm_m[v, u] = rv
                nreps.append(nr)
        di = 1.0 / np.sqrt(np.diag(nm_m))
        evn, vcn = eigh(nm_m * np.outer(di, di))
        us = (vcn[:, evn > 1e-3] / np.sqrt(evn[evn > 1e-3])[None, :]) * di[:, None]
        ec3, vc3 = eigh(us.T @ hc3_m @ us)
        eie4, _ = eigh(us.T @ hie4_m @ us)
        c0 = us @ vc3[:, 0]
        sig_m = 0.5 * (cfgs[0][11] + cfgs[0][12])
        lam_m = (1.0 - m.ETA_CAV_PKT * (sig_m / (1.0 + sig_m))) ** (-0.5)
        re_v = float(np.sqrt(float(c0 @ rm_m @ c0) + lam_m * (m.R2_EP + m.RE2_N)))
        rows.append({
            "core": nm, "N_alpha": na, "A": 4 * na, "polyhedron": POLYHEDRON[na],
            "scales_fm": list(sc_tup), "E_C3": float(ec3[0]), "E_IE4": float(eie4[0]),
            "E_exp_in_code": ex_e, "rE": re_v, "rE_exp_in_code": ex_r,
            "Sigma_bar": float(sig_m), "Sigma_p": float(cfgs[0][11]), "Sigma_n": float(cfgs[0][12]),
            "zeta": float(cfgs[0][10]), "distinct_rotations": nreps,
            "wall_s": time.perf_counter() - t1,
        })
        r = rows[-1]
        print(f"{nm:5s} {na:2d}a s={sc_tup} E_C3={r['E_C3']:+9.3f} E_IE4={r['E_IE4']:+9.3f} "
              f"exp={ex_e:+9.3f} rE={re_v:.3f}/{ex_r:.3f} Sig={sig_m:.3f} "
              f"zeta={r['zeta']:.2f} reps={nreps} t={r['wall_s']:.2f}s", flush=True)
    a4 = eng.alpha_immersion_eos(0.0)
    return {
        "upstream": "01ada1f", "m05_sha256": M05_SHA256, "mode": "gcm2x2" if use_gcm else "single",
        "host": socket.gethostname(), "machine": platform.machine(), "python": platform.python_version(),
        "numpy": np.__version__, "engine_build_s": t_eng,
        "total_s": time.perf_counter() - t0,
        "peak_rss_MiB": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1024.0 if sys.platform != "darwin" else 1024.0 ** 2),
        "alpha": {"E": a4[0], "rE": a4[3]},
        "cores": rows,
    }


def scan(scales):
    """E(scale) for each of M05's nine cores at single scale: is the assigned scale a minimum?"""
    m = load_m05()
    eng = m.SuperNucleonEngine(b_core=1.43)
    ie4 = m.build_ie4_ext(eng)
    rm_o3, w0_o3 = m.euler_grid_o3(4, 4, 4)
    out = {}
    for nm, na, sc_tup, _, _ in specs(False):
        rows = []
        for sc in scales:
            cfg = m.prep_su4_cfg(eng, m.polyhedron_alpha(na, sc))
            nv, hc3, hie4, rv, _ = m.su4_proj_alphasq(eng, ie4, cfg, cfg, rm_o3, w0_o3)
            rows.append((float(sc), hc3 / nv, hie4 / nv, 0.5 * (cfg[11] + cfg[12])))
        out[nm] = {"assigned": sc_tup[0], "rows": rows}
        a = np.array(rows)
        i3, i4 = int(np.argmin(a[:, 1])), int(np.argmin(a[:, 2]))
        print(f"{nm:5s} assigned {sc_tup[0]:.2f}  argmin C3 {a[i3,0]:.2f} ({a[i3,1]:+.2f})  "
              f"argmin IE4 {a[i4,0]:.2f} ({a[i4,2]:+.2f})", flush=True)
    return out


def _chunk(args):
    na, sc, n_eul, lo, hi = args
    m = load_m05()
    eng = _ENG.get("eng") or _ENG.setdefault("eng", m.SuperNucleonEngine(b_core=1.43))
    ie4 = m.build_ie4_ext(eng)
    rm_o3, w0_o3 = m.euler_grid_o3(n_eul, n_eul, n_eul)
    cfg = m.prep_su4_cfg(eng, m.polyhedron_alpha(na, sc))
    nv, hc3, hie4, rv, nr = m.su4_proj_alphasq(eng, ie4, cfg, cfg, rm_o3[lo:hi], w0_o3[lo:hi])
    return nv, hc3, hie4, rv, 0.5 * (cfg[11] + cfg[12])


_ENG = {}


def euler_convergence(cores, grids, procs):
    """Author's single-scale Stage 2 energy with euler_grid_o3(N, N, N), the grid split across processes.

    The projected sums n, h_C3, h_IE4, r (M05:783-786) are linear in the quadrature weights, so summing
    chunk results is exact. The per-chunk rotation de-duplication (M05:614-627) only merges identical
    rotations, so chunking does not change the result.
    """
    import multiprocessing as mp
    m = load_m05()
    out = {}
    spec_by = {nm: (na, sc[0]) for nm, na, sc, _, _ in specs(False)}
    with mp.get_context("fork").Pool(procs) as pool:
        for nm in cores:
            na, sc = spec_by[nm]
            rows = []
            for n_eul in grids[nm]:
                t0 = time.perf_counter()
                n_rot = 2 * n_eul ** 3
                edges = np.linspace(0, n_rot, 4 * procs + 1).astype(int)
                parts = pool.map(_chunk, [(na, sc, n_eul, int(a), int(b)) for a, b in zip(edges[:-1], edges[1:])])
                nv = sum(p[0] for p in parts); hc3 = sum(p[1] for p in parts)
                hie4 = sum(p[2] for p in parts); rv = sum(p[3] for p in parts); sig = parts[0][4]
                lam = (1.0 - m.ETA_CAV_PKT * (sig / (1.0 + sig))) ** (-0.5)
                re = float(np.sqrt(rv / nv + lam * (m.R2_EP + m.RE2_N)))
                rows.append({"N": n_eul, "E_C3": hc3 / nv, "E_IE4": hie4 / nv, "rE": re,
                             "wall_s": time.perf_counter() - t0})
                print(f"{nm:5s} N={n_eul:3d} E_C3={hc3 / nv:+10.3f} E_IE4={hie4 / nv:+10.3f} rE={re:.3f} "
                      f"t={rows[-1]['wall_s']:.1f}s", flush=True)
            out[nm] = rows
    return out


def scan_converged_grid(points, n_eul, procs):
    """Selected (core, scale) points of the scale scan at euler_grid_o3(N, N, N): is the runaway a grid artefact?"""
    import multiprocessing as mp
    m = load_m05()
    out = []
    na_by = {nm: na for nm, na, _, _, _ in specs(False)}
    with mp.get_context("fork").Pool(procs) as pool:
        for nm, sc in points:
            t0 = time.perf_counter()
            n_rot = 2 * n_eul ** 3
            edges = np.linspace(0, n_rot, 4 * procs + 1).astype(int)
            parts = pool.map(_chunk, [(na_by[nm], sc, n_eul, int(a), int(b)) for a, b in zip(edges[:-1], edges[1:])])
            nv = sum(p[0] for p in parts)
            row = {"core": nm, "scale": sc, "N": n_eul, "E_C3": sum(p[1] for p in parts) / nv,
                   "E_IE4": sum(p[2] for p in parts) / nv, "wall_s": time.perf_counter() - t0}
            out.append(row)
            print(row, flush=True)
    return out


if __name__ == "__main__":
    if "--scan-euler" in sys.argv:
        pts = [("20Ne", 1.0), ("20Ne", 1.4), ("40Ca", 0.45), ("40Ca", 1.0), ("40Ca", 1.6), ("40Ca", 2.0),
               ("56Ni", 1.0), ("56Ni", 1.6), ("56Ni", 2.2)]
        t0 = time.perf_counter()
        res = {"rows": scan_converged_grid(pts, 24, 4), "host": socket.gethostname(),
               "wall_s": time.perf_counter() - t0}
        pathlib.Path(sys.argv[sys.argv.index("--json") + 1]).write_text(json.dumps(res, indent=1))
        sys.exit()
    if "--euler" in sys.argv:
        procs = int(sys.argv[sys.argv.index("--procs") + 1]) if "--procs" in sys.argv else 4
        t0 = time.perf_counter()
        grids = {"16O": [4, 16, 24, 32], "40Ca": [4, 24, 32, 40], "56Ni": [4, 24, 32, 40]}
        res = euler_convergence(["16O", "40Ca", "56Ni"], grids, procs)
        res["_meta"] = {"host": socket.gethostname(), "procs": procs, "wall_s": time.perf_counter() - t0,
                        "peak_rss_MiB_parent": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1024.0 ** 2 if sys.platform == "darwin" else 1024.0),
                        "peak_rss_MiB_child": resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / (1024.0 ** 2 if sys.platform == "darwin" else 1024.0)}
        print(res["_meta"])
        pathlib.Path(sys.argv[sys.argv.index("--json") + 1]).write_text(json.dumps(res, indent=1))
        sys.exit()
    if "--scan" in sys.argv:
        t0 = time.perf_counter()
        res = scan(np.round(np.arange(0.4, 3.41, 0.1), 2))
        res["_meta"] = {"host": socket.gethostname(), "wall_s": time.perf_counter() - t0,
                        "peak_rss_MiB": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1024.0 ** 2 if sys.platform == "darwin" else 1024.0)}
        print(res["_meta"])
        pathlib.Path(sys.argv[sys.argv.index("--json") + 1]).write_text(json.dumps(res, indent=1))
        sys.exit()
    out = run("--gcm" in sys.argv)
    print(f"engine {out['engine_build_s']:.2f}s total {out['total_s']:.2f}s peak {out['peak_rss_MiB']:.0f} MiB on {out['host']}")
    if "--json" in sys.argv:
        pathlib.Path(sys.argv[sys.argv.index("--json") + 1]).write_text(json.dumps(out, indent=1))
