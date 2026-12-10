"""Ansatz modes: small motions inside his own Module 02 parametrisations, for the seeds (d, 3H, 3He, 4He) and every
section 11-12 architecture. Also: his own optimiser run to convergence, as a finding (not a replacement). OURS harness,
HIS ansatz code (run unchanged).

    uv run --no-project --with torch --with numpy --with scipy python proto/clebsch/wallchart/dynamics/ansatz.py [--only KEY,...]
        -> receipts/ansatz.json      (run on tosh/cake, never gold)

How his code is reused without copying it: Module 02 is imported unchanged (build_assemblies.load). We wrap three
names in its namespace while his own drivers run:
  * `minimize` / `minimize_scalar` (build_seed_blocks, M02 l.187-241): each call records the objective his code passes;
    its closure cells hold his `eval_blk` and `sp_a3` / `sp_4he` / the dimer spec list, so V(par) and the placement
    come from his functions;
  * `run_opt` (M02 l.345-353, sections 11-12): records his `fn_spec` for each architecture and returns his
    `eval_assembly` at the captured optimum (data/assemblies_capture.json `x_opt`) instead of re-optimising.
For each ansatz: V(x) and the knot placement x -> (centres, frames) are his. We then
  1. check the placement at his x against the capture;
  2. run his optimiser (Nelder-Mead, his clips are inside his maps) to convergence (maxiter 6000, xatol 1e-8) from his
     x and record how far it moves (centres in fm, frames in deg, V in MeV): a finding, not a replacement;
  3. at his own x (the published placement), take the gradient, the Hessian (central differences) and the kinetic
     metric of the induced rigid-body motion of the knots (masses M, inertia I1, I3 of dyn.py); parameters whose
     Jacobian vanishes (a clip saturated, M02 l.209/231/417/...) are frozen. Generalised eigenproblem -> modes.
     Modes are also given at the converged point (where the gradient vanishes, so the linearisation is exact).
The dimer (d, d_mir, nn0) ansatz is (ux, dl) of opt_dimer (M02 l.187-201): V(ux, dl) = eval_blk(sp(dl), ux), with sp(dl)
his recorded spec list with node b's phase set to dl (data, not code).
"""
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
import torch
import scipy.optimize as so
from scipy.linalg import eigh

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import dyn  # noqa: E402
import build_assemblies as BA  # noqa: E402

M = BA.load(BA.M02)
RP0, TP0 = M.build_arclength_tube(M.B_U_P, M.L_P, M.N_S)
RN0, TN0 = M.build_arclength_tube(M.B_U_N, M.L_N, M.N_S)
CAP = json.loads(BA.CAPTURE.read_text())["m02"]
H = 1e-4


def frame(sx, rf, gm):
    return M.frame_from_z_and_ref(np.asarray(sx, float), np.asarray(rf, float), float(gm))


# ------------------------------------------------------------------ record his ansätze by running his drivers
def record_seeds():
    rec = []
    real_min, real_ms = M.minimize, M.minimize_scalar

    def mini(fun, x0, **kw):
        res = real_min(fun, x0, **kw)
        rec.append(("min", fun, np.asarray(res.x, float)))
        return res

    def ms(fun, **kw):
        res = real_ms(fun, **kw)
        rec.append(("ms", fun, float(res.x)))
        return res

    M.minimize, M.minimize_scalar = mini, ms
    try:
        blks, meta = M.build_seed_blocks(RP0, TP0, RN0, TN0)
    finally:
        M.minimize, M.minimize_scalar = real_min, real_ms
    cells = lambda f: {n: c.cell_contents for n, c in zip(f.__code__.co_freevars, f.__closure__ or ())}
    out = {}
    # dimers: opt_dimer(p,n,coax) -> d, then d_mir, nn0 (M02 l.203-205). Each opt_dimer ends with v_dl(best) whose
    # inner minimize_scalar over ux is the last 'ms' record before the next dimer starts; its closure holds sp, eval_blk.
    dimer_names = ["d", "d_mir", "nn0"]
    k = 0
    i = 0
    while k < 3 and i < len(rec):
        # find the dl-optimiser (closure has v_dl) and take the ux-lambda recorded right after it
        kind, f, x = rec[i]
        if kind == "ms" and "v_dl" in cells(f):
            j = i + 1
            while j < len(rec) and not (rec[j][0] == "ms" and "sp" in cells(rec[j][1])):
                j += 1
            c = cells(rec[j][1])
            sp, ev = c["sp"], c["eval_blk"]
            dl_best = float(np.mod(x, 2 * np.pi / 3))
            ux_best = rec[j][2]

            def mk(sp=sp, ev=ev):
                def specs(par):
                    ux, dl = par
                    s2 = [sp[0], sp[1][:5] + (float(dl),)]
                    return ev(s2, float(ux))
                return specs
            out[dimer_names[k]] = {"eval": mk(), "x": np.array([ux_best, dl_best]), "par": ["ux", "dl"],
                                   "src": "M02 opt_dimer l.187-201"}
            k += 1
            i = j + 1
        else:
            i += 1
    mins = [r for r in rec if r[0] == "min"]
    for name, (kind, f, x), flag in zip(["3H", "3He", "4He"], mins[:3], [True, False, None]):
        c = cells(f)
        ev = c["eval_blk"]
        if "sp_a3" in c:
            sp3 = c["sp_a3"]
            out[name] = {"eval": (lambda par, ev=ev, sp3=sp3, fl=flag: ev(*sp3(par, fl))), "x": x,
                         "par": ["uy", "zr", "ga", "gb", "uxi"], "src": "M02 sp_a3 l.207-222"}
        else:
            sp4 = c["sp_4he"]
            out[name] = {"eval": (lambda par, ev=ev, sp4=sp4: ev(*sp4(par))), "x": x,
                         "par": ["uxn", "uz", "dl", "uxi"], "src": "M02 sp_4he l.229-241"}
    return blks, meta, out


def record_assemblies(blks):
    specs = []
    real = M.run_opt
    rows = CAP["rows"]

    def run_opt(fn_spec, seeds_, rp0_, tp0_, rn0_, tn0_, maxit=45):
        x = np.asarray(rows[len(specs)]["x_opt"], float)
        specs.append(fn_spec)
        return M.eval_assembly(*fn_spec(x), RP0, TP0, RN0, TN0, True), x

    M.run_opt = run_opt
    reg = {"seed_blocks": {}, "tournaments": {}, "rearrangement_paths": {}}
    import io
    import contextlib
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            M.run_sec11_lithium_rings_and_12c(blks, RP0, TP0, RN0, TN0, reg)
            M.run_sec12_be9_b10_c14_tournaments(blks, RP0, TP0, RN0, TN0, reg)
    finally:
        M.run_opt = real
    out = {}
    keymap = {}
    asm = json.loads(BA.OUT.read_text())
    for n in asm["nuclides"]:
        for v in n["variants"]:
            if v["key"].startswith("m02-") and v["key"][4:] not in ("p", "d", "3H", "3He", "4He"):
                keymap.setdefault(n["id"], []).append(v["key"])
    for q, (fn, row) in enumerate(zip(specs, rows)):
        def ev(par, fn=fn):
            nucs, uxi = fn(np.asarray(par, float))
            res = M.eval_assembly(nucs, uxi, RP0, TP0, RN0, TN0, True)
            return res[0], [(n[0], n[1], res[9][k], n[5], n[6], n[7]) for k, n in enumerate(nucs)], [n[2] for n in nucs]
        out[f"row{q}:{row['key']}:{row['arch']}"] = {"eval": ev, "x": np.asarray(row["x_opt"], float),
                                                     "par": [f"x{i}" for i in range(len(row["x_opt"]))],
                                                     "src": "M02 run_sec11/12 fn_spec", "capture": row}
    return out


# ------------------------------------------------------------------ geometry and mechanics of one ansatz
def unpack(ret):
    """eval_blk -> (V, nodes, xi); our assembly wrapper -> (V, nodes, tags). nodes: (name, ip, centre, rf, sx, gm)."""
    V, nodes = ret[0], ret[1]
    kinds = [1 if n[1] else 0 for n in nodes]
    C = np.array([n[2] for n in nodes], float)
    F = np.array([frame(n[4], n[3], n[5]) for n in nodes])
    return float(V), kinds, C, F


def jac(an, x):
    cols_x, cols_t = [], []
    for i in range(len(x)):
        e = np.zeros(len(x)); e[i] = H
        _, _, Cp, Fp = unpack(an["eval"](x + e))
        _, _, Cm, Fm = unpack(an["eval"](x - e))
        cols_x.append((Cp - Cm) / (2 * H))
        W = np.einsum("aij,akj->aik", Fp, Fm)
        cols_t.append(np.stack([W[:, 2, 1] - W[:, 1, 2], W[:, 0, 2] - W[:, 2, 0], W[:, 1, 0] - W[:, 0, 1]], -1) / (4 * H))
    return cols_x, cols_t


def vfun(an):
    return lambda x: unpack(an["eval"](np.asarray(x, float)))[0]


def hess(f, x):
    n = len(x)
    g, Hm = np.zeros(n), np.zeros((n, n))
    f0 = f(x)
    for i in range(n):
        e = np.zeros(n); e[i] = H
        g[i] = (f(x + e) - f(x - e)) / (2 * H)
        Hm[i, i] = (f(x + e) - 2 * f0 + f(x - e)) / H ** 2
        for j in range(i):
            d = np.zeros(n); d[j] = H
            Hm[i, j] = Hm[j, i] = (f(x + e + d) - f(x + e - d) - f(x - e + d) + f(x - e - d)) / (4 * H * H)
    return g, Hm


def modes_at(an, x, sysd):
    V, kinds, C, F = unpack(an["eval"](x))
    g, Hm = hess(vfun(an), x)
    Jx, Jt = jac(an, x)
    sys_ = sysd(kinds)
    Mv, I1, I3 = sys_.M.cpu().numpy(), sys_.I1.cpu().numpy(), sys_.I3.cpu().numpy()
    n = len(x)
    Mq = np.zeros((n, n))
    for a in range(len(C)):
        Iw = F[a] @ np.diag([I1[a], I1[a], I3[a]]) @ F[a].T
        for i in range(n):
            for j in range(n):
                Mq[i, j] += Mv[a] * Jx[i][a] @ Jx[j][a] + Jt[i][a] @ Iw @ Jt[j][a]
    act = [i for i in range(n) if Mq[i, i] > 1e-6 * max(1.0, np.max(np.diag(Mq)))]
    frozen = [i for i in range(n) if i not in act]
    Ha, Ma = Hm[np.ix_(act, act)], Mq[np.ix_(act, act)]
    w2, U = eigh(0.5 * (Ha + Ha.T), Ma)
    touch = dyn.touching_pairs(sys_, C - C.mean(0), F)
    out = []
    for k in range(len(act)):
        u = U[:, k] / math.sqrt(abs(U[:, k] @ Ma @ U[:, k]))
        dx = sum(u[q] * Jx[i] for q, i in enumerate(act))
        dth = sum(u[q] * Jt[i] for q, i in enumerate(act))
        vec = np.concatenate([dx, dth], 1)
        lab = dyn.label_mode(sys_, C - C.mean(0), F, vec.ravel(), touch)
        out.append({"omega2": float(w2[k]),
                    "hbar_omega_MeV": float(math.copysign(math.sqrt(abs(w2[k])), w2[k]) * dyn.HBAR_C),
                    "class": dyn.classify(lab), **{kk: lab[kk] for kk in ("f_trans", "f_twist", "f_tilt", "breathing", "gear")},
                    "q_vec": dict(zip([an["par"][i] for i in act], np.round(u, 6).tolist())),
                    "vec": np.round(vec, 6).tolist()})
    return {"V_MeV": V, "gradient": dict(zip(an["par"], g.tolist())),
            "gradient_active_norm": float(np.linalg.norm(g[act])) if act else 0.0,
            "frozen_params": [an["par"][i] for i in frozen], "n_negative": int(sum(m["omega2"] < 0 for m in out)),
            "knots": [{"kind": "p" if k else "n", "x": np.round(C[a] - C.mean(0), 6).tolist(),
                       "q": np.round(dyn.mat_to_quat(F[a]), 7).tolist()} for a, k in enumerate(kinds)],
            "modes": out}


def full_space(kinds, C, F):
    s = dyn.System(kinds, dtype=torch.float64, pauli=0.0, k_wall=0.0, device=torch.device("cpu"))
    t = lambda a: torch.tensor(a, dtype=torch.float64)[None]
    _, Ff, tf = s.forces(t(C), t(F))
    return float(Ff.norm(dim=-1).max()), float(tf.norm(dim=-1).max())


def analyse(name, an, sysd):
    t0 = time.time()
    x0 = np.asarray(an["x"], float)
    V0, kinds, C0, F0 = unpack(an["eval"](x0))
    rec = {"name": name, "src": an["src"], "params": an["par"], "x_his": x0.tolist(), "V_his_MeV": V0, "A": len(kinds)}
    if "capture" in an:
        cap = an["capture"]
        Cc = np.array([t["centre"] for t in cap["trefoils"]], float)
        Fc = np.array([t["frame"] for t in cap["trefoils"]], float)
        rec["capture_check"] = {"V_capture": cap["V_static_MeV"], "max_centre_err_fm": float(np.abs(Cc - C0).max()),
                                "max_frame_err": float(np.abs(Fc - F0).max())}
    rec["full_space_at_his"] = dict(zip(["max_force_MeV_fm", "max_torque_MeV"], full_space(kinds, C0, F0)))
    f = vfun(an)
    res = so.minimize(f, x0, method="Nelder-Mead", options={"maxiter": 6000, "xatol": 1e-8, "fatol": 1e-10,
                                                            "adaptive": len(x0) > 4})
    V1, _, C1, F1 = unpack(an["eval"](res.x))
    turn = np.degrees(np.arccos(np.clip((np.einsum("aij,aij->a", F0, F1) - 1) / 2, -1, 1)))
    rec["his_optimiser_converged"] = {
        "x": res.x.tolist(), "V_MeV": V1, "dV_MeV": V1 - V0, "nit": int(res.nit), "nfev": int(res.nfev),
        "max_centre_shift_fm": float(np.abs((C1 - C1.mean(0)) - (C0 - C0.mean(0))).max()),
        "max_knot_turn_deg": float(turn.max()),
        "full_space": dict(zip(["max_force_MeV_fm", "max_torque_MeV"], full_space(kinds, C1, F1)))}
    rec["modes_at_his"] = modes_at(an, x0, sysd)
    rec["modes_at_converged"] = modes_at(an, res.x, sysd)
    rec["wall_s"] = time.time() - t0
    mh, mc = rec["modes_at_his"], rec["modes_at_converged"]
    print(f"{name[:60]:60s} A={len(kinds):2d} V {V0:9.2f} -> {V1:9.2f} shift {rec['his_optimiser_converged']['max_centre_shift_fm']:.3f} fm "
          f"turn {turn.max():5.1f} deg | |g| his {mh['gradient_active_norm']:8.3f} conv {mc['gradient_active_norm']:.1e} | "
          f"hw {[round(m['hbar_omega_MeV']) for m in mc['modes']]} frozen {mc['frozen_params']}", flush=True)
    return rec


def main(argv):
    only = None
    if "--only" in argv:
        only = argv[argv.index("--only") + 1].split(",")
    cache = {}

    def sysd(kinds):
        k = tuple(kinds)
        if k not in cache:
            cache[k] = dyn.System(list(kinds), dtype=torch.float64, pauli=0.0, k_wall=0.0, device=torch.device("cpu"))
        return cache[k]

    blks, meta, seeds = record_seeds()
    # sanity: his seeds' V against the capture
    seed_v = {"d": meta["V_d"], "3H": meta["V_3H"], "3He": meta["V_3He"], "4He": meta["V_4He"]}
    asms = record_assemblies(blks)
    rows = []
    for name, an in list(seeds.items()) + list(asms.items()):
        if only and not any(o in name for o in only):
            continue
        rec = analyse(name, an, sysd)
        if name in seed_v:
            rec["V_recorded_by_his_code"] = seed_v[name]
        rows.append(rec)
        dyn.write(dyn.RECEIPTS / f"ansatz{dyn.TAG}.json", {"about": __doc__.split("\n\n")[0], **dyn.meta(), "rows": rows})


if __name__ == "__main__":
    main(sys.argv[1:])
