"""Contestants as they exist on 2026-12-09, wrapped in the tripwire Model interface. The judge's adapters only: the
contestants' own files (dynamics/dyn.py, SPEC.md, live.*) are imported or read, never changed.

    spec-d1         SPEC.md draft 1 as dyn.py implements it: Module 02 V + OURS Pauli stand-in (kappa 1) + OURS soft
                    wall (K_W 2000) + Coulomb, gyrostat knots with the synchronous spin, BAOAB. No tether.
    spec-d1-tether  the same plus the /live interim tether (SPEC 3.7; k_x 3000 MeV/fm^2, k_r 1000 MeV), anchored to
                    the state the run starts from, as /live anchors it to the layout it shows.
    m02-bare        his static V with free nucleons (kappa 0): the zoo's objective (zoo.py C1) run as dynamics.
                    The zoo enforces contact as a hard constraint; here dyn.py's soft wall stands in for it (OURS).
"""
import hashlib
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DYN_DIR = HERE.parent / "wallchart" / "dynamics"
sys.path.insert(0, str(DYN_DIR))


def _dyn():
    import dyn   # noqa: E402  (torch)
    return dyn


class DynModel:
    """dyn.py System behind the tripwire interface. h = 0.01 fm/c (SPEC 5 for A > 6; A <= 6 allows 0.02)."""

    h = 0.01

    def __init__(self, name, pauli, k_wall=2000.0, tether=None):
        self.name, self.pauli, self.k_wall, self.tether = name, pauli, k_wall, tether
        self.D = _dyn()
        import torch
        self.torch = torch

    # ---- identity and manifest
    def identity(self):
        h = hashlib.sha256()
        for p in (DYN_DIR / "dyn.py", DYN_DIR / "SPEC.md"):
            h.update(p.read_bytes())
        h.update(repr((self.pauli, self.k_wall, self.tether)).encode())
        return f"{self.name}:{h.hexdigest()[:16]}"

    def manifest(self):
        t = [
            {"name": "V_M02 pair kernel (scalar S2, vector M1, B4, C_FB)",
             "provenance": ["M02 l.258-306", "tex l.700-760"],
             "params": {}, "fitted_to": [], "per_nuclide": False, "restraint": False,
             "note": "his couplings G_S, G_M, G_B, C_FB (M02 l.32-54), calibrated by him at A = 2 (M01 sec. 4)"},
            {"name": "Coulomb between proton centres", "provenance": ["M02 l.300-301"], "params": {},
             "fitted_to": [], "per_nuclide": False, "restraint": False},
            {"name": "soft contact wall (his hard contact rule made a force)",
             "provenance": ["OURS: SPEC 3.3, a force for his contact constraint M02 l.90-104"],
             "params": {"K_W_MeV_fm2": self.k_wall}, "fitted_to": [], "per_nuclide": False, "restraint": False},
            {"name": "gyrostat knots: inertia from the curve with mass over arc length, synchronous spin S = I3 omega_s",
             "provenance": ["tex l.469-472", "tex l.707", "OURS: SPEC 2 reading of H2 + H4 (gyrostat, spin=sync)"],
             "params": {}, "fitted_to": [], "per_nuclide": False, "restraint": False},
            {"name": "BAOAB integrator with exact gyrostat drift, Langevin O-step",
             "provenance": ["numerics: SPEC 5 and 4.2"], "params": {}, "fitted_to": [], "per_nuclide": False,
             "restraint": False},
        ]
        if self.pauli:
            t.append({"name": "Pauli stand-in: like pairs lose G_S for the spin-parallel share",
                      "provenance": ["OURS: SPEC 3.5 (zoo.py PAULI), stands in for Module 04 antisymmetrisation"],
                      "params": {"kappa": self.pauli},
                      "fitted_to": [],
                      "motivated_by": "switched on because with kappa = 0 his own 3He and 4He collapse (SPEC 3.5)",
                      "per_nuclide": False, "restraint": False})
        if self.tether:
            t.append({"name": "interim tether to the shown layout (centre and orientation springs)",
                      "provenance": ["OURS: SPEC 3.7, artistic"],
                      "params": {"k_x_MeV_fm2": self.tether[0], "k_r_MeV": self.tether[1]},
                      "fitted_to": ["place:12C (k chosen so 12C does not drift: SPEC 3.7 '200/50 let 12C drift "
                                    "0.43 fm and turn 79 deg')"],
                      "per_nuclide": False, "restraint": True})
        return {"terms": t, "notes": "adapter: proto/clebsch/tripwire/contestants.py over dynamics/dyn.py",
                "files": [str(DYN_DIR / "dyn.py"), str(Path(__file__).resolve())]}

    # ---- constants
    def kinds(self):
        D = self.D
        kc = D.kind_consts("sync")
        out = {}
        for k, name in ((1, "p"), (0, "n")):
            phi = np.linspace(0, 2 * np.pi, 20000, endpoint=False)
            b = D.B_U[k]
            rho = 0.6 + 0.4 * np.cos(3 * phi)
            r = np.c_[rho * np.sin(2 * phi), -rho * np.cos(2 * phi), b * np.sin(3 * phi)]
            ell = np.sum(np.linalg.norm(np.roll(r, -1, 0) - r, axis=1))
            out[name] = {"L_fm": D.LEN[k], "r_t_fm": D.RT[k], "b_u": D.B_U[k],
                         "R_max_fm": float(np.linalg.norm(r, axis=1).max() * D.LEN[k] / ell),
                         "T_rot_MeV": D.t_rot_his()[0], "rt_over_L": D.RT[k] / D.LEN[k],
                         "M_MeV": kc[k]["M"], "I3_MeV_fm2": kc[k]["I3"], "I1_MeV_fm2": kc[k]["I1"]}
        return out

    # ---- system
    def system(self, kinds):
        s = self.D.System([1 if k == "p" else 0 for k in kinds], spin="sync", dtype=self.torch.float64,
                          k_wall=self.k_wall, pauli=self.pauli)
        s._anchored = False
        return s

    def _t(self, s, a):
        return self.torch.as_tensor(np.asarray(a, float), dtype=s.dt, device=s.dev)

    def _anchor(self, s, x, R):
        if self.tether and not s._anchored:
            s.set_tether(np.asarray(x)[0], np.asarray(R)[0], k_x=self.tether[0], k_r=self.tether[1])
            s._anchored = True

    def energy(self, s, x, R):
        self._anchor(s, x, R)
        with self.torch.no_grad():
            return s.energy(self._t(s, x), self._t(s, R)).cpu().numpy()

    def forces(self, s, x, R):
        self._anchor(s, x, R)
        with self.torch.no_grad():
            _, F, tau = s.forces(self._t(s, x), self._t(s, R))
        return F.cpu().numpy(), tau.cpu().numpy()

    def rest(self, s, x, R):
        self._anchor(s, x, R)
        x, R = self._t(s, x), self._t(s, R)
        return {"x": x, "p": self.torch.zeros_like(x), "R": R, "L": s.S[None, :, None] * R[..., :, 2]}

    def run(self, s, st, steps, h, T, gamma, seed):
        gen = self.torch.Generator().manual_seed(int(seed))
        with self.torch.no_grad():
            out = s.run({k: v for k, v in st.items()}, steps, h=h, T=T, gamma=gamma, gen=gen)
        return out

    def kick(self, s, st, knot, dv, dw):
        st = {k: v.clone() if hasattr(v, "clone") else v for k, v in st.items() if k != "_f"}
        dv = self._t(s, dv)
        st["p"][:, knot] += s.M[knot] * dv
        st["L"][:, knot] += s.I3[knot] * dw * st["R"][:, knot, :, 2]
        return st

    def totals(self, s, st):
        T = self.torch
        with T.no_grad():
            x, p, R, L = st["x"], st["p"], st["R"], st["L"]
            P = p.sum(1)
            Jo = T.cross(x, p, dim=-1)
            J = Jo.sum(1) + L.sum(1)
            V = s.energy(x, R)
            H = s.kinetic(p, R, L) + V
            Ps = p.norm(dim=-1).sum(1).clamp(min=1.0)
            Js = (Jo.norm(dim=-1).sum(1) + L.norm(dim=-1).sum(1)).clamp(min=1.0)
        return {"P": P.cpu().numpy(), "J": J.cpu().numpy(), "H": H.cpu().numpy(), "Pscale": Ps.cpu().numpy(),
                "Jscale": Js.cpu().numpy()}

    def observables(self):
        return {}


def models():
    return [DynModel("spec-d1", pauli=1.0), DynModel("spec-d1-tether", pauli=1.0, tether=(3000.0, 1000.0)),
            DynModel("m02-bare", pauli=0.0)]
