#!/usr/bin/env python3
"""One campaign run of level M3e (PREREG A-006): the campaign's run.py, unmodified, with his Maxwell medium as the model.

    python elastic/m3e.py RUN_ID --t-end 10 --cfl 0.4 --keep-going --data ~/amtflow-data/m3e [run.py's other options]
    AMTFLOW_DEVICE=cpu ...                        on the CPU (float32, as on the GPU)

RUN_ID as run.py's, with level M3e, e.g. n.M3e.R1.A2.N144.s0.chaos. Everything that measures, tracks, checks, checkpoints and
writes is run.py's. This file adds: the state (the square root b of C, six more spectra), its step, its energy books, and the
records of his strain. The constitutive law is ve.py's (tests: test_ve.py); the transforms and the stepper are solver.py's, so the
agreement of the two codes is a check (m3e_check.py).

Extra records: `strain` (64^3, every tau0, all tiers), `strain_final` (full grid), and at the hero tier `vid_strain` (128^3, every
0.1 tau0), `el_*` (the seven slice planes) and `probe_strain` (the probe stations). They hold his Almansi strain e = (1 - C)/2, C the
inverse of the left Cauchy-Green tensor with relaxation; his stress is 2 mu_s e. Extra scalars: E_elastic, trC_max, detC_min,
V_det_below_1, V_not_spd, stress_max, E_lost_filter."""
import math
import os
import re
import sys
from pathlib import Path

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import nucleon as NU, solver as S, terms, ve  # noqa: E402
if os.environ.get("AMTFLOW_DEVICE"):
    S.pick_device = lambda name=None: torch.device(os.environ["AMTFLOW_DEVICE"])
import run  # noqa: E402  (../run.py)

MU, TR = NU.VS ** 2, NU.R_E


class Pts:                                                   # what ve's point formulas need to know of a grid
    d = 3
    sy = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]
    ix = {(i, j): n for n, (i, j) in enumerate(sy)} | {(j, i): n for n, (i, j) in enumerate(sy)}


class Elastic(S.Flow):
    """state [1, 9]: u, then d = b - 1, b = sqrt(C), in the order of Pts.sy. d and not b: in float32 the round-off of the 1 would
    swamp the early energy books (tr C - 3 starts at 0)"""

    def __init__(self, g, uh, **k):
        if uh.shape[1] == 3:
            uh = torch.cat([uh, torch.zeros(1, 6, *uh.shape[2:], dtype=uh.dtype, device=uh.device)], 1)
        super().__init__(g, uh, 0.0, decay=torch.zeros(1, 1, 1, 1, 1, device=g.dev, dtype=g.dt), **k)
        self.law = ve.Law("alm", MU, TR, "sqrt")
        r = torch.stack([(q.abs() / (g.K * g.k0)).expand(g.k2.shape) for q in (g.kx, g.ky, g.kz)]).amax(0).clamp_max(1.0)
        self.hl = torch.exp(-36 * r ** 36)                   # Hou-Li; its loss is booked below
        self.w6 = torch.tensor([1.0 if i == j else 2.0 for i, j in Pts.sy], device=g.dev, dtype=g.dt).reshape(6, 1, 1, 1)
        self.one = torch.tensor([float(i == j) for i, j in Pts.sy], device=g.dev, dtype=g.dt).reshape(6, 1, 1, 1)
        self.filtered, self.smax = 0.0, 0.0

    def elastic(self):
        """mu/2 <tr C - 3> per unit volume = mu/2 <2 tr d + d:d>, from the spectrum"""
        D = self.uh[0, 3:]
        f64 = lambda x: x.detach().cpu().double()                    # Metal has no float64: reduce the last steps on the CPU  # noqa: E731
        e = f64(((D.real ** 2 + D.imag ** 2) * self.w6 * self.g.wt).sum((1, 2, 3))).sum()
        return 0.5 * MU * float(2 * f64(D[[0, 3, 5], 0, 0, 0].real).sum() + e)

    def extra_rate(self):
        return self.relax

    def nonlin(self, q, uw=None):
        g, k = self.g, (self.g.kx, self.g.ky, self.g.kz)
        uh, bh = q[:, :3], q[0, 3:]
        fu = super().nonlin(uh, uw)
        u = uw[0] if uw is not None else g.phys(uh)
        B = g.phys(bh)
        el = self.elastic_of(B) if uw is not None else None
        B = B + self.one
        G = [[g.phys(1j * k[j] * uh[0, i]) for j in range(3)] for i in range(3)]
        R = ve.local_rate(self.law, Pts, B, G)
        del G
        for j in range(3):
            R = R - u[0, j] * g.phys(1j * k[j] * bh)
        s = ve.stress(self.law, Pts, B)
        if uw is not None:                                   # the step's first stage
            self.smax = float(s.abs().max())
            self.relax = torch.full((1, 1, 1, 1, 1), el / TR, device=g.dev, dtype=g.dt)
        sh = g.compact(s)
        f = torch.stack([sum(1j * k[j] * sh[Pts.ix[i, j]] for j in range(3)) for i in range(3)])[None]
        return torch.cat([fu + g.project(f), g.compact(R)[None]], 1)

    def elastic_of(self, d):
        """the same from d on the grid"""
        return 0.5 * MU * float((((d ** 2) * self.w6).sum(0) + 2 * (d[0] + d[3] + d[5])).mean())

    def root(self, dh):
        """b on the grid"""
        return self.g.phys(dh) + self.one

    def validate_candidate(self, q):
        super().validate_candidate(q)
        # Check the actual end state, after the same Hou-Li filter used by step.
        ve.check_root(Pts, self.root(q[0, 3:] * self.hl))

    def step(self, **k):
        dt = super().step(**k)
        e = self.elastic()
        self.uh = torch.cat([self.uh[:, :3], self.uh[:, 3:] * self.hl], 1)
        lost = e - self.elastic()
        self.filtered += lost
        self.diss = self.diss + lost
        return dt


class Model:
    """his Maxwell stress as the only force besides pressure (A-006)"""
    level, terms, dt_note, energy_closes, throttle = "M3e", [], "; with the elastic wave speed 1.8 sqrt(3 |s|max + mu_s) added to the flow's", True, None
    nu = MU * TR                                             # recorded: the viscosity his law tends to in slow flow, alpha c r_e

    def __init__(self, level, Gam, Mass):
        self.prov = [dict(term="numerics: point formulas", prov=FUSE), dict(term="Maxwell stress s + t_r s^ = 2 mu_s t_r D, lower-convected rate", prov="tex CM l.828, l.951 (law), CM l.153 (mu_s = rho v_s^2), CM l.956 (t_r = r_e/c), CM l.764 and PP l.2288 (Almansi strain, whose rate this is)",
                          mu_s=MU, t_r=TR), dict(term="unstressed at t = 0, Gaussian core, incompressible", prov="OURS")]

    def flow(self, g, uh, tracers=None):
        self.f = Elastic(g, uh, tracers=tracers)
        return self.f

    @property
    def nu_core(self):
        """4 nu_core t = the exact growth of a core's mean square radius under the linear wave equation (A-006)"""
        t = float(self.f.t)
        return MU * TR * (1 - TR * -math.expm1(-t / TR) / t) if t > 0 else 0.0

    def start(self, flow, w0):
        pass

    def nu_eff(self, flow):
        return torch.zeros((), device=flow.g.dev, dtype=flow.g.dt)

    def rate(self, flow, eps, V):
        return eps / V                                       # scalars() has put the relaxation loss there

    def dt_max(self, flow, cfl=0.4):
        u = float(flow.g.phys(flow.uh[:, :3]).abs().sum(1).max())
        return cfl * flow.g.dx / (u + 1.8 * math.sqrt(3 * flow.smax + MU))

    def scalars(self, flow, meter):
        g, V = flow.g, flow.g.L ** 3
        B = g.phys(flow.uh[0, 3:])
        e = flow.elastic_of(B) * V
        B = B + flow.one
        C = ve.conf(flow.law, Pts, B)
        D, tr = ve.det(C), C[0][0] + C[1][1] + C[2][2]
        bad = (D <= 0) | (C[0][0] <= 0) | (C[0][0] * C[1][1] - C[0][1] ** 2 <= 0)
        return dict(eps=e / TR, E_elastic=e, trC_max=float(tr.max()), detC_min=float(D.min()), V_det_below_1=float((D < 0.99).float().mean()) * V, V_not_spd=float(bad.float().mean()) * V,
                    stress_max=float(ve.stress(flow.law, Pts, B).abs().max()), E_lost_filter=flow.filtered * V)


NAMES = ["exx", "exy", "exz", "eyy", "eyz", "ezz"]


class Run(run.Run):
    def strain(self, bh, phys):
        """his Almansi strain on a grid, packed [6, ...]"""
        return ve.stress(self.flow.law, Pts, phys(bh) + self.flow.one) / (2 * MU)

    def put_lo(self, name, n, t, step):
        super().put_lo(name, n, t, step)
        if name == "u_lo":
            self.put_strain("strain", n, t, step)

    def put_strain(self, name, n, t, step):
        g = self.g
        q = run.M.lowpass(g, self.flow.uh[:, 3:], n)[0]
        self.w.field(name, self.strain(q, lambda x: x).cpu().numpy(), t=t, step=step, grid=run.ams.grid([n] * 3, spacing=g.L / n, periodic=True, units="fm"), units="1", enc="f16", compress=True,
                     components=NAMES, attrs=dict(what="Almansi strain e = (1 - C)/2; his stress is 2 mu_s e", mu_s=MU))

    def put_vid(self, t, step):
        super().put_vid(t, step)
        self.put_strain("vid_strain", 128, t, step)

    def strain_fields(self):
        e = self.strain(self.flow.uh[0, 3:], self.g.phys)
        return (e[i:i + 1][None] for i in range(6))

    def put_slices(self, t, step):
        super().put_slices(t, step)
        g, pl, X = self.g, self.planes(), []
        for P in pl.values():
            n = int(round(P["side"] / g.dx)) // 2 * 2
            q = (np.arange(n) - n // 2) * g.dx
            X.append((self.meter.c + np.asarray(P["offset"]) + q[:, None, None] * np.asarray(P["e1"]) + q[None, :, None] * np.asarray(P["e2"])).reshape(-1, 3))
        V = np.split(self.sampled(self.strain_fields(), np.concatenate(X)), np.cumsum([len(x) for x in X])[:-1])
        for (name, P), v in zip(pl.items(), V):
            n = int(round(len(v) ** 0.5))
            self.w.slice(name.replace("slice_", "el_"), v.T.reshape(6, n, n), t=t, step=step, axis="normal", index=0, position=0.0, units="1", enc="f16", compress=True, components=NAMES,
                         grid=run.ams.grid([n, n], spacing=g.dx, origin=-(n // 2) * g.dx, axes=("e1", "e2"), units="fm"), attrs=dict(centre=self.meter.c.tolist(), plane=P, mu_s=MU))

    def put_probes(self, t, step):
        grab, P = self.w.particles, {}

        def particles(name, ids, pos, **k):                  # the same stations, so the two records join by id
            P["pos"] = pos
            return grab(name, ids, pos, **k)
        self.w.particles = particles
        try:
            super().put_probes(t, step)
        finally:
            del self.w.particles
        self.w.particles("probe_strain", np.arange(len(P["pos"])), P["pos"], t=t, step=step, units="fm", attrs=self.sampled(self.strain_fields(), P["pos"]), attr_names=NAMES)

    def params(self):
        p = super().params()
        p.update(mu_s=MU, t_r=TR, Re_note="nu and Re_Gamma are the slow-flow limit mu_s t_r of his law; no viscosity acts")
        return p

    def checkpoint(self, keep=None):
        self.st["filtered"] = self.flow.filtered
        super().checkpoint(keep)

    def open(self):
        super().open()
        self.flow.filtered = self.st.get("filtered", 0.0)
        close = self.w.close

        def last(status="ok", **k):                          # the full strain field goes in just before the end record
            if status == "ok":
                g = self.g
                self.w.field("strain_final", np.concatenate([x[0].cpu().numpy() for x in self.strain_fields()]), t=self.st["t"], step=self.flow.steps, units="1", enc="f32", components=NAMES,
                             grid=run.ams.grid([g.N] * 3, spacing=g.dx, periodic=True, units="fm"), attrs=dict(mu_s=MU))
            close(status, **k)
        self.w.close = last


FUSE = "eager"


def patch():
    global FUSE
    if S.pick_device().type == "mps" and not os.environ.get("AMTFLOW_NOFUSE"):                # Metal only: fused point formulas (fast/fused.py)
        sys.path.insert(0, str(HERE.parent / "fast")); import fused; FUSE = fused.install(S.pick_device())  # noqa: E401, E702
    run.ID = re.compile(run.ID.pattern.replace("M3)", "M3e)"))
    run.AMENDMENTS[:] = ["A-001", "A-002", "A-003", "A-004", "A-005", "A-006"]
    terms.model, terms.parse_level = Model, lambda level: None
    run.Run = Run


if __name__ == "__main__":
    patch()
    run.main()
