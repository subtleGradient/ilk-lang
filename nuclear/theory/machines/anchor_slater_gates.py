"""Release gates for anchor_slater.py (log/2026/12/2026-12-07-astrapair-gan-heavy-anchors/FINAL.md, "Release gates").

  1 exchange   mixed-width pn exchange fixtures (D, X) and trace patterns on dense and axis paths (tol 1e-8);
               dense/axis agreement on exposed 16O/40Ca/56Ni before (legacy) and after (repaired) the repair; shifts.
  2 species    constant-compliance fixtures at (Z, N) = (2, 8) and (8, 2) (tol 1e-10).
  3 skins      intrinsic mean-square radii fixtures (tol 1e-8 fm^2).
  4 grids      exposed 40Ca equal-width trial point on both grids (within 0.05 MeV of -412.983015); the six readings
               minimised on the validation cores from (1.4, 1.4) and (2.4, 2.4) on both grids; spreads.
  cost         repaired nonphysical i13/2 occupation (anchor_slater_scale.dummy_occupation(6), energies discarded
               unread) on both grids, one thread, fresh process per row.
  5 readings   anchor_slater.READINGS (primary + five one-change variants), exercised only in gate 4.

Usage: python3 anchor_slater_gates.py --json OUT [--procs P] [--only fixtures,grids,cost]
Nothing here evaluates a reserved anchor: nuclei are anchor_slater.ALLOWED plus the (2,8)/(8,2) fixtures (Sigma
bookkeeping and radii only) and the nonphysical cost occupation.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

import json
import multiprocessing as mp
import pathlib
import resource
import sys
import time

import numpy as np
from scipy.optimize import minimize

import anchor_slater as AS
import anchor_slater_scale as SC

RUN_JSON = SC.RUN_JSON
TRIAL_40CA = (1.7569406263, -412.983015)       # exposed equal-width receipt (fidelity-tosh.json, 40Ca/equal_b)
STARTS = ((1.4, 1.4), (2.4, 2.4))
BOUNDS = ((0.9, 3.5), (0.9, 3.5))
# Replay ftol (anchor_slater_run.py). gtol 1e-3 MeV/fm, not the replay's 1e-4: at 40Ca's curvature (~1.3e3 MeV/fm^2)
# 1e-4 asks for b to 1e-7 fm, where E moves by ~1e-11 MeV (roundoff), and the line search ends ABNORMAL at the
# minimum. 1e-3 still fixes b to ~1e-6 fm and E to ~1e-9 MeV.
GATE_LBFGS = {"ftol": 1e-10, "gtol": 1e-3}
H_GRAD = 1e-5                                 # central-difference step (fm)


def code_hash():
    return SC.code_hash(("anchor_slater.py", "anchor_slater_gates.py", "anchor_slater_scale.py"))


# ----------------------------------------------------------------------------------------------
# gate 1: exchange
# ----------------------------------------------------------------------------------------------
FIX_EXCHANGE = {"0s,0s": ((0, 0, 0), (0, 0, 0), 0.2437834332, 0.2321287644),
                "0px,0s": ((1, 0, 0), (0, 0, 0), 0.1902699966, 0.0876761759)}


def gate_exchange_fixtures():
    out, ok = {}, True
    c = AS.AnchorSlater(2, 2, nmax=1)
    B = c.B

    def spinor(cart, spin):
        u = np.zeros((1, 2 * B.nc), dtype=complex)
        u[0, 2 * B.idx[cart] + spin] = 1.0
        return u

    for label, (cp, cn, D, X) in FIX_EXCHANGE.items():
        for spins, sn in (("parallel", 0), ("opposite", 1)):
            c.rho = {"p": c._rho(spinor(cp, 0)), "n": c._rho(spinor(cn, sn))}
            want = (D, X, D, X) if spins == "parallel" else (D, X, 0.0, 0.0)
            for mode in ("dense", "axis"):
                c.contraction = mode
                W = c._W([0.25], 1.5, 2.0)
                Wx = c._W([0.25], 1.5, 2.0, 2.0, 1.5)
                rep = [float(t[0]) for t in c._traces(W, "p", "n", Wx)]
                leg = [float(t[0]) for t in c._traces(W, "p", "n")]
                err = max(abs(a - b) for a, b in zip(rep, want))
                ok &= err < 1e-8
                out[f"{label}/{spins}/{mode}"] = {"want": want, "repaired": rep, "legacy": leg, "max_err": err,
                                                 "pass": err < 1e-8}
    return out, ok


def exch_shift_job(args):
    name, vname, bp, bn = args
    Z, N = AS.ALLOWED[name]
    kw = SC.VARIANTS.get(vname, {})
    r = {"bp": bp, "bn": bn}
    for pe in ("legacy", "repaired"):
        for mode in ("dense", "axis"):
            r[f"{pe}/{mode}"] = AS.AnchorSlater(Z, N, contraction=mode, pn_exchange=pe, **kw).energy(bp, bn)
        r[f"{pe}/axis_minus_dense"] = r[f"{pe}/axis"] - r[f"{pe}/dense"]
    r["shift_repaired_minus_legacy"] = r["repaired/axis"] - r["legacy/axis"]
    return name, vname, r


def gate_exchange_paths(pool):
    run = json.loads(RUN_JSON.read_text())
    jobs = [(n, v, d["bp"], d["bn"]) for n in ("16O", "40Ca", "56Ni") for v, d in run["nuclei"][n].items()
            if v != "equal_b"]
    jobs += [(n, "primary@1.5/2.0", 1.5, 2.0) for n in ("16O", "40Ca", "56Ni")]
    out = {}
    for name, vname, r in pool.imap_unordered(exch_shift_job, jobs):
        out[f"{name}/{vname}"] = r
    worst = max(max(abs(r["legacy/axis_minus_dense"]), abs(r["repaired/axis_minus_dense"])) for r in out.values())
    return out, worst < 1e-3, worst


# ----------------------------------------------------------------------------------------------
# gate 2: species weights; gate 3: skins
# ----------------------------------------------------------------------------------------------
def const_compliance(cpp, cnn, cpn):
    return {"alphas": [0.0], "s_pp": [cpp], "s_nn": [cnn], "s_pn": [cpn]}


def gate_species():
    out, ok = {}, True

    def check(tag, got, want, tol=1e-10):
        nonlocal ok
        err = max(abs(g - w) for g, w in zip(got, want))
        ok &= err < tol
        out[tag] = {"got": got, "want": want, "max_err": err, "pass": err < tol}

    for Z, N in ((2, 8), (8, 2)):
        A = Z + N
        c = AS.AnchorSlater(Z, N, compliance=const_compliance(1.0, 1.0, 1.0))
        s = c.compliance_sigma(1.5, 2.0)
        check(f"unit({Z},{N})/means", [s["sig_p"], s["sig_n"]], [A - 1, A - 1])
        check(f"unit({Z},{N})/arguments", [s["s_pair"][k] for k in ("pp", "nn", "pn")], [A - 2] * 3)
    c = AS.AnchorSlater(2, 8, compliance=const_compliance(0.1, 0.2, 0.3))
    s = c.compliance_sigma(1.5, 2.0)
    check("const(2,8)/means", [s["sig_p"], s["sig_n"]], [2.5, 2.0])
    check("const(2,8)/arguments", [s["s_pair"][k] for k in ("pp", "nn", "pn")], [2.4, 1.8, 1.95])
    g = AS.AnchorSlater(2, 8, compliance=const_compliance(0.1, 0.2, 0.3), sigma_mode="bar").compliance_sigma(1.5, 2.0)
    check("const(2,8)/global", [g["s_pair"]["pp"], g["s_pair"]["nn"], g["s_pair"]["pn"], g["coulomb_multiplier"]],
          [2.1, 2.1, 2.1, 3.1])
    return out, ok


def gate_skins():
    out, ok = {}, True
    for tag, (Z, N, bp, bn, want) in {"4He@(1,2)": (2, 2, 1.0, 2.0, (1.6875, 3.9375)),
                                      "p0s,n0s0p@(1,1)": (2, 8, 1.0, 1.0, (1.35, 2.10))}.items():
        r = AS.AnchorSlater(Z, N).radii(bp, bn)
        got = (r["r2_p_int"], r["r2_n_int"])
        err = max(abs(a - b) for a, b in zip(got, want))
        ok &= err < 1e-8
        out[tag] = {"got": got, "want": want, "D": (r["D_p"], r["D_n"]), "max_err": err, "pass": err < 1e-8}
    return out, ok


def gate_occupations():
    """design_occupation reproduces SHELL_ORDER's subshell sets for the validation counts (no energies)."""
    out = {n: sorted(AS.design_occupation(n)) == sorted(AS.Basis.select(n)) for n in (2, 8, 20, 28)}
    counts = {n: sum(j2 + 1 for *_, j2 in AS.design_occupation(n)) for n in AS.DESIGN_CLOSURES}
    counts.update({"38 (40 - 1p1/2)": sum(j2 + 1 for *_, j2 in AS.design_occupation(38, [(1, 1, 1)])),
                   "124 (126 - 2p1/2)": sum(j2 + 1 for *_, j2 in AS.design_occupation(124, [(2, 1, 1)]))})
    return {"same_as_SHELL_ORDER": out, "counts": counts}, all(out.values())


# ----------------------------------------------------------------------------------------------
# gate 4: grids and minimisations (validation cores only)
# ----------------------------------------------------------------------------------------------
DETAIL = ("E", "T1", "T2_cm", "V_pp_nuc", "V_coul", "V_nn", "V_pn", "E_ls", "Sigma_bar", "Sigma_p", "Sigma_n",
          "Sigma_pair", "u_wake", "coulomb_multiplier", "clipped", "f_bar", "rE", "r_p", "r_n", "r_p_int", "r_n_int",
          "skin_int", "D_p", "D_n", "bp", "bn", "grid")


def grid_kw(gname):
    nq, nx, n_so, r_so = AS.GRIDS[gname]
    return {"nq": nq, "nx": nx, "n_so": n_so, "r_so": r_so}


def trial_job(gname):
    b, E_ref = TRIAL_40CA
    c = AS.AnchorSlater(20, 20, **grid_kw(gname))
    t0 = time.perf_counter()
    E = c.energy(b, b)
    return gname, {"b": b, "E": E, "E_ref": E_ref, "dE": E - E_ref, "pass": abs(E - E_ref) <= 0.05,
                   "eval_s": time.perf_counter() - t0, "grid": c.grid()}


def min_job(args):
    name, reading, gname, start = args
    Z, N = AS.ALLOWED[name]
    c = AS.AnchorSlater(Z, N, **grid_kw(gname), **AS.READINGS[reading])
    nev = [0]

    def f(x):
        nev[0] += 1
        return c.energy(x[0], x[1])

    def fg(x):   # central differences: forward differences (replay) left 6/96 line searches ABNORMAL at the minimum
        g = np.array([(f(x + H_GRAD * e) - f(x - H_GRAD * e)) / (2 * H_GRAD) for e in np.eye(2)])
        return f(x), g
    t0 = time.perf_counter()
    res = minimize(fg, np.array(start), jac=True, method="L-BFGS-B", bounds=BOUNDS, options=GATE_LBFGS)
    restarts = 0
    while not res.success and restarts < 3:   # restart from the endpoint (fresh L-BFGS memory), recorded
        res = minimize(fg, res.x, jac=True, method="L-BFGS-B", bounds=BOUNDS, options=GATE_LBFGS)
        restarts += 1
    wall = time.perf_counter() - t0
    d = c.energy(res.x[0], res.x[1], detail=True)
    d = {k: d[k] for k in DETAIL}
    interior = all(lo + 1e-3 < v < hi - 1e-3 for v, (lo, hi) in zip(res.x, BOUNDS))
    d.update({"success": bool(res.success), "message": str(res.message), "interior": interior, "nit": int(res.nit), "restarts": restarts,
              "n_eval": nev[0], "wall_s": wall, "per_eval_s": wall / max(nev[0], 1), "start": start,
              "peak_rss_MiB": SC.rss_mib()})
    return name, reading, gname, start, d


def gate_grids(pool):
    out = {"trial_40Ca": {}, "minima": {}}
    for gname, d in pool.imap_unordered(trial_job, list(AS.GRIDS)):
        out["trial_40Ca"][gname] = d
        print(f"trial 40Ca {gname}: E={d['E']:.6f} dE={d['dE']:+.2e} {d['grid']}", flush=True)
    jobs = [(n, r, g, s) for n in AS.ALLOWED for r in AS.READINGS for g in AS.GRIDS for s in STARTS]
    for name, reading, gname, start, d in pool.imap_unordered(min_job, jobs):
        out["minima"].setdefault(name, {}).setdefault(reading, {}).setdefault(gname, {})[str(start)] = d
        print(f"{name:5s} {reading:9s} {gname:6s} {start} E={d['E']:+.6f} bp={d['bp']:.5f} bn={d['bn']:.5f} "
              f"rE={d['rE']:.5f} skin={d['skin_int']:+.5f} ok={d['success']} int={d['interior']} n={d['n_eval']}",
              flush=True)
    # spreads and checks
    checks, ok = {}, True
    for name, rd in out["minima"].items():
        for reading, gd in rd.items():
            rows = [d for g in gd.values() for d in g.values()]
            spread = {k: max(r[k] for r in rows) - min(r[k] for r in rows)
                      for k in ("E", "rE", "r_p_int", "r_n_int", "skin_int")}
            good = (all(r["success"] and r["interior"] for r in rows) and spread["E"] <= 0.05 and
                    all(spread[k] <= 0.001 for k in ("rE", "r_p_int", "r_n_int", "skin_int")))
            best = min(rows, key=lambda r: r["E"])
            fine = min(gd["fine"].values(), key=lambda r: r["E"])
            checks[f"{name}/{reading}"] = {"spread": spread, "pass": good, "E_best": best["E"],
                                           "E_fine_min": fine["E"], "bp_fine": fine["bp"], "bn_fine": fine["bn"]}
            ok &= good
    for gname in AS.GRIDS:
        Emin = min(d["E"] for d in out["minima"]["40Ca"]["primary"][gname].values())
        Et = out["trial_40Ca"][gname]["E"]
        g = Emin <= Et + 0.05 and out["trial_40Ca"][gname]["pass"]
        checks[f"40Ca/primary/{gname}/min_vs_trial"] = {"E_min": Emin, "E_trial": Et, "pass": g}
        ok &= g
    out["checks"] = checks
    return out, ok


# ----------------------------------------------------------------------------------------------
# cost on both grids (nonphysical occupation, energy discarded unread)
# ----------------------------------------------------------------------------------------------
def cost_job(args):
    gname, nmax_occ, n_rep = args
    occ = SC.dummy_occupation(nmax_occ)
    Z, N = (sum(j2 + 1 for *_, j2 in s) for s in occ)
    assert (Z, N) not in SC.RESERVED and (Z, N) not in set(AS.ALLOWED.values())
    t0 = time.perf_counter()
    c = AS.AnchorSlater(0, 0, occupation=occ, **grid_kw(gname))
    t_build = time.perf_counter() - t0
    times = []
    for i in range(n_rep):
        t1 = time.perf_counter()
        _ = c.energy(2.0 + 0.01 * i, 2.1 - 0.01 * i)   # discarded unread
        del _
        times.append(time.perf_counter() - t1)
    return {"grid": c.grid(), "nmax_occ": nmax_occ, "highest_subshell": "0%s%d/2" % ("spdfghi"[nmax_occ],
            2 * nmax_occ + 1), "Z_dummy": Z, "N_dummy": N, "n_cart": c.B.nc, "pn_exchange": c.pn_exchange,
            "build_s": t_build, "eval_s": times, "eval_s_median": float(np.median(times)),
            "peak_rss_MiB": SC.rss_mib(), "threads": os.environ.get("OMP_NUM_THREADS")}


def gate_cost():
    rows = []
    ctx = mp.get_context("fork")
    for g in AS.GRIDS:
        for nmax_occ in (3, 6):
            with ctx.Pool(1, maxtasksperchild=1) as pool:
                d = pool.apply(cost_job, ((g, nmax_occ, 3),))
            rows.append(d)
            print(f"cost {g} nmax_occ={nmax_occ} eval={d['eval_s_median']:.2f}s peak={d['peak_rss_MiB']:.0f}MiB "
                  f"{d['grid']}", flush=True)
    ok = all(r["peak_rss_MiB"] < 8192 for r in rows)
    return rows, ok


def main(procs, only):
    out = {"what": "release gates", **SC.host(), "code_sha256_16": code_hash(),
           "anchor_slater_sha256_16": SC.code_hash(("anchor_slater.py",)), "procs": procs, "gates": {}}
    t0 = time.perf_counter()
    passes = {}
    if "fixtures" in only:
        for name, fn in (("1_exchange_fixtures", gate_exchange_fixtures), ("2_species", gate_species),
                         ("3_skins", gate_skins), ("occupations", gate_occupations)):
            out["gates"][name], passes[name] = fn()
            print(name, "PASS" if passes[name] else "FAIL", flush=True)
    with mp.get_context("fork").Pool(procs) as pool:
        if "fixtures" in only:
            res, passes["1_exchange_paths"], worst = gate_exchange_paths(pool)
            out["gates"]["1_exchange_paths"] = {"rows": res, "worst_axis_minus_dense_MeV": worst}
            print("1_exchange_paths", "PASS" if passes["1_exchange_paths"] else "FAIL", f"worst {worst:.2e}",
                  flush=True)
        if "grids" in only:
            out["gates"]["4_grids"], passes["4_grids"] = gate_grids(pool)
            print("4_grids", "PASS" if passes["4_grids"] else "FAIL", flush=True)
    if "cost" in only:
        out["gates"]["4_cost"], passes["4_cost"] = gate_cost()
    out["pass"] = passes
    out["all_pass"] = all(passes.values())
    out["wall_s"] = time.perf_counter() - t0
    out["peak_rss_MiB"] = {"parent": SC.rss_mib(), "largest_child": resource.getrusage(
        resource.RUSAGE_CHILDREN).ru_maxrss / (1024.0 ** 2 if sys.platform == "darwin" else 1024.0)}
    print("ALL PASS" if out["all_pass"] else f"FAILED: {[k for k, v in passes.items() if not v]}", flush=True)
    return out


if __name__ == "__main__":
    only = SC.arg("--only", "fixtures,grids,cost").split(",")
    res = main(int(SC.arg("--procs", 4)), only)
    pathlib.Path(SC.arg("--json", "anchor-slater-gates.json")).write_text(json.dumps(SC.jsonable(res), indent=1))
