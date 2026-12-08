"""Odd-A spins from M05 Stage 3A h_rel(mu+-) roots, with a Woods-Saxon comparator (ours).

Imports the vendored upstream Module 05 at 03af72a *unmodified* (sha256 checked) and calls
its own functions: run_stage2_macro_cores (tournament winners and core energies),
run_stage3_particle_hole_and_iron_peak (the published Stage 3A table, for the replay check),
build_core_quasiparticle_fields and solve_quasiparticle_sturm_liouville (the h_rel roots).

What is ours: the channel scan. Stage 3A hard-codes which (n_r, l, j) it prints. Following
Binyamin's #108 reply (point 3), we solve every (l, j) channel with l <= 5 and take
  particle: root n_r = n_occ(l, j), lowest over channels      -> predicted gs J^pi
  hole    : root n_r = n_occ(l, j) - 1, highest eps over the occupied channels
with n_occ the standard filling of the N = Z magic core (OCC in odd_spins_ws.py). The masses,
fields and core energy follow Stage 3A line for line (M05:1384-1396): reduced masses from
m_A0 = 2 N_a (M_p + M_n) + E_LOCV4, particle field v_part with Coulomb vcp, hole field v_hole
with Coulomb vch.

Modes (argv[1]):
  replay OUT.json    16O and 40Ca cores (all exposed upstream) + WS comparator + convergence
  dry OUT.json       feasibility for the 56Ni core: shapes and finiteness only, no energies
  forecast OUT.json  56Ni core (57Ni, 57Cu, 55Ni, 55Co): run only after the prereg commit
Run on cake: tools/ilk-remote cake --lane odd-spins --fetch nuclear/theory/results/ -- \
             ilk-python nuclear/theory/machines/odd_spins.py replay nuclear/theory/results/odd-spins-replay.json
"""
import os as _os
_os.environ.setdefault("OMP_NUM_THREADS", "1")
_os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import contextlib
import hashlib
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

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import odd_spins_data as D  # noqa: E402
import odd_spins_ws as W  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
def _pinned(name):
    """03af72a file `name` via nuclear/theory/machines/upstream_pin.py (vendored copy if it is the pin, else the
    pinned copy). repos/ moved to 22b2b43 on 2026-12-08."""
    import importlib.util as _u
    spec = _u.spec_from_file_location("upstream_pin", os.path.join(ROOT, "nuclear", "theory", "machines",
                                                                   "upstream_pin.py"))
    mod = _u.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return str(mod.path(name))


M05_PATH = _pinned("trefoil_05_supernucleon_periodic_ladder.py")
PIN = "03af72a"
SHA256 = "f49585c12193a5d1c3b29949edcc0bf976c6e8d425407f8e97ee23587b0b94ff"

AUTHOR_GRID = (18.0, 320)            # M05:1374
GRIDS = [AUTHOR_GRID, (27.0, 480), (36.0, 640), (18.0, 640)]  # box x1.5, x2 at fixed dr; dr/2
LMAX = 5

# core name, N_alpha, scale argument (ignored by polyhedron_alpha once Stage 2A has run), Z0=N0
CORES = {"16O": (4, 1.60, 8), "40Ca": (10, 2.42, 20), "56Ni": (14, 2.68, 28)}
REPLAY = {"16O": ["17O", "17F", "15N", "15O"], "40Ca": ["41Ca", "41Sc", "39K", "39Ca"]}
FORECAST = {"56Ni": ["57Ni", "57Cu", "55Ni", "55Co"]}
MEAS_ORBS = {"17O": ["0d5/2", "1s1/2", "0d3/2"], "17F": ["0d5/2", "1s1/2", "0d3/2"],
             "15N": ["0p1/2", "0p3/2"], "15O": ["0p1/2", "0p3/2"],
             "41Ca": ["0f7/2", "1p3/2"], "41Sc": ["0f7/2", "1p3/2"],
             "39K": ["0d3/2", "1s1/2"], "39Ca": ["0d3/2", "1s1/2"],
             "57Ni": ["1p3/2", "0f5/2", "1p1/2"], "57Cu": ["1p3/2", "0f5/2", "1p1/2"],
             "55Ni": ["0f7/2"], "55Co": ["0f7/2"]}


def load_m05():
    with open(M05_PATH, "rb") as fh:
        h = hashlib.sha256(fh.read()).hexdigest()
    if h != SHA256:
        raise SystemExit(f"M05 sha256 {h} != pinned {SHA256} ({PIN})")
    spec = importlib.util.spec_from_file_location("m05", M05_PATH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def peak_rss_mib():
    v = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return v / (1024.0 ** 2) if sys.platform == "darwin" else v / 1024.0


def own_sha():
    out = {}
    d = os.path.dirname(os.path.abspath(__file__))
    for f in ("odd_spins.py", "odd_spins_ws.py", "odd_spins_data.py"):
        with open(os.path.join(d, f), "rb") as fh:
            out[f] = hashlib.sha256(fh.read()).hexdigest()
    return out


def env():
    import scipy
    return {"pin": PIN, "m05_sha256": SHA256, "own_sha256": own_sha(), "host": socket.gethostname(),
            "platform": platform.platform(), "python": platform.python_version(),
            "numpy": np.__version__, "scipy": scipy.__version__,
            "time_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}


def system_spec(label):
    card, z0, n0, q, kind = D.SYSTEMS[label]
    return q, kind


def m05_masses(m05, na, e_core):
    m_a0 = 2.0 * na * (m05.M_P + m05.M_N) + e_core          # M05:1385
    return {"pn": (m05.M_N * m_a0) / (m05.M_N + m_a0), "pp": (m05.M_P * m_a0) / (m05.M_P + m_a0),
            "hn": (m05.M_N * (m_a0 - m05.M_N)) / m_a0, "hp": (m05.M_P * (m_a0 - m05.M_P)) / m_a0}


def m05_scan(m05, eng, core_out, core, labels, grid):
    """All channel roots for the given odd systems on one (r_m, n_g) grid."""
    na, sc, z0 = CORES[core]
    r_m, n_g = grid
    rc = (np.arange(n_g) + 0.5) * (r_m / n_g)               # M05:1375
    mu = m05_masses(m05, na, core_out[core][1])
    occ = W.OCC[z0]
    fields = {}
    res = {}
    for lab in labels:
        q, kind = system_spec(lab)
        if q not in fields:
            fields[q] = m05.build_core_quasiparticle_fields(eng, rc, na, sc, q == "p")
        v_part, v_hole, vcp, vch, sg, dl = fields[q]
        orbs = {}
        for l in range(LMAX + 1):
            for j2 in ((2 * l + 1, 2 * l - 1) if l else (1,)):
                nocc = occ.get((l, j2), 0)
                if kind == "particle":
                    e, rr = m05.solve_quasiparticle_sturm_liouville(
                        rc, mu["p" + q], l, j2 / 2.0, nocc, v_part, vcp, sg, dl)
                    orbs[W.orb_label(nocc, l, j2)] = {"eps": e, "r_rms": rr, "l": l, "j2": j2}
                else:
                    for k in range(nocc):
                        e, rr = m05.solve_quasiparticle_sturm_liouville(
                            rc, mu["h" + q], l, j2 / 2.0, k, v_hole, vch, sg, dl)
                        orbs[W.orb_label(k, l, j2)] = {"eps": e, "r_rms": rr, "l": l, "j2": j2}
        pick = (min if kind == "particle" else max)(orbs.items(), key=lambda kv: kv[1]["eps"])
        res[lab] = {"orbitals": orbs, "gs": {"orbital": pick[0], "jp": W.jp_label(pick[1]["l"], pick[1]["j2"]),
                                             "eps": pick[1]["eps"]}}
    return res


def ws_block(labels):
    out = {}
    for pset in ("universal", "seminole"):
        out[pset] = {}
        for lab in labels:
            card, z0, n0, q, kind = D.SYSTEMS[lab]
            lev, gs = W.system_levels(pset, q, z0, n0, kind, lmax=LMAX)
            conv = {}
            for h, rb in ((0.02, 25.0), (0.005, 25.0), (0.01, 40.0)):
                lv2, _ = W.system_levels(pset, q, z0, n0, kind, lmax=LMAX, h=h, rbox=rb)
                conv[f"h={h},box={rb}"] = {k: lv2[k] - lev[k] for k in lev}
            out[pset][lab] = {"orbitals": lev, "gs": gs, "conv_shift": conv}
    return out


def ws_validation():
    """Universal on Schwierz et al.'s 40Ca neutron orbital set (their Table II); they report
    RMS 1.68 MeV for Universal (Table IV). All seven orbitals are bound."""
    data = [("hole", "0d5/2", -22.39), ("hole", "1s1/2", -18.19), ("hole", "0d3/2", -15.64),
            ("particle", "0f7/2", -8.36), ("particle", "1p3/2", -5.84), ("particle", "1p1/2", -4.20),
            ("particle", "0f5/2", -1.56)]
    lev_h, _ = W.system_levels("universal", "n", 20, 20, "hole")
    lev_p, _ = W.system_levels("universal", "n", 20, 20, "particle")
    rows = []
    for kind, orb, ex in data:
        e = (lev_h if kind == "hole" else lev_p)[orb]
        rows.append({"kind": kind, "orbital": orb, "eps_ws": e, "eps_table2": ex})
    rms = float(np.sqrt(np.mean([(r["eps_ws"] - r["eps_table2"]) ** 2 for r in rows])))
    return {"rows": rows, "rms": rms, "published_rms": 1.68,
            "source": "Schwierz et al. arXiv:0709.3525v1 Tables II, IV"}


def stage2(m05, eng):
    buf = io.StringIO()
    t0 = time.time()
    with contextlib.redirect_stdout(buf):
        core_out = m05.run_stage2_macro_cores(eng)
    winners = {int(k): np.asarray(v).tolist() for k, v in m05._TOURNAMENT_WINNERS.items()}
    return core_out, buf.getvalue(), winners, time.time() - t0


def main():
    mode, out_path = sys.argv[1], sys.argv[2]
    t_start = time.time()
    m05 = load_m05()
    eng = m05.SuperNucleonEngine(b_core=1.43)
    res = {"mode": mode, "env": env(), "grids": GRIDS, "author_grid": AUTHOR_GRID, "lmax": LMAX}

    if mode == "dry":
        # Feasibility for the 56Ni core with NO tournament and NO energies reported: does the
        # Stage 3A machinery accept N_a = 14 and Z0 = 28 occupancies? Report only shapes and
        # finiteness (booleans) so nothing physical is seen before the prereg.
        na, sc, z0 = CORES["56Ni"]
        r_m, n_g = AUTHOR_GRID
        rc = (np.arange(n_g) + 0.5) * (r_m / n_g)
        chk = {}
        for q in ("n", "p"):
            f = m05.build_core_quasiparticle_fields(eng, rc, na, sc, q == "p")
            chk[q] = {"n_arrays": len(f), "shapes_ok": all(np.shape(a) == (n_g,) for a in f),
                      "finite": bool(all(np.all(np.isfinite(a)) for a in f))}
            mu = m05_masses(m05, na, -500.0)  # placeholder core energy: dry call only
            e, rr = m05.solve_quasiparticle_sturm_liouville(rc, mu["p" + q], 1, 1.5, 1, f[0], f[2], f[4], f[5])
            chk[q]["solver_finite"] = bool(np.isfinite(e) and np.isfinite(rr))
        res["dry"] = chk
        res["polyhedron_default_14"] = m05.candidate_architectures(14)[0][0]
        res["n_candidates_14"] = len(m05.candidate_architectures(14))
    else:
        core_out, s2_txt, winners, t2 = stage2(m05, eng)
        res["stage2_printout"] = s2_txt
        res["stage2_wall_s"] = round(t2, 1)
        res["core_out"] = {k: list(map(float, v)) for k, v in core_out.items()}
        res["tournament_winners"] = winners
        if mode == "replay":
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                m05.run_stage3_particle_hole_and_iron_peak(eng, core_out)
            res["stage3_printout"] = buf.getvalue()
            sets = REPLAY
        elif mode == "forecast":
            sets = FORECAST
        else:
            raise SystemExit(f"unknown mode {mode}")
        res["m05"] = {}
        for core, labels in sets.items():
            res["m05"][core] = {}
            for g in GRIDS:
                t0 = time.time()
                res["m05"][core][f"{g[0]:g}/{g[1]}"] = m05_scan(m05, eng, core_out, core, labels, g)
                print(f"[{core} grid {g}] {time.time() - t0:.1f} s", file=sys.stderr, flush=True)
        labels = [x for v in sets.values() for x in v]
        res["ws"] = ws_block(labels)
        res["measured"] = {lab: D.measured(lab, MEAS_ORBS[lab]) for lab in labels}
        if mode == "replay":
            res["ws_validation"] = ws_validation()
    res["wall_s"] = round(time.time() - t_start, 1)
    res["peak_rss_mib"] = round(peak_rss_mib(), 1)
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, "w") as fh:
        json.dump(res, fh, indent=1)
    print(f"wrote {out_path}: wall {res['wall_s']} s, peak RSS {res['peak_rss_mib']} MiB on {res['env']['host']}")


if __name__ == "__main__":
    main()
