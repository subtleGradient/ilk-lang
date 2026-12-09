"""Is his 4He seed stationary inside his own 4-parameter ansatz, while it is not stationary in the full space? OURS audit.

    uv run --no-project --with torch --with numpy --with scipy python proto/clebsch/wallchart/dynamics/he4_ansatz.py
        -> receipts/he4_ansatz.json     (run on tosh/cake)

His ansatz (M02 build_seed_blocks, l.224-241; tex l.850 Proposition prop:c2v_disphenoid):
  base positions P = (+1,+1,+e_z), (-1,-1,+e_z) [protons], (+e_x,-e_x,-e_z), (-e_x,+e_x,-e_z) [neutrons],
  e_x = exp(uxn), e_z = exp(uz); spin axes FIXED +-s_p = +-(-1,1,0)/sqrt2, +-s_n = +-(1,1,0)/sqrt2; reference vectors
  +-(-1,-1,0)/sqrt2, +-(-1,1,0)/sqrt2; phases 0, pi/3, dl, dl + pi/3; centres = xi P (rays from the mean, which is 0),
  xi = xi_touch(P, frames) (exact contact scale, M02 l.90-104) + uxi^2. Free parameters: (uxn, uz, dl, uxi).
We recover his optimum parameters from the captured placement, evaluate V with his own functions (frame_from_z_and_ref,
exact_steric_contact_scale, build_arclength_tube from Module 02; V = our exact pair energy, equal to his to 1e-13),
then compare the gradient of V along his 4 parameters with the full-space forces and torques.
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import dyn  # noqa: E402
import build_assemblies as BA  # noqa: E402

M = BA.load(BA.M02)
SP_P = np.array([-1., 1., 0.]) / math.sqrt(2)
SP_N = np.array([1., 1., 0.]) / math.sqrt(2)
BP_IN = np.array([-1., -1., 0.]) / math.sqrt(2)
BN_IN = np.array([-1., 1., 0.]) / math.sqrt(2)
KINDS = [1, 1, 0, 0]
SYS = dyn.System(KINDS, dtype=torch.float64, pauli=0.0, k_wall=0.0, device=torch.device("cpu"))
RP0, _ = M.build_arclength_tube(M.B_U_P, M.L_P, M.N_S)
RN0, _ = M.build_arclength_tube(M.B_U_N, M.L_N, M.N_S)
TAUS = np.linspace(0.0, 2.0 * np.pi / 3.0, M.N_TAU, endpoint=False)


def frames(dl):
    spec = [(+BP_IN, +SP_P, 0.0), (-BP_IN, -SP_P, math.pi / 3), (+BN_IN, +SP_N, dl), (-BN_IN, -SP_N, dl + math.pi / 3)]
    return np.array([M.frame_from_z_and_ref(s, r, g) for r, s, g in spec])


def placement(par):
    uxn, uz, dl, uxi = par
    ex, ez = math.exp(uxn), math.exp(uz)
    P = np.array([[1, 1, ez], [-1, -1, ez], [ex, -ex, -ez], [-ex, ex, -ez]], float)
    u = P - P.mean(0)
    F = frames(dl)
    rloc = np.zeros((M.N_TAU, 4, M.N_S, 3))
    for a in range(4):
        r0 = RP0 if KINDS[a] else RN0
        for it, t in enumerate(TAUS):
            rloc[it, a] = r0 @ (F[a] @ M.rot_z(t)).T
    iu, ju = np.triu_indices(4, 1)
    rt = np.where(np.array(KINDS) == 1, M.R_TP, M.R_TN)
    xit = M.exact_steric_contact_scale(u, rloc, iu, ju, rt[iu] + rt[ju]) * (1.0 + 1e-12)
    xi = xit + uxi ** 2
    return xi * u, F, xi, xit


def V(par):
    C, F, _, _ = placement(par)
    t = lambda a: torch.tensor(a, dtype=torch.float64)[None]
    return float(SYS.energy(t(C), t(F))[0])


def main():
    d = json.loads(dyn.ASSEMBLIES.read_text())
    v = next(v for n in d["nuclides"] if n["id"] == "4He" for v in n["variants"] if v["key"] == "m02-4He")
    tr = v["trefoils"]
    C0 = np.array([t["centre"] for t in tr], float)
    C0 -= C0.mean(0)
    F0 = np.array([t["frame"] for t in tr], float)
    # recover his parameters: p1 = xi (1, 1, ez), n1 = xi (ex, -ex, -ez); dl from n1's turn about its spin axis
    xi = C0[0, 0]
    ez = C0[0, 2] / xi
    ex = C0[2, 0] / xi
    Fd0 = frames(0.0)[2]
    rel = Fd0.T @ F0[2]
    dl = math.atan2(rel[1, 0], rel[0, 0])
    par = [math.log(ex), math.log(ez), dl, 0.0]
    _, _, _, xit = placement(par)
    par[3] = math.sqrt(max(0.0, xi - xit))
    Cr, Fr, xir, _ = placement(par)
    recon = {"max_centre_err_fm": float(np.abs(Cr - C0).max()), "max_frame_err": float(np.abs(Fr - F0).max()),
             "par": {"uxn": par[0], "uz": par[1], "dl": par[2], "uxi": par[3]}, "xi": xi, "xi_touch": xit}
    V0 = V(par)
    h = 1e-4
    g, H = np.zeros(4), np.zeros((4, 4))
    for i in range(4):
        e = np.zeros(4); e[i] = h
        g[i] = (V(np.add(par, e)) - V(np.subtract(par, e))) / (2 * h)
        for j in range(4):
            f = np.zeros(4); f[j] = h
            H[i, j] = (V(np.add(par, e + f)) - V(np.add(par, e - f)) - V(np.add(par, -e + f)) + V(np.add(par, -e - f))) / (4 * h * h)
    # full space forces/torques at his placement
    t = lambda a: torch.tensor(a, dtype=torch.float64)[None]
    _, Ff, tf = SYS.forces(t(C0), t(F0))
    Ff, tf = Ff[0].numpy(), tf[0].numpy()
    e3 = F0[:, :, 2]
    tw = (tf * e3).sum(1)
    out = {"about": __doc__.split("\n\n")[0], "reconstruction": recon, "V_MeV": V0,
           "V_recorded_by_his_code": json.loads(BA.CAPTURE.read_text())["m02"]["seed_meta"].get("V_4He"),
           "ansatz_gradient_MeV_per_unit": dict(zip(["uxn", "uz", "dl", "uxi"], g.tolist())),
           "ansatz_hessian_eigs": np.linalg.eigvalsh(0.5 * (H + H.T)).tolist(),
           "full_space": {"force_MeV_fm": np.round(Ff, 3).tolist(), "torque_MeV": np.round(tf, 3).tolist(),
                          "torque_about_own_spin_axis_MeV": np.round(tw, 3).tolist(),
                          "torque_tilting_spin_axis_MeV": np.round(np.linalg.norm(tf - tw[:, None] * e3, axis=1), 3).tolist(),
                          "max_force": float(np.abs(Ff).max()), "max_torque": float(np.abs(tf).max())},
           **dyn.meta()}
    # converge his own optimiser in his own parametrisation (his clip bounds kept: uxn, uz in [-2.5, 2.5])
    from scipy.optimize import minimize
    clip = lambda q: [min(2.5, max(-2.5, q[0])), min(2.5, max(-2.5, q[1])), q[2], q[3]]
    best = minimize(lambda q: V(clip(q)), par, method="Nelder-Mead",
                    options={"maxiter": 4000, "xatol": 1e-7, "fatol": 1e-9})
    pc = clip(best.x)
    Cc, Fc, xic, xitc = placement(pc)
    gc = np.zeros(4)
    for i in range(4):
        e = np.zeros(4); e[i] = h
        gc[i] = (V(clip(np.add(pc, e))) - V(clip(np.subtract(pc, e)))) / (2 * h)
    _, Ffc, tfc = SYS.forces(t(Cc), t(Fc))
    out["his_ansatz_converged"] = {
        "par": dict(zip(["uxn", "uz", "dl", "uxi"], [float(x) for x in pc])), "V_MeV": float(best.fun),
        "nit": int(best.nit), "gradient": gc.tolist(), "max_centre_shift_fm": float(np.abs(Cc - C0).max()),
        "max_frame_change": float(np.abs(Fc - F0).max()), "xi": xic, "xi_touch": xitc,
        "uz_at_clip_bound": bool(abs(pc[1]) > 2.5 - 1e-6),
        "full_space_max_force": float(Ffc.abs().max()), "full_space_max_torque": float(tfc.abs().max())}
    # ansatz normal modes at the converged point, uz held at its clip bound (an active constraint): coordinates
    # q = (uxn, dl, uxi); kinetic metric from the induced knot motion: translations M dx.dx + rotations I (dtheta)
    free = [0, 2, 3]
    def place_q(q):
        pp = list(pc); pp[0], pp[2], pp[3] = q
        return placement(pp)
    q0 = np.array([pc[0], pc[2], pc[3]])
    Hq = np.zeros((3, 3))
    for i in range(3):
        for j in range(3):
            e = np.zeros(3); e[i] = h; f = np.zeros(3); f[j] = h
            vv = lambda d: V([pc[0] + d[0], pc[1], pc[2] + d[1], pc[3] + d[2]])
            Hq[i, j] = (vv(e + f) - vv(e - f) - vv(-e + f) + vv(-e - f)) / (4 * h * h)
    Cq, Fq, _, _ = place_q(q0)
    Jx, Jth = [], []
    for i in range(3):
        e = np.zeros(3); e[i] = h
        Cp, Fp, _, _ = place_q(q0 + e)
        Cm, Fm, _, _ = place_q(q0 - e)
        Jx.append((Cp - Cm) / (2 * h))
        W = np.einsum("aij,akj->aik", Fp, Fm)          # Fp Fm^T ~ exp(2h [w]x)
        Jth.append(np.stack([W[:, 2, 1] - W[:, 1, 2], W[:, 0, 2] - W[:, 2, 0], W[:, 1, 0] - W[:, 0, 1]], -1) / (4 * h))
    Mq = np.zeros((3, 3))
    for a in range(4):
        m = SYS.M[a].item()
        Iw = Fq[a] @ np.diag([SYS.I1[a].item(), SYS.I1[a].item(), SYS.I3[a].item()]) @ Fq[a].T
        for i in range(3):
            for j in range(3):
                Mq[i, j] += m * Jx[i][a] @ Jx[j][a] + Jth[i][a] @ Iw @ Jth[j][a]
    from scipy.linalg import eigh
    w2, U = eigh(0.5 * (Hq + Hq.T), Mq)
    modes = []
    for k in range(3):
        u = U[:, k] / math.sqrt(U[:, k] @ Mq @ U[:, k])
        dx = sum(u[i] * Jx[i] for i in range(3))
        dth = sum(u[i] * Jth[i] for i in range(3))
        modes.append({"omega2": float(w2[k]), "hbar_omega_MeV": float(math.copysign(math.sqrt(abs(w2[k])), w2[k]) * dyn.HBAR_C),
                      "q_vec(uxn,dl,uxi)": u.tolist(),
                      "vec": np.round(np.concatenate([dx, dth], 1), 6).tolist()})
    out["ansatz_modes"] = {"about": "Small oscillations inside his own 4He ansatz (M02 l.224-241) at its converged "
                                    "optimum, uz held at his clip bound (-2.5, active). These are the only motions under "
                                    "which his placement is an equilibrium. vec[knot] = [dx,dy,dz,dthx,dthy,dthz], "
                                    "mass-normalised, as in dyn.json.",
                           "knots_converged": [{"x": np.round(Cq[a], 6).tolist(), "q": dyn.mat_to_quat(Fq[a])}
                                               for a in range(4)], "modes": modes}
    print(json.dumps(out, indent=1))
    dyn.write(dyn.RECEIPTS / "he4_ansatz.json", out)


if __name__ == "__main__":
    main()
