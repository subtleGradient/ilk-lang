#!/usr/bin/env python3
"""Audit of the 2D razors after review (task-shatter-planar-audit, REVIEW-ASTRA.md): known-answer tests for the two faults found, all
planted check runs that decide nothing.

  1 lineage   a void that outlives must be the SAME void, followed every step from calm (planar2d.Lineage): scripted masks for
              replacement, a periodic wrap, a split, a merger, a reopening; razors2d.work itself on scripted voids (a replacement,
              which the SA-1 rule passed, a late calm that must be censored, a blow-up, a missing replay, all-ineligible rows);
              the solver's own ideal hollow vortices drifting across the box, and a Rayleigh collapse, which must die
  2 cut       pressure cut everywhere (cut = any) against only in broken medium (cut = broken), the closure axis of SHATTER-CLOSURE.md:
              a symmetric rarefaction of his K law past P = 0 with breaking off: exact middle state under tension, a void under the
              cut; the same with his test (A), which breaks at P = alpha^2 P_c / De^2 and opens a void under either cut; a drift
              across v_s under B breaks everywhere (the preferred frame); books do not gain

    python shatter/audit2d.py [smoke|full] --regularized      -> receipts/audit2d.json (full)

Gated: planted voids on planar2d's regularized path, a diagnostic (proto/amtflow/STRICT-GATES.md)."""
import json
import math
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import planar2d as P  # noqa: E402
import razors2d as Z  # noqa: E402
from core1d import Law, wall_speed  # noqa: E402

# GATE (2026-12-12, Tom's no-fudge rule, proto/amtflow/AGENTS.md): every run below is planar2d's regularized path (strict=False), and
# the lineage tests plant voids, which cannot start in strict mode. Register: proto/amtflow/STRICT-GATES.md
if "--regularized" not in sys.argv:
    raise SystemExit("gated: the lineage and cut tests plant voids and run planar2d's regularized path (density floor 1e-6, pressure "
                     "cut-off, tension past P = 0); they audit the historical instrument, not the strict one. Re-run with "
                     "`[smoke|full] --regularized` for the historical diagnostic (receipts/audit2d.json)")

FULL = "full" in sys.argv[1:]
out = {}


def note(name, ok, **kw):
    out[name] = dict(ok=bool(ok), **kw); print("ok  " if ok else "FAIL", name, {k: v for k, v in kw.items()}, flush=True)


def disk(N, cx, cy, R):
    i = np.arange(N)[:, None]; j = np.arange(N)[None, :]
    di = np.minimum(abs(i - cx) % N, N - abs(i - cx) % N); dj = np.minimum(abs(j - cy) % N, N - abs(j - cy) % N)
    return di ** 2 + dj ** 2 <= R * R


class Fake:
    def __init__(self, masks):
        self.masks, self.t, self.k = masks, 0.0, 0

    def void_mask(self):
        return self.masks[min(self.k, len(self.masks) - 1)]


def follow(masks, min_cells=4):
    f = Fake(masks); g = P.Lineage(f, min_cells)
    for k in range(1, len(masks)):
        f.k = k; f.t = float(k); g.step(f)
    return g, g.alive()


# ---------------------------------------------------------------------------------------------------------- 1 lineage, scripted
N = 32
rep = [disk(N, 8, 8, 3)] * 5 + [disk(N, 24, 24, 3)] * 5
g, ok = follow(rep)
note("lineage: a void replaced by another elsewhere is dead (the SA-1 rule, 'a void exists at the end', said outlived)", not ok and g.dead == 5.0,
     sa1_rule_said=bool(rep[-1].any()))
wrap = [disk(N, (4 - k) % N, 16, 3) for k in range(3 * N)]                                 # one cell a step, three times round the box
g, ok = follow(wrap)
note("lineage: a void crossing the periodic edge three times is alive and one piece", ok and g.pieces_max == 1 and g.mergers == 0)
dumb = [disk(N, 16, 10, 3) | disk(N, 16, 22, 3) | (np.abs(np.arange(N)[:, None] - 16) <= 1) & (np.abs(np.arange(N)[None, :] - 16) <= 6)] * 3 + \
       [disk(N, 16, 10, 3) | disk(N, 16, 22, 3)] * 3
g, ok = follow(dumb)
note("lineage: a void that splits is alive, with 2 pieces counted", ok and g.pieces_max == 2)
mer = [disk(N, 10, 16, 3) | disk(N, 22, 16, 3)] * 2
mer = [disk(N, 10, 16, 3)] + mer[:1] + [disk(N, 10, 16, 3) | disk(N, 22, 16, 3) | (np.abs(np.arange(N)[:, None] - 16) <= 6) & (np.abs(np.arange(N)[None, :] - 16) <= 1)] * 2
g, ok = follow(mer)
note("lineage: a void swallowing one it did not descend from is alive, with 1 merger counted", ok and g.mergers == 1)
reo = [disk(N, 16, 16, 3)] * 3 + [np.zeros((N, N), bool)] + [disk(N, 16, 16, 3)] * 3
g, ok = follow(reo)
note("lineage: a void that closes for one step and reopens in place is dead", not ok and g.dead == 3.0)
g, ok = follow([disk(N, 16, 16, 3)] + [disk(N, 16, 16, 0.5)] * 2)
note("lineage: a void shrunk below 4 cells is not alive (unresolved debris)", not ok)


# ---------------------------------------------------------------------------------------------------------- 1 razors2d.work, scripted
def script(masks_by_t):
    """razors2d.PLANT: the run's voids follow a script in time; the medium itself stays at rest and unbroken (law A)"""
    def plant(run):
        run.void_mask = lambda: masks_by_t(run.t, run.N)
        run.vacuum_mask = lambda: masks_by_t(run.t, run.N)                                 # both readings see the script
    return plant


def work(masks_by_t, step_hook=None, N=32):
    Z.PLANT = script(masks_by_t)
    j = dict(id="audit", variant="A", cut="any", law=Law().dict(), family="G1", kw={}, M=0.0, scale=1.0, seed=0, N=N)
    try:
        if step_hook:
            orig = P.Run.step
            P.Run.step = lambda self, t_end=None: (step_hook(self), orig(self, t_end))[1]
        with tempfile.TemporaryDirectory() as d:
            return Z.work((j, d, MK))
    finally:
        Z.PLANT = None
        if step_hook:
            P.Run.step = orig


MK = dict(min_void_cells=4, resolved_cells=4.0, calm_frac=1e-3, calm_margin=2, outlive_tau=10.0, horizon=100.0, everywhere=0.5, samples=200, books_gain=0.01)
E = np.zeros((N, N), bool)
r = work(lambda t, n: E if t == 0 else (disk(n, 8, 8, 5) if t < 5 else disk(n, 24, 24, 5)))          # R = 5 cells of 0.25: tau_R = 1.77, window 17.7
o = r["E3"]["P0"]
note("razors2d: a void replaced at t = 5 by another elsewhere does not outlive (both readings)", all(r["E3"][k]["outlived"] is False for k in Z.READINGS)
     and o["calm"] is not None and not o["censored"], calm=o["calm"], died=o["died"], reopened=o["reopened"])
r = work(lambda t, n: E if t == 0 else disk(n, 8, 8, 5))
note("razors2d: the same void throughout outlives", all(r["E3"][k]["outlived"] is True for k in Z.READINGS) and r["exact"] is True)
r = work(lambda t, n: E if t < 95 else disk(n, 8, 8, 5))
note("razors2d: a void first calm at t = 95 of 100, window 17.7: censored, neither outlived nor dead", r["E3"]["P0"]["censored"] and r["E3"]["P0"]["outlived"] is None,
     calm=r["E3"]["P0"]["calm"])
r = work(lambda t, n: E if t == 0 else (disk(n, 8, 8, 5) if not 5 <= t < 6 else E))
note("razors2d: a void closing at t = 5 and opening again in place: did not outlive, reopening flagged", r["E3"]["P0"]["outlived"] is False and r["E3"]["P0"]["reopened"] is True)


def boom(run):
    if run.t > 3:
        run.U[0, 0, 0] = np.nan


r = work(lambda t, n: E if t == 0 else disk(n, 8, 8, 5), boom)
note("razors2d: a blow-up is recorded as one, with no replay", r["blowup"] and r["exact"] is None)
V = Z.verdicts([dict(r, generic=False, variant="A", cut="any")] * 3)
note("verdicts: all rows ineligible -> undecided, not killed", V["A|cut=any|void=P0"]["E1"].startswith("undecided") and V["A|cut=any|void=P0"]["E3"].startswith("undecided"))
base = work(lambda t, n: E if t == 0 else disk(n, 8, 8, 5))
V = Z.verdicts([dict(base, exact=None)], MK)
note("verdicts: a run without its bit-for-bit replay is void", V["A|cut=any|void=P0"]["void_runs"] == 1 and V["A|cut=any|void=P0"]["generic"] == 0)
V = Z.verdicts([dict(base, books_peak=0.02, books=0.0)], MK)
note("verdicts: a peak gain in the books above 1 % voids the run even if the end is clean", V["A|cut=any|void=P0"]["void_runs"] == 1)
V = Z.verdicts([dict(base, E3={k: dict(base["E3"][k], censored=True, outlived=None) for k in Z.READINGS})], MK)
note("verdicts: a censored run is neither a pass nor a kill", V["A|cut=any|void=P0"]["censored"] == 1 and V["A|cut=any|void=P0"]["E3"].startswith("undecided"))


# ---------------------------------------------------------------------------------------------------------- 1 lineage, the solver
def quartet(N, drift=0.0, a0=1.0):
    uw = wall_speed("K", 0.5); L = 16 * a0
    x = (np.arange(N) + 0.5) * L / N; X, Y = np.meshgrid(x, x, indexing="ij"); U = np.zeros((N, N)); V_ = np.zeros((N, N))
    from core1d import equilibrium
    for cx, cy, sg in ((L / 4, L / 4, 1), (3 * L / 4, L / 4, -1), (L / 4, 3 * L / 4, -1), (3 * L / 4, 3 * L / 4, 1)):
        dx_, dy_ = X - cx, Y - cy; r2 = np.maximum(dx_ ** 2 + dy_ ** 2, 1e-12); f = sg * a0 * uw / r2 * np.exp(-r2 / (L / 4) ** 2)
        U += -dy_ * f; V_ += dx_ * f
    rho = np.maximum(equilibrium("K", 0.5, np.hypot(U, V_)), 1e-6)
    return L, rho, U + drift, V_, uw


ideal = Law(press="K", test="never", broken="K", mu=0.0)
Nq = 128 if FULL else 64
L, rho, U, V_, uw = quartet(Nq, drift=0.3)
r = P.Run(ideal, Nq, L, rho, U, V_, strict=False); g = P.Lineage(r, 4); n0 = int(g.m.sum())
r.run(L / 2 / 0.3, L / 2 / 0.3 / 10, each=g.step)                                           # half the box at 0.3 c: two of them cross the edge
note("solver: four ideal hollow vortices drifting half the box at 0.3 c (two cross the edge) are followed, none lost, none merged", g.alive() and g.mergers == 0,
     N=Nq, cells0=n0, cells_end=int(g.m.sum()), pieces=g.pieces_max)
lw = Law(press="K", pc=0.5, test="never", broken="K", mu=0.0); Nr = 256 if FULL else 64; a0 = 1.0; Lr = 16 * a0
x = (np.arange(Nr) + 0.5) * Lr / Nr; X, Y = np.meshgrid(x, x, indexing="ij"); rr2 = (X - Lr / 2) ** 2 + (Y - Lr / 2) ** 2
r = P.Run(lw, Nr, Lr, np.where(rr2 < a0 ** 2, 1e-6, 1.0), np.zeros((Nr, Nr)), np.zeros((Nr, Nr)), strict=False); g = P.Lineage(r, 4); back = []
r.run(5.0, 0.05, lambda r: back.append((r.t, int(r.void_mask().sum()))), each=g.step)
note("solver: an empty cylinder that collapses (Rayleigh) is dead; reopening in place after it is recorded", g.dead is not None and g.dead < 2.0,
     died=g.dead, voids_after=[b for b in back if g.dead is not None and b[0] > g.dead and b[1] > 0][:3])


# ---------------------------------------------------------------------------------------------------------- 2 cut
def rarefy(law, cut, N, U0=0.8, t_end=1.0, L=8.0):
    """u = -U0 left of the middle, +U0 right of it, uniform in y: a symmetric rarefaction at L/2 (and a collision at the edge)"""
    x = (np.arange(N) + 0.5) * L / N
    rho = np.ones((N, N)); u = np.where(np.repeat(x[:, None], N, 1) < L / 2, -U0, U0); v = np.zeros((N, N))
    r = P.Run(law, N, L, rho, u, v, cut=cut, strict=False); peak = [0.0]
    r.run(t_end, t_end / 20, lambda r: peak.__setitem__(0, max(peak[0], r.look()["books"])))
    m = r.prim()[0][N // 2 - 1:N // 2 + 1].mean(); p = P._pressure_grid(r.prim()[0], r.kind, law.pc, r.clip)
    return dict(rho_mid=float(m), p_min=float(p.min()), void=float(r.void_mask().mean()), tension=r.look()["tension"], lost=r.lost, books_peak=peak[0],
                broken=float(r.brk.mean()))


U0 = 0.8; exact = (1 + U0 / 2) ** -2; rc = math.exp(-0.5)
grids = (64, 128, 256) if FULL else (32, 64)
off = Law(press="K", pc=0.5, test="never", broken="K", mu=0.0)
tb = [rarefy(off, "broken", n) for n in grids]
note(f"cut = broken, breaking off: middle density of the rarefaction converges to the exact {exact:.4f} (below the cut {rc:.4f}), "
     "in tension, no void, books do not gain", abs(tb[-1]["rho_mid"] / exact - 1) < (0.02 if FULL else 0.1) and abs(tb[-1]["rho_mid"] - exact) <= abs(tb[0]["rho_mid"] - exact)
     and tb[-1]["p_min"] < 0 and tb[-1]["void"] == 0 and max(t["books_peak"] for t in tb) <= 1e-9, rows=tb)
ta = [rarefy(off, "any", n) for n in grids]
note("cut = any, breaking off: the same flow opens a void with no breaking test at all (the fault the review names)",
     all(t["void"] > 0 for t in ta) and max(t["books_peak"] for t in ta) <= 1e-9, rows=ta)
A = Law()
tA = [rarefy(A, c, grids[-1]) for c in ("any", "broken")]
note("base A, his state test: the medium breaks a hair above the cut-off (P = alpha^2 P_c/De^2) and opens a void under either cut; books do not gain",
     all(t["void"] > 0 for t in tA) and max(t["books_peak"] for t in tA) <= 1e-9, rows=dict(zip(("any", "broken"), tA)))
vs = math.sqrt(A.alpha)
B = Law(load="shear"); n = 16
dr = {}
for w in (0.95 * vs, 1.05 * vs):
    r = P.Run(B, n, 1.0, np.ones((n, n)), np.full((n, n), w), np.zeros((n, n)), cut="broken", strict=False); dr[f"{w / vs:.2f} v_s"] = float(r.brk.mean())
note("base B: a uniform drift at 1.05 v_s, no strain, breaks every cell; at 0.95 v_s none (B has a preferred frame)", dr["1.05 v_s"] == 1.0 and dr["0.95 v_s"] == 0.0,
     broken_fraction=dr)

# ---------------------------------------------------------------------------------------------------------- 3 the two void readings
r = P.Run(off, 64, 8.0, np.ones((64, 64)), np.where(np.repeat(((np.arange(64) + 0.5) / 8)[:, None], 64, 1) < 4, -0.8, 0.8), np.zeros((64, 64)), cut="any", strict=False)
r.run(0.3, 0.3)
note("readings: just after a rarefaction lets go, P = 0 holds medium (pressure-free, rho < cut-off) that is not yet vacuum",
     r.void_mask().sum() > 0 and r.vacuum_mask().sum() < r.void_mask().sum(), P0_cells=int(r.void_mask().sum()), vacuum_cells=int(r.vacuum_mask().sum()))
r = P.Run(lw, 64, 16.0, np.where(rr2[::Nr // 64, ::Nr // 64] < 1, 1e-6, 1.0) if Nr >= 64 else None, np.zeros((64, 64)), np.zeros((64, 64)), strict=False)
note("readings: an empty cylinder is a void under both", r.void_mask().sum() == r.vacuum_mask().sum() > 0)

if FULL:
    (HERE / "receipts").mkdir(exist_ok=True); (HERE / "receipts" / "audit2d.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
print("all pass" if all(v["ok"] for v in out.values()) else "SOME FAIL")
