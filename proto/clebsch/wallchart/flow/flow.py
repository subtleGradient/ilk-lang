"""Quick-and-dirty vortex-filament flow aligner for trefoil assemblies. UNRATIFIED, OURS (first cut, 2026-12-08).

    uv run --no-project --with torch --with numpy python proto/clebsch/wallchart/flow/flow.py he4      # validation
    ... flow.py align NUCLIDE [--variant KEY] [--restarts B] [--steps S] [--move]   # one assembly from assemblies.json
    ... flow.py zoo IN.json OUT.json [--restarts B] [--steps S] [--move]            # batch: every assembly in a zoo file
    ... flow.py grid NUCLIDE OUT_PREFIX [--n 32] [--aligned]                        # flow field on a grid for streamlines

Python API:  flow_align(assembly, ...) -> (frames, flow_energy, info);  flow_align_batch(assemblies, ...) -> list.
An *assembly* is {"trefoils": [{"kind", "centre", "frame", "b_u", "scale_fm", "r_t_fm", ...}, ...]}: the per-trefoil
record of data/assemblies.json and of the zoo's best.json (frame columns e1 e2 e3, e3 = spin axis, all fm).

What the paper fixes (repos/asymmetric-tensor/Nuclear Geometry/Nuclear Geometry.tex, upstream 22b2b43):
  P1  The centre line r(phi) = (R0 + a cos3phi) rho(2phi) + b sin3phi e_z (tex l.179-191) and its world placement
      (centre + frame @ local * scale_fm) are exactly those of data/assemblies.json.
  P2  Each tube carries a Kelvin circulation Gamma_a = h/M_a (tex l.469), i.e. 2 pi hbar c / (M_a c^2) fm in units of c.
  P3  Same sign and chirality for every nucleon: the flow runs along +phi, so its angular momentum is along +e3
      (j_par > 0 everywhere, tex l.354/381); frames are proper rotations (all Lk_Frenet = -6, tex l.354).
  P4  Tube radius r_t = hbar c / (sqrt3 M) (tex l.306) is the regularisation length.
  P5  Rest mass is exterior added mass, half in exterior strain energy (tex l.472, l.744): we use that to put the
      kinetic energy in MeV (O2).

OURS (every approximation, in rough order of how much it matters):
  O1  Flow = sum of thin vortex filaments on the centre lines, Rosenhead-Moore regularised Biot-Savart with core
      delta = r_t (self) and delta^2 = r_ti^2 + r_tj^2 (pairs, matches zoo.py's d2). Incompressible, inviscid,
      no image flow from the cavity walls, no compressibility (the paper's medium has v_s^2/c^2 = alpha).
  O2  Energy unit: the fluid density rho is fixed so a lone neutron's regularised self kinetic energy is M_n c^2 / 2
      (P5). Self energies are orientation-independent, so only the interaction part is reported and minimised:
          E_KE = rho/(4 pi) sum_{i<j} Gamma_i Gamma_j sum_ab (dl_a . dl_b) / sqrt(|m_a - m_b|^2 + delta^2)
      (regularised Neumann double sum = cross kinetic energy of the combined flow, fixed circulations).
  O3  "Least unfit" = minimum of F = SIGN * E_KE + E_contact + w_shear E_shear (+ shift penalty), SIGN = -1:
      we MAXIMISE the cross kinetic energy (flows around neighbouring tubes reinforce; the fixed-"current"
      Ampere/Bjerknes co-energy reading, where parallel vortex currents attract). A Kelvin flow conserves its
      energy and relaxes to neither extreme; this stands in for an unspecified dissipative relaxation. The sign
      was CHOSEN by the 4He test (receipts/he4.json): SIGN = -1 reproduces the paper's alpha from random starts,
      SIGN = +1 gets the 90/180 deg spin angles but puts like pairs coaxial instead of side by side. So the sign
      is one stroke fitted to one datum; 4He is not an independent check of it. Biggest assumption here.
  O4  Asymmetric-tensor piece, crude: at near-contact station pairs the velocity jump across the gap is
      U (t_i - t_j); its strain-rate (symmetric) and rotation-rate (antisymmetric) parts are both ~ |t_i - t_j| / gap,
      so we score E_shear = kappa sum (1 - t_i.t_j)/2 * exp(-(d/(r_ti+r_tj))^2 + 1) per close pair, kappa = 1 MeV
      per station pair at contact. Off by default (w_shear = 0); on, it favours gear-meshing (parallel wall flow).
      The grid dump (grid) gives the full grad u split into strain S and rotation W for inspection, not for fitting.
  O5  Contact: soft penalty k_c sum relu(1 - d/(r_ti + r_tj))^2, k_c = 50 MeV, on station pairs at every tau.
      The paper's own 4He already has stations inside contact at tau = 0 (min gap 0.68 r_sum), so a hard wall
      would reject his assembly; the penalty is relative to the starting overlap (only new overlap is charged).
  O6  Phase: like Module 02 we average over synchronous spin tau in {0, 1, 2} * 2 pi / 9 about each e3 (N_TAU = 3).
  O7  Far pairs (centre distance > RC = 4.5 fm) use the dipole limit of the Neumann sum with each loop's
      vector area A = 1/2 oint r x dl (exact in the far field, no 1/r^5 terms).
  O8  Search: Adam on per-trefoil quaternions (and optional centre shifts, penalised 10 MeV/fm^2) from B random
      starts (restart 0 = the input frames), best F wins. No global optimum guarantee. Restarts are capped so the
      near-pair tensor stays under BUDGET elements (large A gets few restarts).
      --move is BROKEN as physics: with nothing but the soft contact penalty holding tubes apart, every trefoil
      collapses into a parallel stack (4He: all spin angles ~0 deg). Use orientations only until a real
      repulsion (e.g. the zoo's Module 02 energy) is added to F.
  O9  Stations: 64 per trefoil, uniform in phi (not arc length); segment vectors and midpoints.
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
WALL = HERE.parent
ASSEMBLIES = WALL / "data" / "assemblies.json"

HBARC = 197.3269804          # MeV fm
M = {"p": 938.27208816, "n": 939.56542052}   # MeV
GAMMA = {k: 2 * math.pi * HBARC / m for k, m in M.items()}   # P2, fm (x c)
R0_U, A_U = 0.6, 0.4
NS = 64
N_TAU = 3
RC = 4.5
K_CONTACT = 50.0
K_SHIFT = 10.0
KAPPA_SHEAR = 1.0
SIGN = -1.0                  # O3: F uses -E_KE (chosen by the 4He validation, receipts/he4.json)
BUDGET = 3e7                 # elements per near-pair tensor; caps restarts for large A
DTYPE = getattr(torch, __import__("os").environ.get("FLOW_DTYPE", "float64"))


def device():
    """FLOW_DEVICE=cpu|cuda|mps overrides. Note: current torch wheels may not support tosh's GTX 1080 (sm_61)."""
    import os
    want = os.environ.get("FLOW_DEVICE")
    if want:
        return torch.device(want)
    return torch.device("cuda" if torch.cuda.is_available() else "cpu")


def local_curve(b_u, n=NS):
    phi = np.linspace(0.0, 2 * np.pi, n, endpoint=False)
    rho = R0_U + A_U * np.cos(3 * phi)
    return np.column_stack([rho * np.sin(2 * phi), -rho * np.cos(2 * phi), b_u * np.sin(3 * phi)])


def segments(pts):
    """closed polyline -> (midpoints, segment vectors) along the last-but-one axis"""
    nxt = torch.roll(pts, -1, dims=-2)
    return 0.5 * (pts + nxt), nxt - pts


def quat_to_mat(q):
    q = q / q.norm(dim=-1, keepdim=True)
    w, x, y, z = q.unbind(-1)
    return torch.stack([
        torch.stack([1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y)], -1),
        torch.stack([2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x)], -1),
        torch.stack([2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)], -1)], -2)


def mat_to_quat(m):
    m = np.asarray(m, float)
    w = math.sqrt(max(0.0, 1 + m[0, 0] + m[1, 1] + m[2, 2])) / 2
    x = math.copysign(math.sqrt(max(0.0, 1 + m[0, 0] - m[1, 1] - m[2, 2])) / 2, m[2, 1] - m[1, 2])
    y = math.copysign(math.sqrt(max(0.0, 1 - m[0, 0] + m[1, 1] - m[2, 2])) / 2, m[0, 2] - m[2, 0])
    z = math.copysign(math.sqrt(max(0.0, 1 - m[0, 0] - m[1, 1] + m[2, 2])) / 2, m[1, 0] - m[0, 1])
    return [w, x, y, z]


def rot_z(t):
    c, s = math.cos(t), math.sin(t)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.0]])


_RHO = None


def rho_fluid():
    """O2: rho such that the neutron's regularised self kinetic energy = M_n c^2 / 2 (MeV / (fm^2 c^2))."""
    global _RHO
    if _RHO is None:
        lam = 8.108334466148834 / ell_u(math.sqrt(2) / 3)
        p = torch.tensor(local_curve(math.sqrt(2) / 3, 256) * lam, dtype=DTYPE)
        m, dl = segments(p)
        r2 = ((m[:, None] - m[None]) ** 2).sum(-1) + 0.12125476611550477 ** 2
        neu = float(((dl[:, None] * dl[None]).sum(-1) / r2.sqrt()).sum())
        e_per_rho = GAMMA["n"] ** 2 / (8 * math.pi) * neu
        _RHO = 0.5 * M["n"] / e_per_rho
    return _RHO


def ell_u(b_u, n=20000):
    phi = np.linspace(0.0, 2.0 * np.pi, n, endpoint=False)
    rho = R0_U + A_U * np.cos(3 * phi)
    d = np.column_stack([-3 * A_U * np.sin(3 * phi), 2 * rho, 3 * b_u * np.cos(3 * phi)])
    return float(np.sum(np.linalg.norm(d, axis=1)) * 2 * np.pi / n)


class Problem:
    """Fixed data for one assembly: local station templates (incl. tau), circulations, radii, pair lists."""

    def __init__(self, assembly, dev=None):
        self.dev = dev or device()
        tr = assembly["trefoils"]
        self.A = len(tr)
        self.kinds = [t["kind"] for t in tr]
        loc = []
        for t in tr:
            base = local_curve(t["b_u"]) * t["scale_fm"]
            loc.append(np.stack([base @ rot_z(k * 2 * np.pi / (3 * N_TAU)).T for k in range(N_TAU)]))
        t_ = lambda x: torch.tensor(np.asarray(x, float), dtype=DTYPE, device=self.dev)
        self.loc = t_(np.stack(loc))                                   # (A, T, NS, 3) local, scaled
        self.c0 = t_([t["centre"] for t in tr])                        # (A, 3)
        self.R0 = t_([t["frame"] for t in tr])                         # (A, 3, 3)
        self.gam = t_([GAMMA[k] for k in self.kinds])
        self.rt = t_([t["r_t_fm"] for t in tr])
        self.rho = rho_fluid()
        # vector area of each loop in local coordinates (O7); spin-axis aligned up to tau
        m, dl = segments(self.loc[:, 0])
        self.area_loc = 0.5 * torch.cross(m, dl, dim=-1).sum(1)        # (A, 3)
        d = (self.c0[:, None] - self.c0[None]).norm(dim=-1)
        iu = torch.triu_indices(self.A, self.A, 1, device=self.dev)
        near = d[iu[0], iu[1]] <= RC
        self.near = iu[:, near]
        self.far = iu[:, ~near]
        # O5 baseline overlap of the input, per near pair (only new overlap is charged)
        with torch.no_grad():
            self.ov0 = self._overlap(self._world(self.R0[None], self.c0[None]))[0]

    def _world(self, R, C):
        """R (B, A, 3, 3), C (B, A, 3) -> stations (B, A, T, NS, 3)"""
        return torch.einsum("baij,atnj->batni", R, self.loc) + C[:, :, None, None, :]

    def _overlap(self, X):
        i, j = self.near
        if i.numel() == 0:
            return X.new_zeros(X.shape[0], 0)
        d = (X[:, i, :, :, None, :] - X[:, j, :, None, :, :]).norm(dim=-1)  # (B, P, T, NS, NS)
        rs = (self.rt[i] + self.rt[j])[None, :, None, None, None]
        return (torch.relu(1 - d / rs) ** 2).sum((2, 3, 4)) / N_TAU

    def energy(self, R, C, w_shear=0.0, parts=False, sign=1.0):
        """R (B, A, 3, 3), C (B, A, 3) -> F (B,), optionally the parts. MeV."""
        X = self._world(R, C)
        B = X.shape[0]
        e_ke = X.new_zeros(B)
        e_sh = X.new_zeros(B)
        e_c = X.new_zeros(B)
        i, j = self.near
        if i.numel():
            mi, dli = segments(X[:, i])
            mj, dlj = segments(X[:, j])
            r = mi[..., :, None, :] - mj[..., None, :, :]                  # (B, P, T, NS, NS, 3)
            d2 = (r * r).sum(-1)
            dd = (dli[..., :, None, :] * dlj[..., None, :, :]).sum(-1)
            reg = (self.rt[i] ** 2 + self.rt[j] ** 2)[None, :, None, None, None]
            neu = (dd / (d2 + reg).sqrt()).sum((2, 3, 4)) / N_TAU         # (B, P)
            e_ke = e_ke + (self.rho / (4 * math.pi) * self.gam[i] * self.gam[j] * neu).sum(1)
            d = d2.sqrt()
            rs = (self.rt[i] + self.rt[j])[None, :, None, None, None]
            ov = (torch.relu(1 - d / rs) ** 2).sum((2, 3, 4)) / N_TAU
            e_c = K_CONTACT * torch.relu(ov - self.ov0[None]).sum(1)
            if w_shear:
                ti = dli / dli.norm(dim=-1, keepdim=True)
                tj = dlj / dlj.norm(dim=-1, keepdim=True)
                tt = (ti[..., :, None, :] * tj[..., None, :, :]).sum(-1)
                k = torch.exp(1 - d2 / rs ** 2)
                e_sh = KAPPA_SHEAR * ((1 - tt) / 2 * k).sum((2, 3, 4)) / N_TAU
                e_sh = e_sh.sum(1)
        i, j = self.far
        if i.numel():
            Ai = torch.einsum("bpij,pj->bpi", R[:, i], self.area_loc[i])
            Aj = torch.einsum("bpij,pj->bpi", R[:, j], self.area_loc[j])
            r = C[:, i] - C[:, j]
            rn = r.norm(dim=-1, keepdim=True)
            rh = r / rn
            mut = (3 * (Ai * rh).sum(-1) * (Aj * rh).sum(-1) - (Ai * Aj).sum(-1)) / rn[..., 0] ** 3
            e_ke = e_ke + (self.rho / (4 * math.pi) * self.gam[i] * self.gam[j] * mut).sum(1)
        e_shift = K_SHIFT * ((C - self.c0[None]) ** 2).sum((1, 2))
        F = sign * e_ke + e_c + w_shear * e_sh + e_shift
        if parts:
            return F, dict(E_KE=e_ke, E_contact=e_c, E_shear=e_sh, E_shift=e_shift)
        return F


def random_quats(B, A, gen, dev):
    q = torch.randn(B, A, 4, generator=gen, dtype=DTYPE).to(dev)
    return q / q.norm(dim=-1, keepdim=True)


def flow_align(assembly, restarts=32, steps=400, lr=0.05, move=False, w_shear=0.0, seed=0, dev=None,
               keep_input=True, sign=SIGN):
    """-> (frames list (A, 3, 3), flow_energy MeV, info). Restart 0 starts from the input frames (keep_input)."""
    P = Problem(assembly, dev)
    # memory budget: the near-pair Neumann tensor is (B, pairs, N_TAU, NS, NS); cap B (OURS)
    restarts = max(2, min(restarts, int(BUDGET / max(1, P.near.shape[1] * N_TAU * NS * NS))))
    gen = torch.Generator().manual_seed(seed)
    q = random_quats(restarts, P.A, gen, P.dev)
    if keep_input:
        q[0] = torch.tensor([mat_to_quat(f) for f in P.R0.cpu().numpy()], dtype=DTYPE, device=P.dev)
    q.requires_grad_(True)
    dc = torch.zeros(restarts, P.A, 3, dtype=DTYPE, device=P.dev, requires_grad=move)
    opt = torch.optim.Adam([q, dc] if move else [q], lr=lr)
    for _ in range(steps):
        opt.zero_grad()
        F = P.energy(quat_to_mat(q), P.c0[None] + dc, w_shear, sign=sign)
        F.sum().backward()
        opt.step()
    with torch.no_grad():
        R = quat_to_mat(q)
        C = P.c0[None] + dc
        F, parts = P.energy(R, C, w_shear, parts=True, sign=sign)
        F_in, parts_in = P.energy(P.R0[None], P.c0[None], w_shear, parts=True, sign=sign)
        b = int(torch.argmin(F))
    info = {"F_input": float(F_in[0]), "E_KE_input": float(parts_in["E_KE"][0]),
            "F_restarts": sorted(float(x) for x in F), "restarts": restarts,
            "parts": {k: float(v[b]) for k, v in parts.items()},
            "centres": C[b].cpu().numpy().tolist(), "best_restart": b,
            "spin_axis_angles_deg": spin_angles(R[b].cpu().numpy(), P.kinds, C[b].cpu().numpy()),
            "near_best": [{"F": round(float(F[k]), 3), "angles": spin_angles(R[k].cpu().numpy(), P.kinds, C[k].cpu().numpy())}
                          for k in torch.argsort(F).tolist() if float(F[k]) < float(F[b]) + 5.0][:12]}
    return R[b].cpu().numpy().tolist(), float(F[b]), info


def phase_align(assembly, restarts=32, steps=400, lr=0.05, seed=0, dev=None):
    """Diagnostic: keep every spin axis (e3) of the input, minimise over each trefoil's phase about its own e3."""
    P = Problem(assembly, dev)
    gen = torch.Generator().manual_seed(seed)
    th = (torch.rand(restarts, P.A, generator=gen, dtype=DTYPE) * 2 * math.pi).to(P.dev)
    th[0] = 0
    th.requires_grad_(True)
    opt = torch.optim.Adam([th], lr=lr)

    def frames(th):
        c, s = th.cos(), th.sin()
        z, o = torch.zeros_like(c), torch.ones_like(c)
        Rz = torch.stack([torch.stack([c, -s, z], -1), torch.stack([s, c, z], -1), torch.stack([z, z, o], -1)], -2)
        return P.R0[None] @ Rz

    for _ in range(steps):
        opt.zero_grad()
        F = P.energy(frames(th), P.c0[None].expand(restarts, -1, -1), sign=SIGN)
        F.sum().backward()
        opt.step()
    with torch.no_grad():
        F = P.energy(frames(th), P.c0[None].expand(restarts, -1, -1), sign=SIGN)
        b = int(torch.argmin(F))
    return frames(th)[b].detach().cpu().numpy().tolist(), float(F[b]), {
        "phases_deg": [round(math.degrees(float(x)) % 360, 1) for x in th[b].detach()],
        "F_restarts": sorted(float(x) for x in F)}


def flow_align_batch(assemblies, **kw):
    """Loop over assemblies (restarts are batched on the device inside each). -> list of (frames, energy, info)."""
    return [flow_align(a, **kw) for a in assemblies]


def spin_angles(R, kinds, C=None):
    """Angles between spin axes per pair type; with centres C also each spin axis against the pair's bond
    ("<type>_bond", folded to 0-90 deg: 0 = coaxial/along the bond, 90 = side by side)."""
    R = np.asarray(R)
    out = {"pn": [], "pp": [], "nn": []}
    for i in range(len(kinds)):
        for j in range(i + 1, len(kinds)):
            a = math.degrees(math.acos(max(-1.0, min(1.0, float(R[i][:, 2] @ R[j][:, 2])))))
            key = "".join(sorted(kinds[i] + kinds[j], reverse=True))
            out[key].append(round(a, 1))
            if C is not None:
                b = np.asarray(C[j], float) - np.asarray(C[i], float)
                b /= np.linalg.norm(b)
                for k in (i, j):
                    out.setdefault(key + "_bond", []).append(
                        round(math.degrees(math.acos(min(1.0, abs(float(R[k][:, 2] @ b))))), 1))
    return {k: sorted(v) for k, v in out.items() if v}


# ---------- grid dump for streamlines ----------

def velocity(assembly, frames, pts, chunk=4096, centres=None):
    """Rosenhead-Moore regularised Biot-Savart velocity (units of c) at pts (N, 3) fm, tau = 0."""
    tr = assembly["trefoils"]
    allm, alldl, allg, alld = [], [], [], []
    for k, t in enumerate(tr):
        c = np.asarray(centres[k] if centres is not None else t["centre"])
        p = c + (local_curve(t["b_u"], 128) * t["scale_fm"]) @ np.asarray(frames[k]).T
        nx = np.roll(p, -1, 0)
        allm.append(0.5 * (p + nx)); alldl.append(nx - p)
        allg.append(np.full(len(p), GAMMA[t["kind"]])); alld.append(np.full(len(p), t["r_t_fm"]))
    m, dl, g, dlt = (np.concatenate(x) for x in (allm, alldl, allg, alld))
    out = np.zeros_like(pts)
    for s in range(0, len(pts), chunk):
        r = pts[s:s + chunk, None, :] - m[None]
        den = ((r * r).sum(-1) + dlt[None] ** 2) ** 1.5
        out[s:s + chunk] = ((g / (4 * np.pi))[None, :, None] * np.cross(dl[None], r) / den[..., None]).sum(1)
    return out


def grid_dump(assembly, frames, prefix, n=32, pad=1.0, centres=None, meta=None):
    tr = assembly["trefoils"]
    cs = np.asarray(centres if centres is not None else [t["centre"] for t in tr])
    ext = float(np.abs(cs).max() + max(t["scale_fm"] for t in tr) * 1.0 + pad)
    ax = np.linspace(-ext, ext, n)
    X, Y, Z = np.meshgrid(ax, ax, ax, indexing="ij")
    pts = np.stack([X, Y, Z], -1).reshape(-1, 3)
    u = velocity(assembly, frames, pts, centres=centres).reshape(n, n, n, 3)
    h = ax[1] - ax[0]
    grad = np.stack([np.stack(np.gradient(u[..., a], h), -1) for a in range(3)], -2)   # (n,n,n,3,3) du_a/dx_b
    S = 0.5 * (grad + np.swapaxes(grad, -1, -2))
    W = 0.5 * (grad - np.swapaxes(grad, -1, -2))
    Sn = np.sqrt((S ** 2).sum((-1, -2)))
    Wn = np.sqrt((W ** 2).sum((-1, -2)))
    Q = 0.5 * (Wn ** 2 - Sn ** 2)
    prefix = Path(prefix)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    fields = {"u": u.astype("<f4"), "strain_norm": Sn.astype("<f4"), "rotation_norm": Wn.astype("<f4"),
              "Q": Q.astype("<f4")}
    offs, off = {}, 0
    with open(str(prefix) + ".bin", "wb") as f:
        for k, v in fields.items():
            b = np.ascontiguousarray(v).tobytes()
            offs[k] = {"offset": off, "shape": list(v.shape), "dtype": "float32-le"}
            f.write(b); off += len(b)
    curves = []
    for k, t in enumerate(tr):
        p = cs[k] + (local_curve(t["b_u"], 96) * t["scale_fm"]) @ np.asarray(frames[k]).T
        curves.append({"kind": t["kind"], "name": t.get("name", str(k)), "points": np.round(p, 4).tolist(),
                       "r_t_fm": t["r_t_fm"], "gamma_fm_c": GAMMA[t["kind"]]})
    hdr = {"about": "Velocity field of the trefoil vortex filaments (flow.py, OURS O1: regularised Biot-Savart, "
                    "tau = 0, units of c). Arrays in the .bin, C order, index [ix][iy][iz](...); u[...,a]; "
                    "strain_norm = |S|, rotation_norm = |W| of grad u = S + W (1/fm, units of c), Q = (|W|^2-|S|^2)/2.",
           "grid": {"n": n, "min_fm": -ext, "max_fm": ext, "spacing_fm": h, "axis_order": "x,y,z (ij)"},
           "bin": Path(str(prefix) + ".bin").name, "fields": offs, "curves": curves, **(meta or {})}
    Path(str(prefix) + ".json").write_text(json.dumps(hdr))
    return hdr


# ---------- CLI ----------

def load_variant(nuclide, key=None):
    d = json.loads(ASSEMBLIES.read_text())
    for nuc in d["nuclides"]:
        if nuc["id"] == nuclide:
            vs = nuc["variants"]
            v = next(v for v in vs if (v["key"] == key if key else v.get("default")))
            return v
    raise KeyError(nuclide)


def opt(args, name, default, cast=int):
    return cast(args[args.index(name) + 1]) if name in args else default


def main(argv):
    cmd = argv[0]
    restarts, steps = opt(argv, "--restarts", 32), opt(argv, "--steps", 400)
    move, w_shear = "--move" in argv, opt(argv, "--shear", 0.0, float)
    if cmd == "he4":
        v = load_variant("4He", "m02-4He")
        res = {"paper_spin_axis_angles_deg": spin_angles([t["frame"] for t in v["trefoils"]],
                                                         [t["kind"] for t in v["trefoils"]],
                                                         [t["centre"] for t in v["trefoils"]]),
               "runs": []}
        for sg, ws, mv in ((1, 0.0, False), (1, 1.0, False), (1, 0.0, True),
                           (-1, 0.0, False), (-1, 1.0, False), (-1, 0.0, True)):
            fr, e, info = flow_align(v, restarts=restarts, steps=steps, move=mv, w_shear=ws, keep_input=False,
                                     seed=1, sign=sg)
            fr2, e2, info2 = flow_align(v, restarts=1, steps=steps, move=mv, w_shear=ws, keep_input=True, sign=sg)
            res["runs"].append({"sign": sg, "w_shear": ws, "move": mv, "random_start": {"F": e, **info},
                                "from_paper": {"F": e2, **{k: info2[k] for k in
                                               ("F_input", "E_KE_input", "parts", "spin_axis_angles_deg")}}})
            print(json.dumps({"sign": sg, "w_shear": ws, "move": mv, "F_best_random": round(e, 3),
                              "angles_random": info["spin_axis_angles_deg"],
                              "n_within_5MeV": len(info["near_best"]),
                              "parts": {k: round(x, 3) for k, x in info["parts"].items()},
                              "F_paper_input": round(info2["F_input"], 3), "F_paper_relaxed": round(e2, 3),
                              "angles_paper_relaxed": info2["spin_axis_angles_deg"]}), flush=True)
        fr3, e3, info3 = phase_align(v, restarts=restarts, steps=steps)
        res["phase_only_from_paper_axes"] = {"F": e3, **info3}
        print(json.dumps({"paper_angles": res["paper_spin_axis_angles_deg"]}))
        print(json.dumps({"phase_only_from_paper_axes": round(e3, 3), "phases_deg": info3["phases_deg"]}))
        out = opt(argv, "--out", None, str)
        if out:
            Path(out).parent.mkdir(parents=True, exist_ok=True)
            Path(out).write_text(json.dumps(res, indent=1))
    elif cmd == "align":
        v = load_variant(argv[1], opt(argv, "--variant", None, str))
        fr, e, info = flow_align(v, restarts=restarts, steps=steps, move=move, w_shear=w_shear,
                                 sign=opt(argv, "--sign", SIGN, float))
        print(json.dumps({"key": v["key"], "flow_energy": e, **{k: info[k] for k in
                          ("F_input", "parts", "spin_axis_angles_deg", "best_restart")}}, indent=1))
    elif cmd == "zoo":
        # IN = the zoo index data/zoo/best.json (per-nuclide files under best/), a dir, or any file holding
        # {"nuclides": [assembly, ...]} / [assembly, ...]
        src = Path(argv[1])
        items = []
        if src.is_dir():
            src = src / "best.json"
        doc = json.loads(src.read_text())
        rows = doc["nuclides"] if isinstance(doc, dict) else doc
        only = opt(argv, "--only", None, str)
        max_a = opt(argv, "--max-a", 10 ** 6)
        for r in rows:
            if "trefoils" not in r and "file" in r:
                r = {**r, **json.loads((src.parent / r["file"]).read_text())}
            name = r.get("card_id") or r.get("id") or r.get("key")
            if only and name not in only.split(","):
                continue
            if "trefoils" in r and 2 <= len(r["trefoils"]) <= max_a:
                items.append((name, r))
        out = []
        for name, a in items:
            fr, e, info = flow_align(a, restarts=restarts, steps=steps, move=move, w_shear=w_shear,
                                     sign=opt(argv, "--sign", SIGN, float))
            out.append({"id": name, "A": len(a["trefoils"]), "frames": fr, "centres": info["centres"],
                        "flow_energy": e, "F_input": info["F_input"], "parts": info["parts"],
                        "spin_axis_angles_deg": info["spin_axis_angles_deg"], "restarts": info["restarts"]})
            print(name, len(a["trefoils"]), round(info["F_input"], 3), "->", round(e, 3), flush=True)
            Path(argv[2]).write_text(json.dumps(out))
    elif cmd == "sweep":
        # every default paper assembly (2 <= A <= --max-a): random-start flow optimum vs the paper's own frames
        d = json.loads(ASSEMBLIES.read_text())
        out = []
        for nuc in d["nuclides"]:
            v = next(v for v in nuc["variants"] if v.get("default"))
            A = len(v["trefoils"])
            if not 2 <= A <= opt(argv, "--max-a", 16):
                continue
            kinds = [t["kind"] for t in v["trefoils"]]
            fr, e, info = flow_align(v, restarts=restarts, steps=steps, keep_input=False, seed=1)
            fr2, e2, info2 = flow_align(v, restarts=1, steps=steps, keep_input=True)
            rec = {"id": nuc["id"], "variant": v["key"], "A": A, "F_paper": info["F_input"], "F_random_best": e,
                   "F_relaxed_from_paper": e2, "restarts": info["restarts"],
                   "n_within_5MeV": len(info["near_best"]),
                   "angles_paper": spin_angles([t["frame"] for t in v["trefoils"]], kinds,
                                               [t["centre"] for t in v["trefoils"]]),
                   "angles_random_best": info["spin_axis_angles_deg"],
                   "angles_relaxed_from_paper": info2["spin_axis_angles_deg"]}
            out.append(rec)
            print(json.dumps({k: rec[k] for k in ("id", "A", "F_paper", "F_random_best", "F_relaxed_from_paper",
                                                  "n_within_5MeV")}), flush=True)
            o = opt(argv, "--out", None, str)
            if o:
                Path(o).parent.mkdir(parents=True, exist_ok=True)
                Path(o).write_text(json.dumps(out, indent=1))
    elif cmd == "grid":
        v = load_variant(argv[1], opt(argv, "--variant", None, str))
        frames, cents, meta = [t["frame"] for t in v["trefoils"]], None, {"variant": v["key"], "frames": "input"}
        if "--aligned" in argv:
            frames, e, info = flow_align(v, restarts=restarts, steps=steps, move=move, w_shear=w_shear)
            cents = info["centres"]
            meta = {"variant": v["key"], "frames": "flow_align", "flow_energy": e}
        grid_dump(v, frames, argv[2], n=opt(argv, "--n", 32), centres=cents, meta=meta)
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:] or ["help"])
