#!/usr/bin/env python3
"""Time step against grid in the strict 2D solver: a diagnostic beside the audit's matched refinements (task-shatter-planar-audit).
Retired seed 0 only; decides nothing and changes no frozen rule.

Binyamin suggested a variable time step: let the step follow the flow, as small as the physics needs. planar2d already varies dt with
the CFL bound; here an error-controlled step (step doubling: one SSP-RK2 step of h against two of h/2, local error ~ h^3) runs beside
it. A step is accepted when the doubling error is under rtol, and may shrink below the CFL step. Under Tom's rule (proto/amtflow/AGENTS.md)
there is no minimum step: a step that would not advance t in float64 (or fall below the Planck time t_P = 1.6163e-20 fm/c, GOVERNING.md;
t_r = r_e/c = 2.8179 fm/c) stops the run as Unresolved, with where it happened; a step budget (40x the CFL run's steps) stops it as a
resource limit. Nothing is ever forced through. The smallest accepted step is recorded as dt/t_P, over all steps and over the steps not
cut short by a sampling time.

Runs are strict (no floor, no cut-off in use): a run that reaches P <= 0 stops there, Unresolved. Its stop time is itself a measurement:
if it converges under dt halving and under refinement, leaving the law's domain is a resolved event of the flow, not of the numerics.
  S  G1 random swirl, M 0.3, l = 1: smooth; kinetic energy and broken fraction at t = 10
  G  G4 impact, M 1.2, l = 1: when and where it leaves the domain
  M  the marginal G4: the lowest M in (0.3, 0.6, 0.9) whose strict run at 128 cells stops at the cut-off by t = 20
All: seed 0 (retired, SA-2), base A, 128 cells. Configurations: base (CFL 0.4, dtmax 0.25 t_r); dt/2, dt/4 on the same grid; 2N; minmod;
sampling cadence halved; variable step at rtol 1e-3 and 1e-4.

    python shatter/dt2d.py PROCS          -> receipts/dt2d.json"""
import json
import math
import multiprocessing as mp
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
TP = 1.6163e-20 / 2.8179                                                                    # Planck time in t_r
EPS = np.finfo(float).eps


class Budget(Exception):
    pass


class Guard:
    def __init__(self, budget, every):
        self.budget, self.every, self.n, self.hmin, self.hmin_free, self.hmax, self.tprev = budget, every, 0, math.inf, math.inf, 0.0, 0.0

    def accept(self, r, h):
        self.n += 1; self.hmin = min(self.hmin, h); self.hmax = max(self.hmax, h)
        if abs(r.t / self.every - round(r.t / self.every)) > 1e-9:                        # a step not cut short by a sampling time
            self.hmin_free = min(self.hmin_free, h)
        if self.n > self.budget:
            raise Budget(f"step budget {self.budget} reached at t = {r.t}")

    def each(self, r):
        h = r.t - self.tprev; self.tprev = r.t; self.accept(r, h)

    def out(self):
        return dict(steps=self.n, dt_min=self.hmin, dt_max=self.hmax, dt_min_over_tP=self.hmin / TP, dt_min_free=self.hmin_free, dt_min_free_over_tP=self.hmin_free / TP)


def errnorm(a, b, rtol):
    atol = rtol * 1e-3; e = 0.0
    for k in ("U", "C"):
        A, B = a[k], b[k]
        s = np.stack([np.abs(A[0]), np.maximum(np.abs(A[1]), np.abs(A[0])), np.maximum(np.abs(A[2]), np.abs(A[0]))]) if k == "U" else np.maximum(np.abs(A), 1.0)
        e = max(e, float(np.max(np.abs(A - B) / (atol + rtol * s))))
    return e / 3.0                                                                            # Richardson: two halves against one, order 2


def adaptive(r, t_end, every, on, rtol, g, P):
    """step doubling; no minimum step: a step that cannot advance the clock (or is below t_P) stops the run (Unresolved)"""
    h_try = None; n = int(round(r.t / every)); g.rejected = 0
    while r.t < t_end:
        target = min(t_end, (n + 1) * every)
        while r.t < target:
            s0 = r.state(); t0 = r.t
            r.step(t_end=min(target, t0 + h_try) if h_try else target); h1 = r.t - t0; full = r.state()
            r.load(s0); r.step(t_end=t0 + h1 / 2)
            while r.t < t0 + h1:
                r.step(t_end=t0 + h1)
            half = r.state(); err = errnorm(full, half, rtol)
            if err <= 1.0:
                g.accept(r, h1); h_try = h1 * (2.0 if err == 0 else min(2.0, 0.9 * err ** (-1 / 3)))
            else:
                r.load(s0); g.rejected += 1; h_try = h1 * max(0.2, 0.9 * err ** (-1 / 3))
                if not (t0 + h_try > t0) or h_try < TP:
                    raise P.Unresolved("variable step: the error control asks for a step that cannot advance the clock or is below t_P",
                                       quantity="dt", value=h_try, t=t0, step=r.steps, err=err)
        n += 1
        if on and on(r) is False:
            break


def build(case, cfg):
    import ensemble2d as E
    import planar2d as P
    from core1d import Law
    N = 128 * (2 if cfg == "2N" else 1); lim = "minmod" if cfg == "minmod" else "mc"
    cfl, dtmax = {"dt/2": (0.2, 0.125), "dt/4": (0.1, 0.0625)}.get(cfg, (0.4, 0.25))
    law = Law(); fam, M, t_end = ("G1", 0.3, 10.0) if case == "S" else ("G4", 1.2 if case == "G" else case[1], 20.0)
    rho, u, v, L = E.make(fam, M, 1.0, 0, N, law, strict=True)
    return P.Run(law, N, L, rho, u, v, cfl=cfl, dtmax=dtmax, limiter=lim, strict=True), t_end, 0.1


def job(a):
    import planar2d as P
    case, cfg, budget = a
    r, t_end, every = build(case, cfg)
    if cfg == "cadence/2":
        every /= 2
    rows = []
    def on(r_):
        rr = r_.U[0]; q = r_.look(); rows.append(dict(t=r_.t, rho_min=float(rr.min()), broken=q["broken"], E_kin=q["E_kinetic"], mach_max=q["mach_max"]))
    g = Guard(budget, every); t0 = time.time(); stop = None; status = "ok"; on(r)
    try:
        if cfg.startswith("var"):
            adaptive(r, t_end, every, on, float(cfg.split("=")[1]), g, P)
        else:
            r.run(t_end, every, on, each=g.each)
    except P.Unresolved as e:
        status, stop = "unresolved", e.info
    except Budget as e:
        status, stop = "resource stop", dict(what=str(e))
    res = dict(case=case if isinstance(case, str) else f"M{case[1]}", cfg=cfg, status=status, stop=stop, t_end=r.t, N=r.N, wall_s=round(time.time() - t0, 1),
               end=rows[-1] if rows else None, rows=rows, **g.out())
    if cfg.startswith("var"):
        res["rejected"] = g.rejected
    return res


def marginal():
    import planar2d as P
    for M in (0.3, 0.6, 0.9):
        r, t_end, every = build(("M", M), "base")
        try:
            r.run(t_end, every)
        except P.Unresolved as e:
            if "cut-off" in e.info["what"]:
                return M
    return None


if __name__ == "__main__":
    procs = int(sys.argv[1])
    CF = ["base", "dt/2", "dt/4", "2N", "minmod", "cadence/2", "var=1e-3", "var=1e-4"]
    Mm = marginal(); print("marginal M", Mm, flush=True)
    cases = ["S", "G"] + ([("M", Mm)] if Mm else [])
    R = []; base_steps = {}
    with mp.get_context("spawn").Pool(procs) as p:
        for res, c in zip(p.map(job, [(c, "base", 10 ** 7) for c in cases]), cases):
            base_steps[str(c)] = res["steps"]; R.append(res)
            print(json.dumps({k: res[k] for k in ("case", "cfg", "status", "t_end", "steps", "dt_min_over_tP")}, default=float), flush=True)
        J = [(c, cf, 40 * max(base_steps[str(c)], 1)) for c in cases for cf in CF[1:]]
        for res in p.imap_unordered(job, J):
            R.append(res)
            print(json.dumps({k: res.get(k) for k in ("case", "cfg", "status", "t_end", "steps", "dt_min_over_tP", "dt_min_free_over_tP", "rejected", "wall_s")}, default=float), flush=True)
    (HERE / "receipts").mkdir(exist_ok=True)
    (HERE / "receipts" / "dt2d.json").write_text(json.dumps(dict(marginal_M=Mm, t_P_in_t_r=TP, strict=True, runs=R), indent=1, default=float) + "\n")
