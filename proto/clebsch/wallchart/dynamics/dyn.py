"""Knot dynamics: trefoil nucleons as spinning rigid bodies (gyrostats) on Module 02's static V. UNRATIFIED, OURS.

The model is SPEC.md (same directory); this file is its reference implementation, batched over noise seeds with torch.

    PY="uv run --no-project --with torch --with numpy python proto/clebsch/wallchart/dynamics/dyn.py"
    $PY forces  [--nuc 4He]                  # analytic forces/torques vs torch autograd -> receipts/forces.json
    $PY energy  [--nucs 2H,3H,...]           # NVE drift at several h -> receipts/energy.json
    $PY modes   [--nucs ...]                 # quench + normal modes (rigid and gyroscopic) -> receipts/modes.json
    $PY kick    [--nucs ...]                 # kick one knot, watch neighbours -> receipts/kick.json
    $PY melt    [--nucs ...] [--seeds 64]    # noise sweep: bound fraction, phase lock, slips -> receipts/melt.json
    $PY export  [--nucs ...]                 # browser files -> out/<nuc>/dyn.json + traj-*.bin (gitignored)
    $PY all                                  # everything above, light nuclei

Env: DYN_DEVICE=cpu|cuda|mps, DYN_DTYPE=float64|float32. Every deviation from his code is labelled OURS in SPEC.md.
"""
import json
import math
import os
import sys
import time
from pathlib import Path

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
WALL = HERE.parent
ASSEMBLIES = WALL / "data" / "assemblies.json"
RECEIPTS = HERE / "receipts"
OUT = HERE / "out"

# ---------------------------------------------------------------- HIS constants (M02 l.32-54)
HBAR_C = 197.3269804
ALPHA = 1.0 / 137.035999084
M_P, M_N, M_E = 938.272088, 939.565420, 0.51099895
R_E = ALPHA * HBAR_C / M_E
KAP_HOOKE = ALPHA * (M_N ** 3) / (HBAR_C ** 2)
R_PI = HBAR_C / (KAP_HOOKE * ((R_E / 3.0) ** 2))
R_2PI = 0.5 * R_PI
R0_U, A_U = 0.6, 0.4
B_U = {0: math.sqrt(2.0) / 3.0, 1: math.sqrt(2.0) / 6.0}     # kind 0 = n, 1 = p
RST_N = 0.014954337
R_TN = HBAR_C / (math.sqrt(3.0) * M_N)
R_TP = HBAR_C / (math.sqrt(3.0) * M_P)
L_N = R_TN / RST_N
L_P = (M_N / M_P) * L_N
G_S, G_M, G_B, C_FB = 265.97, 506.16, 21.82, 37.92
R2_EP = 0.8195 ** 2
N_S, N_TAU = 18, 3
MASS = {0: M_N, 1: M_P}
RT = {0: R_TN, 1: R_TP}
LEN = {0: L_N, 1: L_P}
# T_rot (tex l.771, Module 00 l.146-147): hbar^2 / (2 M0 <rho^2>_n), 48 arc-length stations; we recompute it below
T_ROT_PAPER = 81.68

# ---------------------------------------------------------------- OURS defaults (SPEC.md)
K_WALL = float(os.environ.get("DYN_KWALL", "2000.0"))   # MeV/fm^2 per station pair (3.3)
H_DEFAULT = 0.02                                         # fm/c
PAULI = float(os.environ.get("DYN_PAULI", "0.0"))        # OURS Pauli stand-in kappa (SPEC 3.5); draft 2 default 0 = his V
GEAR_RG = 2.0                                            # friction shell, in units of rt_i + rt_j (4.1)
TETHER_KX, TETHER_KR = 3000.0, 1000.0                       # OURS 3.7 defaults (artistic "hold the paper's shape")
TAG = os.environ.get("DYN_TAG", "")                      # receipt suffix, e.g. -kappa0
D_BIND = 3.0                                             # fm, centre-graph edge for "still bound" (melt)


def dev():
    want = os.environ.get("DYN_DEVICE")
    if want:
        return torch.device(want)
    return torch.device("cuda" if torch.cuda.is_available() else "cpu")


DT = getattr(torch, os.environ.get("DYN_DTYPE", "float64"))


# ---------------------------------------------------------------- geometry (HIS: M02 build_arclength_tube l.121-142)
def arclength_tube(b_u, l_phys, n_s=N_S):
    n_f = 1800
    phi = np.linspace(0.0, 2.0 * np.pi, n_f, endpoint=False)
    dphi = 2.0 * np.pi / n_f
    er = np.column_stack([np.sin(2 * phi), -np.cos(2 * phi), np.zeros(n_f)])
    ep = np.column_stack([np.cos(2 * phi), np.sin(2 * phi), np.zeros(n_f)])
    ez = np.array([[0.0, 0.0, 1.0]])
    rho, w = R0_U + A_U * np.cos(3 * phi), b_u * np.sin(3 * phi)
    r_u = rho[:, None] * er + w[:, None] * ez
    r1_u = (-3 * A_U * np.sin(3 * phi))[:, None] * er + (2 * rho)[:, None] * ep + (3 * b_u * np.cos(3 * phi))[:, None] * ez
    js = np.linalg.norm(r1_u, axis=1)
    lam = l_phys / float(np.sum(js * dphi))
    s_cum = np.concatenate([[0.0], np.cumsum(lam * js * dphi)])
    r_fm = np.vstack([lam * r_u, lam * r_u[:1]])
    t_p = np.vstack([r1_u / js[:, None], (r1_u / js[:, None])[:1]])
    s_g = np.linspace(0.0, l_phys, n_s, endpoint=False)
    r_s = np.column_stack([np.interp(s_g, s_cum, r_fm[:, c]) for c in range(3)])
    t_s = np.column_stack([np.interp(s_g, s_cum, t_p[:, c]) for c in range(3)])
    t_s /= np.linalg.norm(t_s, axis=1, keepdims=True)
    return r_s, t_s


def rot_z(t):
    c, s = math.cos(t), math.sin(t)
    return np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]])


def inertia(kind, n=20000):
    """(I1, I3) of the curve with mass M spread uniformly over arc length (SPEC 2; the rule of Module 00's <rho^2>)."""
    b, L, M = B_U[kind], LEN[kind], MASS[kind]
    ph = np.linspace(0, 2 * np.pi, n, endpoint=False)
    rho = R0_U + A_U * np.cos(3 * ph)
    r = np.c_[rho * np.sin(2 * ph), -rho * np.cos(2 * ph), b * np.sin(3 * ph)]
    d = np.gradient(r, axis=0)
    js = np.linalg.norm(d, axis=1)
    w = js / js.sum()
    lam = L / (js.sum())
    r = r * lam
    x2, y2, z2 = (w * r[:, 0] ** 2).sum(), (w * r[:, 1] ** 2).sum(), (w * r[:, 2] ** 2).sum()
    return M * 0.5 * (x2 + y2 + 2 * z2), M * (x2 + y2)


def t_rot_his():
    """Module 00's T_rot: 48 arc-length stations of the neutron, M0 = (Mp + Mn)/2."""
    r, _ = arclength_tube(B_U[0], L_N, 48)
    rho2 = float(np.mean(r[:, 0] ** 2 + r[:, 1] ** 2))
    return HBAR_C ** 2 / (2.0 * 0.5 * (M_P + M_N) * rho2), rho2


OMEGA_S = None


def omega_s():
    """Synchronous spin rate, hbar omega_s = T_rot (SPEC H3), c/fm."""
    global OMEGA_S
    if OMEGA_S is None:
        OMEGA_S = t_rot_his()[0] / HBAR_C
    return OMEGA_S


def kind_consts(spin="sync"):
    out = {}
    for k in (0, 1):
        I1, I3 = inertia(k)
        S = {"sync": I3 * omega_s(), "half": 0.5 * HBAR_C, "off": 0.0}[spin]
        out[k] = dict(M=MASS[k], I1=I1, I3=I3, S=S, rt=RT[k], ds=LEN[k] / N_S, L=LEN[k], b_u=B_U[k])
    return out


_TPL = {}


def templates():
    """LOC, TAN: (2 kinds, N_TAU, N_S, 3), tau_t = t 2pi/9 (M02: tau in [0, 2pi/3), N_TAU = 3)."""
    if not _TPL:
        taus = np.linspace(0.0, 2.0 * np.pi / 3.0, N_TAU, endpoint=False)
        loc, tan = [], []
        for k in (0, 1):
            r0, t0 = arclength_tube(B_U[k], LEN[k])
            loc.append(np.stack([r0 @ rot_z(t).T for t in taus]))
            tan.append(np.stack([t0 @ rot_z(t).T for t in taus]))
        _TPL["LOC"], _TPL["TAN"] = np.stack(loc), np.stack(tan)
    return _TPL["LOC"], _TPL["TAN"]


# ---------------------------------------------------------------- rotations
def skew(v):
    z = torch.zeros_like(v[..., 0])
    return torch.stack([torch.stack([z, -v[..., 2], v[..., 1]], -1),
                        torch.stack([v[..., 2], z, -v[..., 0]], -1),
                        torch.stack([-v[..., 1], v[..., 0], z], -1)], -2)


def rodrigues(v):
    """exp([v]x) for rotation vectors v (..., 3)."""
    th2 = (v * v).sum(-1, keepdim=True)
    small = th2 < 1e-12
    vs = torch.where(small, torch.ones_like(v), v)          # keep the unused branch's gradient finite
    th = (vs * vs).sum(-1, keepdim=True).sqrt()
    K = skew(vs / th)
    s = torch.sin(th)[..., None]
    c = torch.cos(th)[..., None]
    eye = torch.eye(3, dtype=v.dtype, device=v.device).expand(K.shape)
    R = eye + s * K + (1 - c) * (K @ K)
    Rs = eye + skew(v) + 0.5 * (skew(v) @ skew(v))
    return torch.where(small[..., None], Rs, R)


def rotz_t(a):
    c, s = torch.cos(a), torch.sin(a)
    z, o = torch.zeros_like(a), torch.ones_like(a)
    return torch.stack([torch.stack([c, -s, z], -1), torch.stack([s, c, z], -1), torch.stack([z, z, o], -1)], -2)


def orthonormalise(R):
    u, _, vh = torch.linalg.svd(R)
    return u @ vh


def mat_to_quat(m):
    m = np.asarray(m, float)
    w = math.sqrt(max(0.0, 1 + m[0, 0] + m[1, 1] + m[2, 2])) / 2
    x = math.copysign(math.sqrt(max(0.0, 1 + m[0, 0] - m[1, 1] - m[2, 2])) / 2, m[2, 1] - m[1, 2])
    y = math.copysign(math.sqrt(max(0.0, 1 - m[0, 0] + m[1, 1] - m[2, 2])) / 2, m[0, 2] - m[2, 0])
    z = math.copysign(math.sqrt(max(0.0, 1 - m[0, 0] - m[1, 1] + m[2, 2])) / 2, m[1, 0] - m[0, 1])
    return [w, x, y, z]


def mats_to_quats(R):
    """(..., 3, 3) torch -> (..., 4) wxyz, sign fixed w >= 0 (vectorised Shepperd-free; fine for export)."""
    Rn = R.detach().cpu().double().numpy()
    sh = Rn.shape[:-2]
    q = np.array([mat_to_quat(m) for m in Rn.reshape(-1, 3, 3)]).reshape(*sh, 4)
    return q


# ---------------------------------------------------------------- the system
class System:
    """One nuclide: kinds, per-knot constants, station templates, pair lists. Batched states are (B, A, ...)."""

    def __init__(self, kinds, spin="sync", device=None, dtype=None, k_wall=None, pauli=None):
        self.dev = device or dev()
        self.dt = dtype or DT
        self.kinds = np.asarray(kinds, int)
        self.A = len(self.kinds)
        self.spin = spin
        self.k_wall = K_WALL if k_wall is None else k_wall
        self.pauli = PAULI if pauli is None else pauli
        kc = kind_consts(spin)
        t = lambda a: torch.tensor(np.asarray(a, float), dtype=self.dt, device=self.dev)
        self.M = t([kc[k]["M"] for k in self.kinds])
        self.I1 = t([kc[k]["I1"] for k in self.kinds])
        self.I3 = t([kc[k]["I3"] for k in self.kinds])
        self.S = t([kc[k]["S"] for k in self.kinds])
        self.rt = t([kc[k]["rt"] for k in self.kinds])
        self.ds = t([kc[k]["ds"] for k in self.kinds])
        LOC, TAN = templates()
        self.LOC = t(LOC[self.kinds])          # (A, T, NS, 3)
        self.TAN = t(TAN[self.kinds])
        iu = np.triu_indices(self.A, 1)
        self.I = torch.tensor(iu[0], device=self.dev)
        self.J = torch.tensor(iu[1], device=self.dev)
        self.P = len(iu[0])
        self.pp = t((self.kinds[iu[0]] == 1) & (self.kinds[iu[1]] == 1))
        self.like = t(self.kinds[iu[0]] == self.kinds[iu[1]])
        self.fac = self.ds[self.I] * self.ds[self.J] / (4 * math.pi * N_TAU)
        self.sig2 = self.rt[self.I] ** 2 + self.rt[self.J] ** 2
        self.rsum = self.rt[self.I] + self.rt[self.J]
        self.kc = kc
        self.tether = None                     # OURS 3.7: (x0 (A,3), R0 (A,3,3), k_x MeV/fm^2, k_r MeV)

    def set_tether(self, C0, F0, k_x=200.0, k_r=50.0):
        t = lambda a: torch.tensor(np.asarray(a, float), dtype=self.dt, device=self.dev)
        self.tether = (t(C0), t(F0), float(k_x), float(k_r))

    def tether_terms(self, x, R):
        """V = k_x/2 sum |x - x0|^2 + k_r/2 sum (3 - tr(R0^T R)); F = -k_x (x - x0); tau = -k_r/2 vee(M - M^T),
        M = R R0^T, vee(W) = (W32, W13, W21)."""
        x0, R0, kx, kr = self.tether
        dx = x - x0[None]
        M = R @ R0.transpose(-1, -2)[None]
        W = M - M.transpose(-1, -2)
        vee = torch.stack([W[..., 2, 1], W[..., 0, 2], W[..., 1, 0]], -1)
        V = 0.5 * kx * (dx * dx).sum((1, 2)) + 0.5 * kr * (3 - M.diagonal(dim1=-2, dim2=-1).sum(-1)).sum(1)
        return V, -kx * dx, -0.5 * kr * vee

    def cS(self, s):
        """scalar coefficient per pair: -G_S + C_FB max(0, -s) (HIS) + kappa G_S (1 + s)/2 for like pairs (OURS
        Pauli stand-in, zoo.py PAULI; kappa = self.pauli)."""
        return -G_S + C_FB * torch.clamp(-s, min=0.0) + self.pauli * G_S * 0.5 * (1.0 + s) * self.like[None]

    # ---- stations
    def stations(self, x, R):
        X = x[:, :, None, None, :] + torch.einsum("baij,atsj->batsi", R, self.LOC)
        T = torch.einsum("baij,atsj->batsi", R, self.TAN)
        return X, T

    # ---- energy, differentiable (used for autograd checks, quench, Hessian)
    def energy(self, x, R, parts=False):
        X, T = self.stations(x, R)
        I, J = self.I, self.J
        df = X[:, I, :, :, None, :] - X[:, J, :, None, :, :]           # (B,P,T,a,b,3)
        r2 = (df * df).sum(-1)
        u = r2 + self.sig2[None, :, None, None, None]
        d = u.sqrt()
        g = R_E ** 2 / (u + R_E ** 2)
        fS = g * torch.exp(-d / R_2PI) / d
        fM = g * torch.exp(-d / R_PI) / d
        tdot = torch.einsum("zptak,zptck->zptac", T[:, I], T[:, J])
        e3 = R[..., :, 2]
        s = (e3[:, I] * e3[:, J]).sum(-1)                                # (B,P)
        cS = self.cS(s)
        fac = self.fac[None]
        vS = cS * fS.sum((2, 3, 4)) * fac
        vM = -G_M * (tdot * fM).sum((2, 3, 4)) * fac
        vB = G_B * (1.0 / (u * u)).sum((2, 3, 4)) * fac
        r = r2.clamp(min=1e-30).sqrt()
        pen = torch.clamp(self.rsum[None, :, None, None, None] - r, min=0.0)
        vW = (self.k_wall / N_TAU) * 0.5 * (pen * pen).sum((2, 3, 4))
        dc2 = ((x[:, I] - x[:, J]) ** 2).sum(-1)
        vC = self.pp[None] * ALPHA * HBAR_C / torch.sqrt(dc2 + R2_EP)
        tot = (vS + vM + vB + vW + vC).sum(1)
        if self.tether is not None:
            tot = tot + self.tether_terms(x, R)[0]
        if parts:
            return tot, dict(S=vS.sum(1), M=vM.sum(1), B=vB.sum(1), wall=vW.sum(1), C=vC.sum(1))
        return tot

    # ---- analytic forces and torques (SPEC 3.2-3.4, 4.1); the port contract
    def forces(self, x, R, w=None, gamma_gear=0.0):
        """-> V (B,), F (B,A,3), tau (B,A,3). With gamma_gear > 0 and w = (velocity, slow angular velocity), each
        (B,A,3), the friction forces (OURS 4.1, not part of V) are included."""
        B = x.shape[0]
        X, T = self.stations(x, R)
        I, J = self.I, self.J
        Xi, Xj = X[:, I], X[:, J]
        Ti, Tj = T[:, I], T[:, J]
        df = Xi[:, :, :, :, None, :] - Xj[:, :, :, None, :, :]
        r2 = (df * df).sum(-1)
        u = r2 + self.sig2[None, :, None, None, None]
        d = u.sqrt()
        g = R_E ** 2 / (u + R_E ** 2)
        eS = torch.exp(-d / R_2PI)
        eM = torch.exp(-d / R_PI)
        fS = g * eS / d
        fM = g * eM / d
        base = -1.0 / (u + R_E ** 2) - 0.5 / u
        fSp = fS * (base - 0.5 / (d * R_2PI))
        fMp = fM * (base - 0.5 / (d * R_PI))
        tdot = torch.einsum("zptak,zptck->zptac", Ti, Tj)
        e3 = R[..., :, 2]
        s = (e3[:, I] * e3[:, J]).sum(-1)
        cS = self.cS(s)
        fac = self.fac[None, :, None, None, None]
        cSx = cS[:, :, None, None, None]
        r = r2.clamp(min=1e-30).sqrt()
        kw = self.k_wall / N_TAU
        pen = torch.clamp(self.rsum[None, :, None, None, None] - r, min=0.0)
        v = fac * (cSx * fS - G_M * tdot * fM + G_B / (u * u)) + kw * 0.5 * pen * pen
        dvdu = fac * (cSx * fSp - G_M * tdot * fMp - 2 * G_B / (u * u * u)) - kw * pen / (2 * r)
        Fab = -2.0 * dvdu[..., None] * df                                   # force on station ia from jb
        Fia = Fab.sum(4)                                                    # (B,P,T,a,3)
        Fjb = -Fab.sum(3)                                                   # (B,P,T,b,3)
        # tangent terms: dv/dT_ia = -fac G_M fM T_jb
        Gia = -(fac * G_M * fM)[..., None] * Tj[:, :, :, None, :, :]
        Gia = Gia.sum(4)
        Gjb = -(fac * G_M * fM)[..., None] * Ti[:, :, :, :, None, :]
        Gjb = Gjb.sum(3)
        F = torch.zeros(B, self.A, 3, dtype=x.dtype, device=x.device)
        tau = torch.zeros_like(F)
        armi = Xi - x[:, I, None, None, :]
        armj = Xj - x[:, J, None, None, :]
        F.index_add_(1, I, Fia.sum((2, 3)))
        F.index_add_(1, J, Fjb.sum((2, 3)))
        ti = torch.cross(armi, Fia, dim=-1).sum((2, 3)) + torch.cross(Ti, -Gia, dim=-1).sum((2, 3))
        tj = torch.cross(armj, Fjb, dim=-1).sum((2, 3)) + torch.cross(Tj, -Gjb, dim=-1).sum((2, 3))
        # spin-axis terms (C_FB, and the OURS Pauli stand-in): tau_i = -(dcS/ds) sumS (e3_i x e3_j)
        sumS = fS.sum((2, 3, 4)) * self.fac[None]
        dcs = -C_FB * (s < 0) + 0.5 * self.pauli * G_S * self.like[None]
        cr = torch.cross(e3[:, I], e3[:, J], dim=-1)
        ti = ti - (dcs * sumS)[..., None] * cr
        tj = tj + (dcs * sumS)[..., None] * cr
        tau.index_add_(1, I, ti)
        tau.index_add_(1, J, tj)
        # Coulomb
        dc = x[:, I] - x[:, J]
        dc2 = (dc * dc).sum(-1)
        q = self.pp[None] * ALPHA * HBAR_C / torch.sqrt(dc2 + R2_EP)
        fC = (q / (dc2 + R2_EP))[..., None] * dc                           # -dV/dx_i
        F.index_add_(1, I, fC)
        F.index_add_(1, J, -fC)
        V = v.sum((2, 3, 4)).sum(1) + q.sum(1)
        if self.tether is not None:
            Vt, Ft, tt = self.tether_terms(x, R)
            V, F, tau = V + Vt, F + Ft, tau + tt
        if gamma_gear and w is not None:
            Ff, tf = self.friction(x, R, X, df, r, w[0], w[1], gamma_gear)
            F, tau = F + Ff, tau + tf
        return V, F, tau

    def friction(self, x, R, X, df, r, vel, omg, gamma_gear):
        """OURS 4.1: tangential drag between stations within 1.5 (rt_i + rt_j)."""
        I, J = self.I, self.J
        rg = GEAR_RG * self.rsum[None, :, None, None, None]
        wgt = torch.clamp(1.0 - r / rg, min=0.0) / N_TAU                      # (B,P,T,a,b)
        armi = X[:, I] - x[:, I, None, None, :]
        armj = X[:, J] - x[:, J, None, None, :]
        ui = vel[:, I, None, None, :] + torch.cross(omg[:, I, None, None, :].expand_as(armi), armi, dim=-1)
        uj = vel[:, J, None, None, :] + torch.cross(omg[:, J, None, None, :].expand_as(armj), armj, dim=-1)
        vr = ui[:, :, :, :, None, :] - uj[:, :, :, None, :, :]
        nh = df / r[..., None]
        vt = vr - (vr * nh).sum(-1, keepdim=True) * nh
        Fab = -gamma_gear * wgt[..., None] * vt
        Fia, Fjb = Fab.sum(4), -Fab.sum(3)
        F = torch.zeros_like(x)
        tau = torch.zeros_like(x)
        F.index_add_(1, I, Fia.sum((2, 3)))
        F.index_add_(1, J, Fjb.sum((2, 3)))
        tau.index_add_(1, I, torch.cross(armi, Fia, dim=-1).sum((2, 3)))
        tau.index_add_(1, J, torch.cross(armj, Fjb, dim=-1).sum((2, 3)))
        return F, tau

    # ---- kinematics
    def omega(self, R, L):
        """slow angular velocity from total L (SPEC 2)."""
        e3 = R[..., :, 2]
        lam = L - self.S[None, :, None] * e3
        I1, I3 = self.I1[None, :, None], self.I3[None, :, None]
        return lam / I1 + (1 / I3 - 1 / I1) * (e3 * lam).sum(-1, keepdim=True) * e3

    def kinetic(self, p, R, L):
        e3 = R[..., :, 2]
        lam = L - self.S[None, :, None] * e3
        lb = torch.einsum("baji,baj->bai", R, lam)
        Iv = torch.stack([self.I1, self.I1, self.I3], -1)[None]
        return (p * p / (2 * self.M[None, :, None])).sum((1, 2)) + (0.5 * lb * lb / Iv).sum((1, 2))

    def drift(self, R, L, h):
        """exact free gyrostat flow (SPEC 5)."""
        e3 = R[..., :, 2]
        I1, I3 = self.I1[None, :, None], self.I3[None, :, None]
        Om = L / I1
        c = (e3 * L).sum(-1) * (1 / self.I3 - 1 / self.I1)[None] - self.S[None] / self.I3[None]
        return rodrigues(Om * h) @ R @ rotz_t(c * h)

    def ostep(self, p, R, L, h, T, gamma, gen):
        if gamma <= 0:
            return p, L
        c = math.exp(-gamma * h)
        sq = math.sqrt(max(0.0, 1 - c * c))
        Tt = T if torch.is_tensor(T) else torch.tensor(T, dtype=p.dtype, device=p.device)
        Tt = Tt.reshape(-1, 1, 1) if Tt.dim() else Tt
        xi = torch.randn(p.shape, generator=gen, dtype=p.dtype, device="cpu").to(p.device)
        p = c * p + sq * torch.sqrt(self.M[None, :, None] * Tt) * xi
        e3 = R[..., :, 2]
        lam = L - self.S[None, :, None] * e3
        lb = torch.einsum("baji,baj->bai", R, lam)
        Iv = torch.stack([self.I1, self.I1, self.I3], -1)[None]
        xi = torch.randn(lb.shape, generator=gen, dtype=p.dtype, device="cpu").to(p.device)
        lb = c * lb + sq * torch.sqrt(Iv * Tt) * xi
        L = torch.einsum("baij,baj->bai", R, lb) + self.S[None, :, None] * e3
        return p, L

    def run(self, st, steps, h=H_DEFAULT, T=0.0, gamma=0.0, gamma_gear=0.0, gen=None, every=0, cb=None):
        """BAOAB with exact gyrostat drift. st = dict(x, p, R, L). Returns st (and calls cb every `every` steps)."""
        x, p, R, L = st["x"], st["p"], st["R"], st["L"]
        gen = gen or torch.Generator().manual_seed(0)
        Minv = 1.0 / self.M[None, :, None]

        def fz(x, R, p, L):
            if gamma_gear:
                return self.forces(x, R, w=(p * Minv, self.omega(R, L)), gamma_gear=gamma_gear)
            return self.forces(x, R)

        V, F, tau = st.get("_f") or fz(x, R, p, L)
        for n in range(steps):
            p = p + 0.5 * h * F
            L = L + 0.5 * h * tau
            x = x + 0.5 * h * p * Minv
            R = self.drift(R, L, 0.5 * h)
            p, L = self.ostep(p, R, L, h, T, gamma, gen)
            x = x + 0.5 * h * p * Minv
            R = self.drift(R, L, 0.5 * h)
            if n % 50 == 49:
                R = orthonormalise(R)
            V, F, tau = fz(x, R, p, L)
            p = p + 0.5 * h * F
            L = L + 0.5 * h * tau
            if every and (n + 1) % every == 0 and cb:
                cb(n + 1, dict(x=x, p=p, R=R, L=L, V=V))
        return dict(x=x, p=p, R=R, L=L, V=V, _f=(V, F, tau))


# ---------------------------------------------------------------- loading
def load_nuclide(nid, key=None):
    d = json.loads(ASSEMBLIES.read_text())
    for n in d["nuclides"]:
        if n["id"] == nid:
            v = next(v for v in n["variants"] if (v["key"] == key if key else v["default"]))
            tr = v["trefoils"]
            kinds = [1 if t["kind"] == "p" else 0 for t in tr]
            C = np.array([t["centre"] for t in tr], float)
            F = np.array([t["frame"] for t in tr], float)
            return dict(id=nid, key=v["key"], kinds=kinds, C=C - C.mean(0), F=F, names=[t.get("name", "") for t in tr],
                        Z=n["Z"], N=n["N"])
    raise KeyError(nid)


def at_rest(sys_, C, F, B=1):
    t = lambda a: torch.tensor(np.asarray(a, float), dtype=sys_.dt, device=sys_.dev)
    x = t(C)[None].repeat(B, 1, 1)
    R = t(F)[None].repeat(B, 1, 1, 1)
    p = torch.zeros_like(x)
    L = sys_.S[None, :, None] * R[..., :, 2]
    return dict(x=x, p=p, R=R, L=L)


_QCACHE = {}


def quench(sys_, C, F, tmax=2000.0, h=0.01, gamma=0.5, tol=1e-6):
    """Nearest minimum of V from the placement (OURS): damped dynamics with spin off (T = 0, gamma = 0.5 c/fm,
    i.e. the gradient flow's basin, not a global search), then an L-BFGS polish. -> C, F, info."""
    key = (tuple(sys_.kinds), np.round(np.asarray(C), 9).tobytes(), np.round(np.asarray(F), 9).tobytes(), sys_.k_wall,
           sys_.pauli, None if sys_.tether is None else sys_.tether[2:])
    if key in _QCACHE:
        return _QCACHE[key]
    t = lambda a: torch.tensor(np.asarray(a, float), dtype=torch.float64, device=sys_.dev)
    s0 = System(sys_.kinds, spin="off", device=sys_.dev, dtype=torch.float64, k_wall=sys_.k_wall, pauli=sys_.pauli)
    s0.tether = sys_.tether
    x0, R0 = t(C), t(F)
    E0 = float(s0.energy(x0[None], R0[None])[0])
    st = at_rest(s0, C, F)
    tt = 0.0
    while tt < tmax:
        st = s0.run(st, 500, h=h, gamma=gamma)
        tt += 500 * h
        V, Fq, tq = st["_f"]
        if float(Fq.norm(dim=-1).max()) < 1e-3 and float(tq.norm(dim=-1).max()) < 1e-3:
            break
    xa, Ra = st["x"][0].detach(), orthonormalise(st["R"][0].detach())
    dx = torch.zeros_like(xa, requires_grad=True)
    th = torch.zeros_like(xa, requires_grad=True)
    opt = torch.optim.LBFGS([dx, th], lr=1, max_iter=200, tolerance_grad=1e-11, tolerance_change=1e-15,
                            line_search_fn="strong_wolfe", history_size=50)

    def clos():
        opt.zero_grad()
        E = s0.energy((xa + dx)[None], (rodrigues(th) @ Ra)[None])[0]
        E.backward()
        return E

    opt.step(clos)
    x1 = (xa + dx).detach()
    R1 = orthonormalise((rodrigues(th) @ Ra).detach())
    x1 = x1 - x1.mean(0)
    V1, Fq, tq = s0.forces(x1[None], R1[None])
    turn = torch.arccos(torch.clamp(((R0.transpose(-1, -2) @ R1).diagonal(dim1=-2, dim2=-1).sum(-1) - 1) / 2, -1, 1))
    ax = torch.rad2deg(torch.arccos(torch.clamp((R0[:, :, 2] * R1[:, :, 2]).sum(-1), -1, 1)))
    info = {"V_placement": E0, "V_quench": float(V1[0]), "t_relax_fm_c": tt, "max_force": float(Fq.norm(dim=-1).max()),
            "max_torque": float(tq.norm(dim=-1).max()),
            "rms_shift_fm": float(((x1 - (x0 - x0.mean(0))) ** 2).sum(-1).mean().sqrt()),
            "max_turn_deg": float(torch.rad2deg(turn.max())), "max_spin_axis_change_deg": float(ax.max()),
            "min_gap_over_rsum": min_gap(s0, x1, R1),
            "min_gap_over_rsum_placement": min_gap(s0, x0, R0)}
    out = (x1.cpu().numpy(), R1.cpu().numpy(), info)
    _QCACHE[key] = out
    return out


def min_gap(sys_, x, R):
    if sys_.P == 0:
        return None
    X, _ = sys_.stations(x[None], R[None])
    df = X[:, sys_.I, :, :, None, :] - X[:, sys_.J, :, None, :, :]
    r = (df * df).sum(-1).sqrt().amin((2, 3, 4))
    return float((r / sys_.rsum[None]).min())


# ---------------------------------------------------------------- normal modes
def hessian(sys_, C, F):
    t = lambda a: torch.tensor(np.asarray(a, float), dtype=torch.float64, device=sys_.dev)
    x0, R0 = t(C), t(F)
    A = sys_.A

    def f(z):
        z = z.reshape(A, 6)
        return sys_.energy((x0 + z[:, :3])[None], (rodrigues(z[:, 3:]) @ R0)[None])[0]

    z0 = torch.zeros(6 * A, dtype=torch.float64, device=sys_.dev)
    H = torch.autograd.functional.hessian(f, z0)
    return 0.5 * (H + H.T)


def mass_matrix(sys_, R):
    A = sys_.A
    Mm = np.zeros((6 * A, 6 * A))
    G = np.zeros((6 * A, 6 * A))
    for i in range(A):
        Mm[6 * i:6 * i + 3, 6 * i:6 * i + 3] = np.eye(3) * float(sys_.M[i])
        Rb = R[i]
        Iw = Rb @ np.diag([float(sys_.I1[i]), float(sys_.I1[i]), float(sys_.I3[i])]) @ Rb.T
        Mm[6 * i + 3:6 * i + 6, 6 * i + 3:6 * i + 6] = Iw
        e3 = Rb[:, 2]
        S = float(sys_.S[i])
        sk = np.array([[0, -e3[2], e3[1]], [e3[2], 0, -e3[0]], [-e3[1], e3[0], 0]])
        G[6 * i + 3:6 * i + 6, 6 * i + 3:6 * i + 6] = -S * sk      # I th'' + S (th' x e3) = -K th
    return Mm, G


def touching_pairs(sys_, C, F, shell=GEAR_RG):
    """station pairs (i, a, j, b, t) within shell (rt_i + rt_j) at equilibrium."""
    t = lambda a: torch.tensor(np.asarray(a, float), dtype=torch.float64, device=sys_.dev)
    X, _ = sys_.stations(t(C)[None], t(F)[None])
    X = X[0].cpu().numpy()                                         # (A, T, NS, 3)
    out = []
    I, J = sys_.I.cpu().numpy(), sys_.J.cpu().numpy()
    rs = sys_.rsum.cpu().numpy()
    for p_, (i, j) in enumerate(zip(I, J)):
        df = X[i][:, :, None, :] - X[j][:, None, :, :]
        r = np.linalg.norm(df, axis=-1)
        for (tt, a, b) in zip(*np.nonzero(r < shell * rs[p_])):
            out.append((i, j, tt, a, b, X[i, tt, a], X[j, tt, b]))
    return out


def label_mode(sys_, C, F, vec, touch):
    """vec (6A,) real. Shares, breathing, gear no-slip index, lockstep pattern (SPEC 6)."""
    A = sys_.A
    z = vec.reshape(A, 6)
    dx, dth = z[:, :3], z[:, 3:]
    M = sys_.M.cpu().numpy()
    I1, I3 = sys_.I1.cpu().numpy(), sys_.I3.cpu().numpy()
    e3 = F[:, :, 2]
    tw = (dth * e3).sum(1)
    tilt = dth - tw[:, None] * e3
    kt = (M * (dx ** 2).sum(1)).sum()
    kw = (I3 * tw ** 2).sum()
    kl = (I1 * (tilt ** 2).sum(1)).sum()
    tot = kt + kw + kl + 1e-300
    cm = (M[:, None] * C).sum(0) / M.sum()
    rel = C - cm
    br = abs((M[:, None] * rel * dx).sum()) / (math.sqrt((M[:, None] * rel ** 2).sum() * (M[:, None] * dx ** 2).sum()) + 1e-300)
    num = den = 0.0
    pair_sign = {}
    for (i, j, tt, a, b, Xa, Xb) in touch:
        ua = dx[i] + np.cross(dth[i], Xa - C[i])
        ub = dx[j] + np.cross(dth[j], Xb - C[j])
        n = Xa - Xb
        n = n / (np.linalg.norm(n) + 1e-300)
        ta = ua - (ua @ n) * n
        tb = ub - (ub @ n) * n
        s = np.linalg.norm(ta) + np.linalg.norm(tb)
        num += np.linalg.norm(ta - tb)
        den += s
        pair_sign[(i, j)] = float(np.sign(dth[i] @ dth[j]))
    gear = 1.0 - num / den if den > 1e-12 else None
    signs = list(pair_sign.values())
    lock = ("counter" if all(s < 0 for s in signs) else "co" if all(s > 0 for s in signs) else "mixed") if signs else None
    return {"f_trans": kt / tot, "f_twist": kw / tot, "f_tilt": kl / tot, "breathing": br, "gear": gear,
            "lockstep": lock, "n_touch_pairs": len(pair_sign)}


def classify(lab):
    if lab["f_trans"] > 0.6 and lab["breathing"] > 0.8:
        return "breathing"
    if lab["f_twist"] > 0.6:
        return ("gear twist (rolling)" if (lab["gear"] or 0) > 0.6 else "twist (sliding)")
    if lab["f_tilt"] > 0.6:
        return "axis wobble"
    if lab["f_trans"] > 0.6:
        return "translation (shear/bend)"
    return "mixed"


def modes(sys_, C, F):
    H = hessian(sys_, C, F).cpu().numpy()
    Mm, G = mass_matrix(sys_, F)
    A = sys_.A
    # rigid: K v = w^2 M v
    Lc = np.linalg.cholesky(Mm)
    Li = np.linalg.inv(Lc)
    Ks = Li @ H @ Li.T
    ev, U = np.linalg.eigh(Ks)
    V = Li.T @ U
    touch = touching_pairs(sys_, C, F)
    rigid = []
    for k in range(len(ev)):
        w2 = ev[k]
        v = V[:, k]
        v = v / math.sqrt(v @ Mm @ v)
        lab = label_mode(sys_, C, F, v, touch)
        rigid.append({"omega2": float(w2), "omega_c_per_fm": float(math.copysign(math.sqrt(abs(w2)), w2)),
                      "hbar_omega_MeV": float(math.copysign(math.sqrt(abs(w2)), w2) * HBAR_C),
                      "period_fm_c": float(2 * math.pi / math.sqrt(abs(w2))) if abs(w2) > 1e-12 else None,
                      "class": classify(lab), **lab, "vec": np.round(v.reshape(A, 6), 6).tolist()})
    # gyroscopic: M q'' + G q' + K q = 0  ->  first order
    n = 6 * A
    Mi = np.linalg.inv(Mm)
    Asys = np.block([[np.zeros((n, n)), np.eye(n)], [-Mi @ H, -Mi @ G]])
    lam, W = np.linalg.eig(Asys)
    gyro = []
    order = np.argsort(np.abs(lam.imag))
    seen = set()
    for k in order:
        if lam[k].imag < -1e-12:
            continue
        key = round(float(lam[k].imag), 9)
        if key in seen:
            continue
        seen.add(key)
        q = W[:n, k]
        ph = np.angle(q[np.argmax(np.abs(q))])
        qr = (q * np.exp(-1j * ph)).real
        nr = math.sqrt(abs(qr @ Mm @ qr)) or 1.0
        qr = qr / nr
        lab = label_mode(sys_, C, F, qr, touch)
        gyro.append({"omega_c_per_fm": float(lam[k].imag), "growth": float(lam[k].real),
                     "hbar_omega_MeV": float(lam[k].imag * HBAR_C), "class": classify(lab), **lab,
                     "vec": np.round(qr.reshape(A, 6), 6).tolist()})
    return rigid, gyro, H


# ---------------------------------------------------------------- twist (gear phase) diagnostics
def twist_angles(R, Req):
    """swing-twist about each knot's own e3: angle of Req^T R about body z, in (-pi, pi]. (B, A)."""
    Q = Req.transpose(-1, -2)[None] @ R if Req.dim() == 3 else Req.transpose(-1, -2) @ R
    return torch.atan2(Q[..., 1, 0] - Q[..., 0, 1], Q[..., 0, 0] + Q[..., 1, 1])


def contact_graph(sys_, C, F):
    pairs = sorted({(int(i), int(j)) for (i, j, *_r) in touching_pairs(sys_, C, F)})
    return pairs


def bound_fraction(x, dbind=D_BIND):
    """fraction of batch members whose centre graph (edges < dbind) is connected."""
    B, A, _ = x.shape
    if A < 2:
        return 1.0, torch.ones(B, dtype=torch.bool)
    D = torch.cdist(x, x)
    adj = (D < dbind).to(x.dtype)
    reach = torch.zeros(B, A, dtype=x.dtype, device=x.device)
    reach[:, 0] = 1
    for _ in range(A):
        reach = torch.clamp(reach + torch.einsum("bij,bj->bi", adj, reach), max=1)
    ok = reach.min(1).values > 0.5
    return float(ok.double().mean()), ok


# ---------------------------------------------------------------- commands
LIGHT = ["1H", "2H", "3H", "3He", "4He", "6Li", "7Li", "8Be", "12C"]


def nucs_arg(argv):
    for k, a in enumerate(argv):
        if a == "--nucs":
            return argv[k + 1].split(",")
    return LIGHT


def opt(argv, name, default, cast=float):
    return cast(argv[argv.index(name) + 1]) if name in argv else default


def write(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = Path(str(path) + ".tmp")
    tmp.write_text(json.dumps(obj, indent=1, default=float) + "\n")
    os.replace(tmp, path)


def meta():
    return {"device": str(dev()), "dtype": str(DT), "torch": torch.__version__, "k_wall": K_WALL,
            "omega_s": omega_s(), "T_rot_recomputed": t_rot_his()[0], "T_rot_paper": T_ROT_PAPER,
            "when": time.strftime("%Y-%m-%d %H:%M:%S")}


def cmd_forces(argv):
    nid = opt(argv, "--nuc", "4He", str)
    n = load_nuclide(nid)
    s = System(n["kinds"], dtype=torch.float64)
    if "--tether" in argv:
        s.set_tether(n["C"], n["F"])
    st = at_rest(s, n["C"], n["F"])
    gen = torch.Generator().manual_seed(3)
    x = st["x"] + 0.05 * torch.randn(st["x"].shape, generator=gen, dtype=torch.float64).to(s.dev)
    th = (0.3 * torch.randn(st["x"].shape, generator=gen, dtype=torch.float64)).to(s.dev)
    R = rodrigues(th) @ st["R"]
    # push into the wall a bit too: shrink
    x = 0.93 * x
    V, F, tau = s.forces(x, R)
    xa = x.clone().requires_grad_(True)
    tha = torch.zeros_like(x, requires_grad=True)
    E = s.energy(xa, rodrigues(tha) @ R)
    E.sum().backward()
    rec = {"nuclide": nid, "V_forces": float(V[0]), "V_energy": float(E[0]),
           "max_abs_dF": float((F + xa.grad).abs().max()), "max_abs_F": float(F.abs().max()),
           "max_abs_dtau": float((tau + tha.grad).abs().max()), "max_abs_tau": float(tau.abs().max()),
           "min_gap_over_rsum": min_gap(s, x[0], R[0]), **meta()}
    # zoo fidelity: V without the wall equals zoo.energy(rc=None) at the paper placement
    try:
        sys.path.insert(0, str(WALL))
        import zoo
        s0 = System(n["kinds"], dtype=torch.float64, k_wall=0.0)
        e_ours = float(s0.energy(*[torch.tensor(a, dtype=torch.float64, device=s0.dev)[None] for a in (n["C"], n["F"])])[0])
        e_zoo, ratio = zoo.energy(n["C"], n["F"], np.array(n["kinds"]), rc=None)
        rec.update({"V_ours_nowall_at_placement": e_ours, "V_zoo_exact": e_zoo, "zoo_min_contact_ratio": ratio,
                    "abs_diff_vs_zoo": abs(e_ours - e_zoo)})
    except Exception as ex:  # zoo needs scipy and his module; optional here
        rec["zoo_check"] = f"skipped: {type(ex).__name__}: {ex}"
    print(json.dumps(rec, indent=1))
    write(RECEIPTS / f"forces{TAG}.json", rec)


def cmd_energy(argv):
    out = []
    for nid in nucs_arg(argv):
        n = load_nuclide(nid)
        if len(n["kinds"]) < 2:
            continue
        s = System(n["kinds"], dtype=torch.float64)
        C, F, qi = quench(s, n["C"], n["F"])
        hs = [float(v) for v in opt(argv, "--hs", "0.01,0.02,0.05", str).split(",")]
        spins = opt(argv, "--spins", "sync,off", str).split(",")
        for spin in spins:
            s2 = System(n["kinds"], spin=spin, dtype=torch.float64)
            for h in hs:
                st = at_rest(s2, C, F)
                gen = torch.Generator().manual_seed(1)
                # give it a thermal kick (T = 1 MeV, then NVE)
                st["p"], st["L"] = s2.ostep(st["p"], st["R"], st["L"], 1.0, 1.0, 50.0, gen)
                H0 = float(s2.kinetic(st["p"], st["R"], st["L"])[0] + s2.energy(st["x"], st["R"])[0])
                Es = []
                tot = opt(argv, "--t", 100.0)
                steps = int(tot / h)

                def cb(nn, z):
                    Es.append(float(s2.kinetic(z["p"], z["R"], z["L"])[0] + z["V"][0]))

                t0 = time.time()
                st = s2.run(st, steps, h=h, every=max(1, steps // 200), cb=cb)
                Es = np.array(Es)
                Ltot = (st["L"] + torch.cross(st["x"], st["p"], dim=-1)).sum(1)[0]
                rec = {"nuclide": nid, "spin": spin, "h": h, "t_total": tot, "H0": H0,
                       "max_abs_dH": float(np.abs(Es - H0).max()), "rms_dH": float(np.sqrt(((Es - H0) ** 2).mean())),
                       "drift_dH_end": float(Es[-1] - H0), "kinetic0": float(H0 - float(s2.energy(*[torch.tensor(a, dtype=torch.float64, device=s2.dev)[None] for a in (C, F)])[0])),
                       "P_total_end": float(st["p"].sum(1).norm()), "L_total_end": Ltot.cpu().numpy().tolist(),
                       "wall_s": time.time() - t0}
                print(json.dumps(rec), flush=True)
                out.append(rec)
    write(RECEIPTS / f"energy{TAG}.json", {"about": "NVE energy conservation (T=1 MeV start, then gamma=0, no friction). "
                                              "H = kinetic(slow) + V. OURS.", **meta(), "rows": out})


def cmd_modes(argv):
    out = []
    for nid in nucs_arg(argv):
        n = load_nuclide(nid)
        if len(n["kinds"]) < 2:
            continue
        s = System(n["kinds"], dtype=torch.float64)
        C, F, qi = quench(s, n["C"], n["F"])
        rigid, gyro, _ = modes(s, C, F)
        sg = System(n["kinds"], spin="off", dtype=torch.float64)
        nz = [m for m in rigid if abs(m["omega2"]) > 1e-6]
        neg = [m for m in rigid if m["omega2"] < -1e-6]
        rec = {"nuclide": nid, "key": n["key"], "A": len(n["kinds"]), "quench": qi,
               "n_zero": 6 * len(n["kinds"]) - len(nz), "n_negative": len(neg),
               "contact_pairs": contact_graph(s, C, F),
               "rigid": [{k: v for k, v in m.items() if k != "vec"} for m in rigid],
               "gyro": [{k: v for k, v in m.items() if k != "vec"} for m in gyro]}
        print(f"{nid}: quench dV={qi['V_quench'] - qi['V_placement']:+.3f} MeV shift {qi['rms_shift_fm']:.3f} fm "
              f"turn {qi['max_turn_deg']:.1f} deg; negative {len(neg)}", flush=True)
        for m in rigid:
            if abs(m["omega2"]) > 1e-6:
                print(f"   rigid {m['hbar_omega_MeV']:9.3f} MeV  {m['class']:24s} tr {m['f_trans']:.2f} tw {m['f_twist']:.2f} "
                      f"tl {m['f_tilt']:.2f} br {m['breathing']:.2f} gear {m['gear'] if m['gear'] is None else round(m['gear'], 2)} {m['lockstep']}")
        out.append(rec)
    write(RECEIPTS / f"modes{TAG}.json", {"about": "Quench to the nearest minimum of V (Module 02 + OURS wall), then "
                                             "normal modes: rigid (no spin) and gyroscopic (spin sync). OURS.",
                                    **meta(), "rows": out})


def cmd_kick(argv):
    out = []
    for nid in nucs_arg(argv):
        n = load_nuclide(nid)
        A = len(n["kinds"])
        if A < 2:
            continue
        s = System(n["kinds"], dtype=torch.float64)
        C, F, qi = quench(s, n["C"], n["F"])
        touch = contact_graph(s, C, F)
        for kind_k, gg in (("twist", 0.0), ("twist", 200.0), ("push", 0.0)):
            st = at_rest(s, C, F)
            e3 = st["R"][0, 0, :, 2]
            if kind_k == "twist":
                st["L"][0, 0] += s.I3[0] * 0.05 * e3
            else:
                d = torch.tensor(C[0] - C.mean(0), dtype=s.dt, device=s.dev)
                d = d / (d.norm() + 1e-12) if d.norm() > 1e-6 else torch.tensor([1.0, 0, 0], dtype=s.dt, device=s.dev)
                st["p"][0, 0] += s.M[0] * 0.05 * d
            Req = st["R"][0].clone()
            rows = []

            def cb(nn, z):
                tw = twist_angles(z["R"], Req)[0].cpu().numpy()
                w = s.omega(z["R"], z["L"])[0]
                wt = (w * z["R"][0, :, :, 2]).sum(-1).cpu().numpy()
                ke = (z["p"][0] ** 2).sum(-1) / (2 * s.M) + 0.5 * (s.omega(z["R"], z["L"])[0] * (z["L"][0] - s.S[:, None] * z["R"][0, :, :, 2])).sum(-1)
                rows.append({"t": nn * 0.02, "twist_deg": np.round(np.degrees(tw), 3).tolist(),
                             "omega_twist": np.round(wt, 5).tolist(), "ke_MeV": np.round(ke.cpu().numpy(), 5).tolist(),
                             "disp_fm": np.round((z["x"][0] - torch.tensor(C, dtype=s.dt, device=s.dev)).norm(dim=-1).cpu().numpy(), 4).tolist()})

            s.run(st, 2500, h=0.02, gamma_gear=gg, every=25, cb=cb)
            ke = np.array([r["ke_MeV"] for r in rows])
            first = {}
            for k in range(1, A):
                hit = np.nonzero(ke[:, k] > 0.1 * ke[:, 0].max())[0]
                first[k] = float(rows[hit[0]]["t"]) if len(hit) else None
            nb = [j for (i, j) in touch if i == 0] + [i for (i, j) in touch if j == 0]
            ow = np.array([r["omega_twist"] for r in rows])
            corr = {}
            for j in nb:
                a, b = ow[:, 0], ow[:, j]
                corr[j] = float(np.corrcoef(a, b)[0, 1]) if a.std() > 0 and b.std() > 0 else None
            rec = {"nuclide": nid, "kick": kind_k, "gamma_gear": gg, "neighbours_of_0": nb,
                   "t_first_10pct_ke": first, "twist_rate_corr_with_kicked": corr,
                   "ke_share_end": (ke[-1] / ke[-1].sum()).round(3).tolist(), "samples": rows[::4]}
            print(json.dumps({k: v for k, v in rec.items() if k != "samples"}), flush=True)
            out.append(rec)
    write(RECEIPTS / f"kick{TAG}.json", {"about": "Kick knot 0 (twist about its e3 by 0.05 c/fm, or push 0.05c outward) "
                                            "at T=0 from the quench minimum; 50 fm/c, h=0.02. OURS.", **meta(),
                                   "rows": out})


def cmd_melt(argv):
    seeds = int(opt(argv, "--seeds", 64))
    temps = [float(t) for t in opt(argv, "--temps", "0.1,0.25,0.5,1,2,2.42,4,8,16", str).split(",")]
    tot = opt(argv, "--t", 200.0)
    gamma = opt(argv, "--gamma", 0.05)
    h = opt(argv, "--h", 0.02)
    out = []
    for nid in nucs_arg(argv):
        n = load_nuclide(nid)
        A = len(n["kinds"])
        if A < 2:
            continue
        s64 = System(n["kinds"], dtype=torch.float64)
        C, F, qi = quench(s64, n["C"], n["F"])
        touch = contact_graph(s64, C, F)
        s = System(n["kinds"])
        rows = []
        t0 = time.time()
        for T in temps:
            st = at_rest(s, C, F, seeds)
            Req = st["R"][0].clone()
            gen = torch.Generator().manual_seed(int(11 + 1000 * T))
            steps = int(tot / h)
            z0 = dict(last=torch.zeros(seeds, A, device=s.dev, dtype=s.dt),
                      unw=torch.zeros(seeds, A, device=s.dev, dtype=s.dt), lock=[], bound=[], rg=[])
            I = torch.tensor([p[0] for p in touch], device=s.dev, dtype=torch.long)
            J = torch.tensor([p[1] for p in touch], device=s.dev, dtype=torch.long)

            def cb(nn, z):
                tw = twist_angles(z["R"], Req)
                dlt = torch.remainder(tw - z0["last"] + math.pi, 2 * math.pi) - math.pi
                z0["unw"] = z0["unw"] + dlt
                z0["last"] = tw
                if touch:
                    z0["lock"].append(z0["unw"][:, I] - z0["unw"][:, J])
                z0["bound"].append(bound_fraction(z["x"])[1])
                xc = z["x"] - z["x"].mean(1, keepdim=True)
                z0["rg"].append((xc * xc).sum(-1).mean(1).sqrt())

            s.run(st, steps, h=h, T=T, gamma=gamma, gen=gen, every=50, cb=cb)
            bound = torch.stack(z0["bound"], 0)
            ever_unbound = (~bound).any(0)
            first = torch.where((~bound).any(0), (~bound).double().argmax(0).double() * 50 * h,
                                torch.full((seeds,), float("nan"), dtype=torch.float64, device=bound.device))
            r = {"T_MeV": T, "frac_unbound": float(ever_unbound.double().mean()),
                 "median_t_unbind_fm_c": float(torch.nanmedian(first)) if ever_unbound.any() else None,
                 "rg_fm_mean_2nd_half": float(torch.stack(z0["rg"], 0)[len(z0["rg"]) // 2:].mean())}
            if touch:
                rel = torch.stack(z0["lock"], 0)
                rr = rel[rel.shape[0] // 2:]
                r["rel_twist_std_deg"] = float(torch.rad2deg(rr.std(0)).mean())
                r["lock_order_C3"] = float(torch.cos(3 * (rr - rr.mean(0, keepdim=True))).mean())
                r["slipped_pairs_frac"] = float(((rel.max(0).values - rel.min(0).values) > 2 * math.pi / 3).double().mean())
                r["abs_twist_std_deg"] = float(torch.rad2deg(z0["unw"].std(0)).mean())
            rows.append(r)
            print(nid, json.dumps(r), flush=True)
        out.append({"nuclide": nid, "A": A, "contact_pairs": touch, "seeds": seeds, "t_total": tot, "gamma": gamma,
                    "h": h, "rg_quench_fm": float(np.sqrt(((C - C.mean(0)) ** 2).sum(1).mean())),
                    "wall_s": time.time() - t0, "rows": rows})
        write(RECEIPTS / f"melt{TAG}.json", {"about": "Langevin noise sweep from the quench minimum. unbound = centre "
                                           f"graph (edges < {D_BIND} fm) disconnected at any sample (every 1 fm/c). "
                                           "rel_twist = relative own-axis turn of touching pairs (gear phase), second "
                                           "half of the run. slipped = relative turn spanned > 120 deg (one C3 tooth). "
                                           "OURS.", **meta(), "rows": out})


def cmd_export(argv):
    LOC, TAN = templates()
    for nid in nucs_arg(argv):
        n = load_nuclide(nid)
        A = len(n["kinds"])
        s = System(n["kinds"], dtype=torch.float64)
        if A >= 2:
            C, F, qi = quench(s, n["C"], n["F"])
            rigid, gyro, _ = modes(s, C, F)
        else:
            C, F, qi, rigid, gyro = n["C"], n["F"], {}, [], []
        held = {}
        st_ = System(n["kinds"], dtype=torch.float64)
        if A >= 2:
            st_.set_tether(n["C"], n["F"], TETHER_KX, TETHER_KR)
            Ch, Fh, qh = quench(st_, n["C"], n["F"])
            rh, gh, _ = modes(st_, Ch, Fh)
            held = {"about": f"OURS, artistic: tether to the paper's placement (SPEC 3.7, k_x = {TETHER_KX} MeV/fm^2, "
                             f"k_r = {TETHER_KR} MeV) holds his shape; modes then mix his V with the tether",
                    "k_x": TETHER_KX, "k_r": TETHER_KR,
                    "knots": [{"x": np.round(Ch[i], 6).tolist(), "q": np.round(mat_to_quat(Fh[i]), 7).tolist()}
                              for i in range(A)], "quench": qh,
                    "modes_rigid": [m for m in rh if abs(m["omega2"]) > 1e-6],
                    "modes_gyro": [m for m in gh if abs(m["omega_c_per_fm"]) > 1e-6]}
        d = OUT / nid
        d.mkdir(parents=True, exist_ok=True)
        trajs = []
        for name, T, kick, gg in (("kick-twist", 0.0, "twist", 0.0), ("kick-twist-gear", 0.0, "twist", 200.0),
                                  ("noise-0.5", 0.5, None, 0.0), ("noise-2.42", 2.42, None, 0.0),
                                  ("relax-from-paper", 0.0, "paper", 0.0), ("held-noise-0.5", 0.5, "held", 0.0)):
            if kick in ("paper", "held") and A < 2:
                continue
            sx = st_ if kick == "held" else s
            st = at_rest(sx, *((n["C"] - n["C"].mean(0), n["F"]) if kick == "paper" else
                               (Ch, Fh) if kick == "held" else (C, F)))
            if kick == "twist":
                st["L"][0, 0] += s.I3[0] * 0.05 * st["R"][0, 0, :, 2]
            frames = []

            def cb(nn, z):
                q = mats_to_quats(z["R"][0])
                xx = z["x"][0].cpu().numpy()
                if kick != "held":
                    xx = xx - xx.mean(0)          # remove the whole nucleus' Brownian drift (the tether pins it anyway)
                frames.append(np.concatenate([xx, q], 1))

            gen = torch.Generator().manual_seed(5)
            sx.run(st, 5000, h=0.02, T=T, gamma=0.05 if T else 0.0, gamma_gear=gg, gen=gen, every=10, cb=cb)
            arr = np.stack(frames).astype("<f4")
            fn = f"traj-{name}.bin"
            (d / fn).write_bytes(arr.tobytes())
            trajs.append({"name": name, "file": fn, "frames": len(arr), "dt_frame_fm_c": 0.2, "T_MeV": T,
                          "gamma": 0.05 if T else 0.0, "gamma_gear": gg,
                          "kick": {"knot": 0, "type": kick, "domega": 0.05} if kick == "twist" else None,
                          "start": {"paper": "paper placement (relaxes)", "held": "tethered equilibrium (OURS)"}.get(
                              kick, "equilibrium (quench minimum)"), "tether": kick == "held",
                          "layout": "float32 LE [frame][knot][x,y,z,qw,qx,qy,qz], slow frame; drawn frame = "
                                    "R * Rz(omega_s * t); centres re-centred on their mean every frame (except held)"})
        kc = kind_consts("sync")
        doc = {"about": "Knot dynamics for the browser (SPEC.md). UNRATIFIED, OURS. Equilibrium = quench minimum of "
                        "Module 02 V + OURS wall from the paper's default placement.",
               "nuclide": nid, "variant": n["key"], "Z": n["Z"], "N": n["N"], "A": A,
               "constants": {"HBAR_C": HBAR_C, "ALPHA": ALPHA, "R_E": R_E, "R_PI": R_PI, "R_2PI": R_2PI,
                             "G_S": G_S, "G_M": G_M, "G_B": G_B, "C_FB": C_FB, "R2_EP": R2_EP, "N_S": N_S,
                             "N_TAU": N_TAU, "K_WALL": K_WALL, "GEAR_RG": GEAR_RG, "omega_s": omega_s(),
                             "h_default": H_DEFAULT},
               "kinds": {"n": kc[0], "p": kc[1]},
               "templates": {"LOC": np.round(LOC, 7).tolist(), "TAN": np.round(TAN, 7).tolist(),
                             "index": "[kind 0=n,1=p][tau][station][xyz], body frame"},
               "knots": [{"kind": "p" if k else "n", "name": n["names"][i], "x": np.round(C[i], 6).tolist(),
                          "q": np.round(mat_to_quat(F[i]), 7).tolist()} for i, k in enumerate(n["kinds"])],
               "placement": [{"x": np.round(n["C"][i], 6).tolist(), "q": np.round(mat_to_quat(n["F"][i]), 7).tolist()}
                             for i in range(A)],
               "quench": qi,
               "modes_rigid": [m for m in rigid if abs(m["omega2"]) > 1e-6],
               "modes_gyro": [m for m in gyro if abs(m["omega_c_per_fm"]) > 1e-6],
               "mode_vec_layout": "[knot][dx,dy,dz,dthx,dthy,dthz], mass-normalised; dtheta is a world rotation vector",
               "held": held, "trajectories": trajs}
        write(d / "dyn.json", doc)
        print(nid, "->", d, flush=True)


def main(argv):
    cmd = argv[0] if argv else "help"
    if cmd == "all":
        for c in (cmd_forces, cmd_energy, cmd_modes, cmd_kick, cmd_melt, cmd_export):
            c(argv[1:])
        return
    f = {"forces": cmd_forces, "energy": cmd_energy, "modes": cmd_modes, "kick": cmd_kick, "melt": cmd_melt,
         "export": cmd_export}.get(cmd)
    if f is None:
        print(__doc__)
        return
    f(argv[1:])


if __name__ == "__main__":
    main(sys.argv[1:])
