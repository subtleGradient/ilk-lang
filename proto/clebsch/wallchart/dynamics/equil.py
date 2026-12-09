"""Is each of his 25 placements an equilibrium? KKT test of his own Module 02 V under his own contact rule. OURS.

    uv run --no-project --with torch --with numpy --with scipy python proto/clebsch/wallchart/dynamics/equil.py [--all-variants]
        -> receipts/equil.json            (run on tosh/cake, not gold)

For a placement to be a static equilibrium of rigid bodies under V, every body's generalised force Q_b = (sum F,
sum tau about its centre) must be cancelled by contact forces at the pairs that touch. His contact rule (M02 l.90-104,
exact_steric_contact_scale) is a hard non-penetration constraint on station pairs at the sampled tau, so the only
admissible reactions are at station pairs that sit at contact (raw distance <= SHELL (rt_i + rt_j)). We ask:

    min_lambda || Q + J lambda ||   subject to   lambda_normal >= 0   (pushing apart only)
    contact law  'slip'  : normal reaction only (frictionless walls)
                 'mesh'  : normal >= 0 plus free tangential reaction (no-slip meshing teeth, tex l.707 read literally)
    bodies       'free'  : every nucleon its own rigid body (zoo.py C1)
                 'blocks': his rigid blocks (assemblies.json `block`; '' = a free nucleon), as his assemblies move them

A residual ~ 0 means the placement is an equilibrium of that mechanics (and a hard-contact dynamics started there
at T = 0 stays put). A large residual means it cannot be: something outside V and contact holds it in his code
(his symmetric ansatz and ray/scale parametrisation, M02 l.145-250, l.258-306).

V is HIS: Module 02 couplings, kappa = 0 (no Pauli stand-in), no OURS wall. Module 01 placements (8Be, 16O, some
variants) were produced by Module 01's own evaluator; Module 05 cores are alpha centres drawn with M02 blocks (OURS
drawing); both are tested on Module 02's V anyway and flagged.
"""
import json
import sys
from pathlib import Path

import numpy as np
import torch
from scipy.optimize import lsq_linear

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import dyn  # noqa: E402

SHELLS = (1.0005, 1.02)


def body_ids(trefs, mode):
    if mode == "free":
        return np.arange(len(trefs))
    lab, ids = {}, []
    for q, t in enumerate(trefs):
        b = t.get("block", "")
        if not b:
            b = f"_single{q}"
        ids.append(lab.setdefault(b, len(lab)))
    return np.array(ids)


def kkt(sys_, C, F, bodies, shell, law):
    t = lambda a: torch.tensor(np.asarray(a, float), dtype=torch.float64, device=sys_.dev)
    x, R = t(C)[None], t(F)[None]
    V, Fo, tau = sys_.forces(x, R)
    Fo, tau = Fo[0].cpu().numpy(), tau[0].cpu().numpy()
    nb = bodies.max() + 1
    Xb = np.stack([C[bodies == b].mean(0) for b in range(nb)])
    Q = np.zeros((nb, 6))
    for i in range(len(C)):
        b = bodies[i]
        Q[b, :3] += Fo[i]
        Q[b, 3:] += tau[i] + np.cross(C[i] - Xb[b], Fo[i])
    X, _ = sys_.stations(x, R)
    X = X[0].cpu().numpy()                                   # (A, T, NS, 3)
    I, J = sys_.I.cpu().numpy(), sys_.J.cpu().numpy()
    rs = sys_.rsum.cpu().numpy()
    cols, lb = [], []
    ncon = 0
    min_ratio = np.inf
    for p_, (i, j) in enumerate(zip(I, J)):
        if bodies[i] == bodies[j]:
            continue
        df = X[i][:, :, None, :] - X[j][:, None, :, :]
        r = np.linalg.norm(df, axis=-1)
        min_ratio = min(min_ratio, float((r / rs[p_]).min()))
        for (tt, a, b) in zip(*np.nonzero(r <= shell * rs[p_])):
            n = df[tt, a, b] / r[tt, a, b]
            dirs = [n]
            if law == "mesh":
                u = np.cross(n, [1.0, 0, 0]) if abs(n[0]) < 0.9 else np.cross(n, [0, 1.0, 0])
                u /= np.linalg.norm(u)
                dirs += [u, np.cross(n, u)]
            for k, dvec in enumerate(dirs):
                col = np.zeros((nb, 6))
                bi, bj = bodies[i], bodies[j]
                col[bi, :3] += dvec
                col[bi, 3:] += np.cross(X[i, tt, a] - Xb[bi], dvec)
                col[bj, :3] -= dvec
                col[bj, 3:] -= np.cross(X[j, tt, b] - Xb[bj], dvec)
                cols.append(col.ravel())
                lb.append(0.0 if k == 0 else -np.inf)
            ncon += 1
    q = Q.ravel()
    qn = float(np.linalg.norm(q))
    if cols:
        Jm = np.stack(cols, 1)
        res = lsq_linear(Jm, -q, bounds=(np.array(lb), np.full(len(lb), np.inf)), method="bvls", max_iter=5000)
        r = q + Jm @ res.x
        lam_n = res.x[np.array(lb) == 0.0]
    else:
        r = q
        lam_n = np.zeros(0)
    rr = r.reshape(nb, 6)
    return {"V_MeV": float(V[0]), "n_bodies": int(nb), "n_contacts": ncon, "min_gap_ratio_interbody": min_ratio,
            "Q_norm": qn, "Q_max_force_MeV_fm": float(np.abs(Q[:, :3]).max()) if nb else 0.0,
            "Q_max_torque_MeV": float(np.abs(Q[:, 3:]).max()) if nb else 0.0,
            "residual_norm": float(np.linalg.norm(r)), "residual_rel": float(np.linalg.norm(r) / qn) if qn else 0.0,
            "residual_max_force_MeV_fm": float(np.abs(rr[:, :3]).max()),
            "residual_max_torque_MeV": float(np.abs(rr[:, 3:]).max()),
            "sum_normal_reaction_MeV_fm": float(lam_n.sum())}


def main(argv):
    d = json.loads(dyn.ASSEMBLIES.read_text())
    rows = []
    for nuc in d["nuclides"]:
        vs = nuc["variants"] if "--all-variants" in argv else [v for v in nuc["variants"] if v["default"]]
        for v in vs:
            tr = v["trefoils"]
            if len(tr) < 2:
                continue
            kinds = [1 if t["kind"] == "p" else 0 for t in tr]
            C = np.array([t["centre"] for t in tr], float)
            C = C - C.mean(0)
            F = np.array([t["frame"] for t in tr], float)
            s = dyn.System(kinds, dtype=torch.float64, pauli=0.0, k_wall=0.0)
            rec = {"nuclide": nuc["id"], "variant": v["key"], "default": v["default"], "A": len(tr),
                   "source": "M01 evaluator" if v["key"].startswith("m01") else
                             "M05 alpha centres drawn with M02 blocks (OURS drawing)" if v["key"].startswith("m05") else "M02"}
            for mode in ("free", "blocks"):
                bodies = body_ids(tr, mode)
                if mode == "blocks" and bodies.max() + 1 == len(tr):
                    rec["blocks"] = "same as free (no multi-nucleon block)"
                    continue
                for law in ("slip", "mesh"):
                    for sh in SHELLS:
                        rec[f"{mode}/{law}/shell{sh}"] = kkt(s, C, F, bodies, sh, law)
            k = rec["free/slip/shell1.0005"]
            km = rec["free/mesh/shell1.0005"]
            print(f"{nuc['id']:5s} {v['key']:32s} A={len(tr):2d} V={k['V_MeV']:9.2f} |Q|max F {k['Q_max_force_MeV_fm']:8.2f} "
                  f"tau {k['Q_max_torque_MeV']:8.2f} | contacts {k['n_contacts']:4d} | free slip rel {k['residual_rel']:.3f} "
                  f"mesh rel {km['residual_rel']:.3f}" +
                  ("" if "blocks" in rec else f" | blocks slip {rec['blocks/slip/shell1.0005']['residual_rel']:.3f} "
                                              f"mesh {rec['blocks/mesh/shell1.0005']['residual_rel']:.3f}"), flush=True)
            rows.append(rec)
    out = {"about": __doc__.split("\n\n")[0] + " See equil.py docstring for the test.", "V": "Module 02 static V "
           "(HIS couplings, kappa=0, no wall), exact all-pairs", "shells": SHELLS, **dyn.meta(), "rows": rows}
    dyn.write(dyn.RECEIPTS / "equil.json", out)


if __name__ == "__main__":
    main(sys.argv[1:])
