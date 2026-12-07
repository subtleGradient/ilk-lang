"""Scale-up receipts for anchor_slater.py (task-nuclear-calc-anchor-slater-scale).

  fidelity  axis contraction vs the committed dense-run energies (anchor-slater-run-cake.json, code a2f6ddc4)
            and vs the dense path in this code, at every stored minimum; radial-basis identities.
  radial    variational E over (b_p, b_n, Theta) with K = 0..kmax extra radial HO functions per (l, j) block.
  cost      time and peak RSS per energy evaluation vs n_max, with NONPHYSICAL occupations only:
            protons fill every subshell of major shells 0..n_max (Z = 40, 70, 112, 168 for n_max 3..6),
            neutrons only the stretched 0l_{l+1/2} subshells l = 0..n_max (N = 20, 30, 42, 56). No nucleus has
            these occupations; every energy evaluated there is discarded unread (never printed or stored).

Usage: python3 anchor_slater_scale.py {fidelity|radial|cost} --json OUT [--procs P] [--kmax K] [--nuclei a,b]
Only anchor_slater.ALLOWED nuclei are computed as nuclei. Reserved anchors are never touched.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

import hashlib
import json
import multiprocessing as mp
import pathlib
import platform
import resource
import socket
import sys
import time

import numpy as np
from scipy.optimize import minimize

import anchor_slater as AS

HERE = pathlib.Path(__file__).resolve().parent
RUN_JSON = HERE.parents[0] / "results/anchor-slater-work/anchor-slater-run-cake.json"
RESERVED = {(20, 28), (28, 40), (28, 50), (40, 50), (50, 50), (50, 82), (64, 82), (82, 126)}


def code_hash(files=("anchor_slater.py", "anchor_slater_scale.py")):
    h = hashlib.sha256()
    for f in files:
        h.update((HERE / f).read_bytes())
    return h.hexdigest()[:16]


def rss_mib():
    v = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return v / (1024.0 ** 2 if sys.platform == "darwin" else 1024.0)


def host():
    return {"host": socket.gethostname(), "machine": platform.machine(), "python": platform.python_version(),
            "numpy": np.__version__}


def jsonable(d):
    if isinstance(d, dict):
        return {k: jsonable(v) for k, v in d.items()}
    if isinstance(d, (list, tuple)):
        return [jsonable(v) for v in d]
    if isinstance(d, (np.floating, float)):
        return float(d)
    if isinstance(d, np.ndarray):
        return d.tolist()
    return d


# ----------------------------------------------------------------------------------------------
# fidelity
# ----------------------------------------------------------------------------------------------
VARIANTS = {"primary": {}, "sigma_bar": {"sigma_mode": "bar"}, "ls_off": {"ls_factor": 0.0},
            "ls_full": {"ls_factor": 1.0}, "cm2_off": {"cm_two_body": False}}
KEYS = ("E", "T1", "T2_cm", "V_pp_nuc", "V_coul", "V_nn", "V_pn", "E_ls", "Sigma_bar", "rE")


def fid_job(args):
    name, vname, bp, bn, e_old = args
    Z, N = AS.ALLOWED[name]
    out = {"bp": bp, "bn": bn, "E_dense_run_a2f6ddc4": e_old}
    kw = VARIANTS.get(vname, {})
    for mode in ("axis", "dense"):
        c = AS.AnchorSlater(Z, N, contraction=mode, **kw)
        t0 = time.perf_counter()
        d = c.energy(bp, bn, detail=True)
        out[mode] = {k: d[k] for k in KEYS}
        out[mode]["eval_s"] = time.perf_counter() - t0
    out["dE_axis_minus_dense_MeV"] = out["axis"]["E"] - out["dense"]["E"]
    out["dE_axis_minus_run_MeV"] = out["axis"]["E"] - e_old
    out["max_component_diff_MeV"] = max(abs(out["axis"][k] - out["dense"][k]) for k in KEYS)
    return name, vname, out


def radial_identity_job(args):
    name, K, seed = args
    Z, N = AS.ALLOWED[name]
    out = {}
    c0 = AS.AnchorSlater(Z, N)
    cK = AS.AnchorSlater(Z, N, n_rad_extra=K)
    b = (1.7, 1.65)
    out["E_K0"] = c0.energy(*b)
    out["E_K_theta0"] = cK.energy(*b)
    rng = np.random.default_rng(seed)
    th = 0.15 * rng.standard_normal(cK.n_theta)
    cK.set_theta(th)
    d = cK.energy(*b, detail=True)
    out["axis_theta"] = {k: d[k] for k in KEYS}
    # <r^2> from the Cartesian x^2 operator vs from the radial functions used by the V_LS fold
    r = np.linspace(1e-4, 20.0, 20001)
    for q, bq, Uq in (("p", b[0], cK.Up), ("n", b[1], cK.Un)):
        x2 = AS.onebody_1d(cK.B.nmax, bq)[2]
        cart = float(np.trace(Uq.conj() @ np.kron(cK.B.op1(x2), np.eye(2)) @ Uq.T).real)
        rad = sum((j2 + 1) * float(np.sum(R * R * r ** 4) * (r[1] - r[0])) for _, j2, R in cK._radial_orbitals(q, bq, r))
        out[f"r2_sum_{q}_cartesian"], out[f"r2_sum_{q}_radial"] = cart, rad
    if cK.B.nmax <= 4:
        cd = AS.AnchorSlater(Z, N, n_rad_extra=K, contraction="dense")
        dd = cd.energy(*b, detail=True, theta=th)
        out["dense_theta"] = {k: dd[k] for k in KEYS}
        out["max_component_diff_MeV"] = max(abs(d[k] - dd[k]) for k in KEYS)
    return name, K, out


def run_fidelity(procs):
    run = json.loads(RUN_JSON.read_text())
    assert run["code_sha256_16"] == "a2f6ddc4e2d3bd3e"
    jobs = []
    for name, vs in run["nuclei"].items():
        for vname, d in vs.items():
            if vname == "equal_b":
                jobs.append((name, "equal_b", d["b"], d["b"], d["E"]))
            else:
                jobs.append((name, vname, d["bp"], d["bn"], d["E"]))
    jobs.append(("4He", "primary@1.43", 1.43, 1.43, run["he4_at_b1.43"]["E"]))
    out = {"what": "fidelity", **host(), "code_sha256_16": code_hash(), "rows": {}, "radial_identity": {}}
    t0 = time.perf_counter()
    with mp.get_context("fork").Pool(procs, maxtasksperchild=1) as pool:
        for name, vname, d in pool.imap_unordered(fid_job, jobs):
            out["rows"][f"{name}/{vname}"] = d
            print(f"{name:5s} {vname:12s} axis-dense {d['dE_axis_minus_dense_MeV']:+.2e} axis-run "
                  f"{d['dE_axis_minus_run_MeV']:+.2e} maxcomp {d['max_component_diff_MeV']:.1e} "
                  f"t axis {d['axis']['eval_s']:.2f}s dense {d['dense']['eval_s']:.2f}s", flush=True)
        for name, K, d in pool.imap_unordered(radial_identity_job,
                                              [("4He", 2, 1), ("16O", 1, 2), ("40Ca", 1, 3), ("56Ni", 1, 4)]):
            out["radial_identity"][f"{name}/K{K}"] = d
            print(name, K, {k: v for k, v in d.items() if not isinstance(v, dict)},
                  d.get("max_component_diff_MeV"), flush=True)
    out["wall_s"] = time.perf_counter() - t0
    rows = out["rows"].values()
    out["summary"] = {"max_abs_dE_axis_minus_dense_MeV": max(abs(r["dE_axis_minus_dense_MeV"]) for r in rows),
                      "max_abs_dE_axis_minus_run_MeV": max(abs(r["dE_axis_minus_run_MeV"]) for r in rows),
                      "max_component_diff_MeV": max(r["max_component_diff_MeV"] for r in rows)}
    out["peak_rss_MiB"] = {"parent": rss_mib(), "largest_child": resource.getrusage(
        resource.RUSAGE_CHILDREN).ru_maxrss / (1024.0 ** 2 if sys.platform == "darwin" else 1024.0)}
    print(out["summary"])
    return out


# ----------------------------------------------------------------------------------------------
# radial freedom
# ----------------------------------------------------------------------------------------------
_CALC = {}


def _calc(name, K):
    if (name, K) not in _CALC:
        Z, N = AS.ALLOWED[name]
        _CALC[(name, K)] = AS.AnchorSlater(Z, N, n_rad_extra=K)
    return _CALC[(name, K)]


def _eval(args):
    name, K, x = args
    c = _calc(name, K)
    return c.energy(x[0], x[1], theta=x[2:])


H_FD = 1e-4


def radial_one(name, K, x0, pool):
    c = _calc(name, K)
    n = len(x0)
    stats = {"n_eval": 0, "n_grad": 0}

    def fg(x):
        pts = [x] + [x + H_FD * e for e in np.eye(n)] + [x - H_FD * e for e in np.eye(n)]
        vals = pool.map(_eval, [(name, K, p) for p in pts])
        stats["n_eval"] += len(pts); stats["n_grad"] += 1
        f = vals[0]
        g = (np.array(vals[1:n + 1]) - np.array(vals[n + 1:])) / (2 * H_FD)
        return f, g

    bounds = [(0.9, 3.5), (0.9, 3.5)] + [(None, None)] * (n - 2)
    t0 = time.perf_counter()
    res = minimize(fg, x0, jac=True, method="L-BFGS-B", bounds=bounds,
                   options={"ftol": 1e-12, "gtol": 2e-5, "maxiter": 400})
    wall = time.perf_counter() - t0
    t1 = time.perf_counter()
    d = c.energy(res.x[0], res.x[1], detail=True, theta=res.x[2:])
    t_eval = time.perf_counter() - t1
    d = {k: d[k] for k in KEYS + ("bp", "bn", "f_bar", "r_p", "r_n")}
    d.update({"K": K, "nmax": c.B.nmax, "n_cart": c.B.nc, "n_params": n, "theta": res.x[2:].tolist(),
              "converged": bool(res.success), "message": str(res.message), "nit": int(res.nit),
              "grad_inf": float(np.abs(res.jac).max()), "wall_s": wall, "eval_s": t_eval, **stats})
    return d, res.x


def run_radial(procs, kmax, nuclei):
    out = {"what": "radial", **host(), "code_sha256_16": code_hash(), "procs": procs, "h_fd": H_FD, "nuclei": {}}
    t_all = time.perf_counter()
    with mp.get_context("fork").Pool(procs) as pool:
        for name in nuclei:
            out["nuclei"][name] = {}
            x = np.array([1.7, 1.7])
            for K in range(kmax + 1):
                nth = _calc(name, K).n_theta
                if K > 0:   # warm start: previous optimum, new radial coefficients zero (same state, same E)
                    xp = [x[0], x[1]]
                    prev = AS.AnchorSlater(*AS.ALLOWED[name], n_rad_extra=K - 1)
                    th_old, off_old = x[2:], 0
                    th_new = []
                    for q in ("p", "n"):
                        for _, _, no in prev.blocks[q]:
                            blk = th_old[off_old: off_old + (K - 1) * no].reshape(K - 1, no); off_old += (K - 1) * no
                            th_new.append(np.vstack([blk, np.zeros((1, no))]).ravel())
                    x = np.concatenate([xp] + th_new)
                assert len(x) == nth + 2
                d, x = radial_one(name, K, x, pool)
                out["nuclei"][name][f"K{K}"] = d
                print(f"{name:5s} K={K} nmax={d['nmax']} E={d['E']:+.4f} bp={d['bp']:.4f} bn={d['bn']:.4f} "
                      f"rE={d['rE']:.4f} Sig={d['Sigma_bar']:.4f} params={d['n_params']} nit={d['nit']} "
                      f"|g|={d['grad_inf']:.1e} {d['message'][:30]} wall={d['wall_s']:.0f}s eval={d['eval_s']:.2f}s",
                      flush=True)
    out["wall_s"] = time.perf_counter() - t_all
    out["peak_rss_MiB"] = {"parent": rss_mib(), "largest_child": resource.getrusage(
        resource.RUSAGE_CHILDREN).ru_maxrss / (1024.0 ** 2 if sys.platform == "darwin" else 1024.0)}
    return out


# ----------------------------------------------------------------------------------------------
# cost with nonphysical occupations (energies discarded unread)
# ----------------------------------------------------------------------------------------------
def dummy_occupation(nmax_occ):
    protons = [(n, l, j2) for N in range(nmax_occ + 1) for l in range(N % 2, N + 1, 2)
               for n in [(N - l) // 2] for j2 in ((2 * l + 1, 2 * l - 1) if l else (1,))]
    neutrons = [(0, l, 2 * l + 1) for l in range(nmax_occ + 1)]
    return protons, neutrons


def cost_job(args):
    nmax_occ, K, mode, n_rep = args
    occ = dummy_occupation(nmax_occ)
    Z, N = (sum(j2 + 1 for _, _, j2 in s) for s in occ)
    assert (Z, N) not in RESERVED and (Z, N) not in set(AS.ALLOWED.values())
    t0 = time.perf_counter()
    c = AS.AnchorSlater(0, 0, occupation=occ, n_rad_extra=K, contraction=mode)
    t_build = time.perf_counter() - t0
    rng = np.random.default_rng(0)
    times = []
    for i in range(n_rep):
        th = 0.05 * rng.standard_normal(c.n_theta) if K else None
        t1 = time.perf_counter()
        _ = c.energy(2.0 + 0.01 * i, 2.1 - 0.01 * i, theta=th)   # discarded unread
        del _
        times.append(time.perf_counter() - t1)
    return {"nmax_occ": nmax_occ, "K": K, "mode": mode, "nmax": c.B.nmax, "n_cart": c.B.nc,
            "pair_cube_even": (c.B.cube(), len(c.B.P[0]))[1], "Z_dummy": Z, "N_dummy": N,
            "highest_subshell": "0%s%d/2" % ("spdfghi"[nmax_occ], 2 * nmax_occ + 1), "n_theta": c.n_theta,
            "build_s": t_build, "eval_s": times, "eval_s_median": float(np.median(times)),
            "peak_rss_MiB": rss_mib()}


def run_cost(procs, configs):
    out = {"what": "cost", **host(), "code_sha256_16": code_hash(), "threads": os.environ.get("OMP_NUM_THREADS"),
           "occupation_rule": "protons: all subshells of major shells 0..n_max; neutrons: 0l_{l+1/2}, l=0..n_max",
           "energies": "evaluated and discarded unread", "rows": []}
    ctx = mp.get_context("fork")
    for cfg in configs:   # one fresh process per row, run serially, so peak RSS and timing are per configuration
        with ctx.Pool(1, maxtasksperchild=1) as pool:
            d = pool.apply(cost_job, (cfg,))
        out["rows"].append(d)
        print(f"nmax_occ={d['nmax_occ']} K={d['K']} {d['mode']:5s} nmax={d['nmax']} nc={d['n_cart']} "
              f"build={d['build_s']:.2f}s eval={d['eval_s_median']:.2f}s peak={d['peak_rss_MiB']:.0f}MiB", flush=True)
    return out


def arg(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


if __name__ == "__main__":
    what = sys.argv[1]
    procs = int(arg("--procs", 4))
    if what == "fidelity":
        res = run_fidelity(procs)
    elif what == "radial":
        nuclei = arg("--nuclei", "4He,16O,40Ca,56Ni").split(",")
        assert all(n in AS.ALLOWED for n in nuclei)
        res = run_radial(procs, int(arg("--kmax", 2)), nuclei)
    elif what == "cost":
        spec = arg("--configs", "3:0:axis,4:0:axis,5:0:axis,6:0:axis,6:1:axis,6:2:axis,3:0:dense,4:0:dense")
        configs = [(int(a), int(b), m, int(arg("--reps", 3))) for a, b, m in (s.split(":") for s in spec.split(","))]
        res = run_cost(procs, configs)
    else:
        raise SystemExit(__doc__)
    res["argv"] = sys.argv[1:]
    pathlib.Path(arg("--json", f"anchor-slater-scale-{what}.json")).write_text(json.dumps(jsonable(res), indent=1))
