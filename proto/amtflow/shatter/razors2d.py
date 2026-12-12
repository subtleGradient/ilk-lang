#!/usr/bin/env python3
"""Razors E1 and E3 of COLLIDER-PLAN section 4 on the 2D generic ensemble: evidence runs, nothing put in.

    python shatter/razors2d.py run PROCS SHARD NSHARDS [--N 128] [--seeds 0] [--variants A,B] [--cuts any,broken] [--data DIR]
    python shatter/razors2d.py table                                   receipts/e13-*.jsonl -> receipts/e13.json and the verdicts

E1  does the medium break at all, anywhere in the ensemble, without the run blowing up?
E3  does any void outlive the flow that made it?

The numbers that decide them (what counts as a void, as calm, as outliving) are frozen by amendment in SHATTER-LEDGER.md before the
first run; this file reads them from MARKS and refuses to run if the amendment is not there.

Each run: amtstream with the recipe (commit, variant, cell, seed, numerics) and its sha256, scalars and the structure table at every
sample, events (void born, void gone, calm, blow-up), and fields at 64^2 (rho, speed, vorticity, alpha_s^2, broken) at up to 64 frames;
at the end a bit-for-bit re-run of a stretch from a stored state."""
import hashlib
import json
import math
import multiprocessing as mp
import os
import shutil
import socket
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent.parent / "amtstream")]
import ensemble2d as E  # noqa: E402
import planar2d as P  # noqa: E402
from core1d import Law  # noqa: E402

REC = HERE / "receipts"
VARIANTS = {"A": Law().dict(), "B": dict(Law().dict(), load="shear")}
MACH = (0.1, 0.3, 0.6, 0.9, 1.2)
SCALES = (0.01, 0.1, 1.0, 10.0, 100.0)
CELLS = [("G1", {}), ("G2", {}), ("G12", {}), ("G3", dict(offset=0.0)), ("G3", dict(offset=0.5)), ("G3", dict(offset=1.0)), ("G4", {}), ("G5", {}),
         *[("G6", dict(dP=d)) for d in (0.3, -0.3, 1.0, -1.0, 3.0, -3.0)]]
MARKS = None                                     # set from the amendment: see marks()
PLANT = None                                     # audit2d.py sets this to script the voids of a test run; never set for evidence


def marks():
    """the frozen numbers (SHATTER-LEDGER.md, amendment SA-1); refuses without them"""
    txt = (HERE.parent / "SHATTER-LEDGER.md").read_text()
    if "**SA-2" not in txt:
        raise SystemExit("no amendment SA-2 in SHATTER-LEDGER.md: the audited marks of E1 and E3 are not frozen; nothing runs")
    return dict(min_void_cells=4, resolved_cells=4.0, calm_frac=1e-3, calm_margin=2, outlive_tau=10.0, horizon=100.0, everywhere=0.5, samples=200, books_gain=0.01)


def jobs(seeds=(0,), N=128, variants=("A", "B"), cuts=("any", "broken")):
    J = []
    for vn in variants:
        for cut in cuts:
            for fam, kw in CELLS:
                for M in (MACH if fam != "G6" else (0.0,)):
                    for s in SCALES:
                        for seed in seeds:
                            tag = fam + "".join(f".{k}={v}" for k, v in kw.items())
                            J.append(dict(id=f"{vn}|cut={cut}|{tag}|M{M}|s{s}|seed{seed}|N{N}", variant=vn, cut=cut, law=VARIANTS[vn], family=fam, kw=kw, M=M,
                                          scale=s, seed=seed, N=N))
    return J


def recipe(j):
    r = dict(kind="evidence", stage="2D", razors=["E1", "E3"], solver="proto/amtflow/shatter/planar2d.py", generator="proto/amtflow/shatter/ensemble2d.py",
             commit=os.environ.get("AMTFLOW_COMMIT"), upstream="02617fb", prereg="SHATTER-PREREG.md e142224280f0c186 + SA-1 + SA-2", job={k: j[k] for k in ("id", "variant", "cut", "law", "family", "kw", "M", "scale", "seed", "N")},
             numerics=dict(cfl=0.4, dtmax=0.25, floor=1e-6, reconstruction="MC limiter", flux="HLL", integrator="SSP-RK2 + split relaxation"),
             closure=dict(cut=j["cut"], lineage="overlap, every step, reach 1 cell"),
             host=socket.gethostname().split(".")[0], precision="float64", device="cpu",
             ledger_sha256=hashlib.sha256((HERE.parent / "SHATTER-LEDGER.md").read_bytes()).hexdigest()[:16])
    r["sha256"] = hashlib.sha256(json.dumps(r, sort_keys=True, default=str).encode()).hexdigest()
    return r


def work(a):
    j, data, mk = a
    import amtstream as ams
    law = Law(**j["law"]); t0 = time.time()
    rho, u, v, L = E.make(j["family"], j["M"], j["scale"], j["seed"], j["N"], law, **j["kw"])
    run = P.Run(law, j["N"], L, rho, u, v, cut=j["cut"]); rc = recipe(j)
    if PLANT:                                                                           # audit2d.py only: scripted voids, a planted check run
        PLANT(run); rc["kind"] = "planted"; sid = "e13-" + rc["sha256"][:16]
    shutil.rmtree(Path(data) / "streams" / sid, ignore_errors=True)
    w = ams.Writer(Path(data) / "streams", label=j["id"], run_id=sid, series="shatter-2D-E1E3", synthetic=False, solver=rc["solver"], device="cpu", t_units="t_r",
                   units=dict(length="c t_r", speed="c", density="rho_0"), params=rc)
    out = dict(j, recipe_sha=rc["sha256"], stream=sid, L=L, generic=E.generic(run), blowup=False, broke=False, everywhere=0, samples=0, voids_max=0,
               first_void=None, calm=None, R_calm_cells=None, resolved=None, outlived=None, censored=False, died=None, pieces_max=None, mergers=None,
               reopened=None, books_peak=0.0, life=[], exact=None)
    if not out["generic"]:
        w.event("not generic", {}, t=0.0, step=0); w.close("not generic"); return out
    ell = j["scale"]; T = mk["horizon"] * ell                                          # horizon: 100 flow lengths at c
    every = T / mk["samples"]; frames = set(np.linspace(0, mk["samples"], 64).round().astype(int).tolist())
    calm_t = None; R_calm = None; snaps = {}; n = 0; lin = [None]

    def each(r):
        if lin[0] is not None:
            lin[0].step(r)

    def sample(r):
        nonlocal n, calm_t, R_calm
        S = P.structures(r, mk["min_void_cells"]); q = r.look()
        a2, now = P.state_fields(r.U, r.C, r.kind, law.pc, P.LOAD[law.load], P.TEST[law.test], law.de, law.tresca_k, law.alpha, law.tr, r.dx, r.floor, r.clip)
        vm = r.void_mask()
        from scipy import ndimage
        near = ndimage.binary_dilation(np.tile(vm, (3, 3)), iterations=mk["calm_margin"])[j["N"]:2 * j["N"], j["N"]:2 * j["N"]] if vm.any() else vm
        load_frac = float((now & ~near).mean())
        q.update(voids=len(S), load_frac=load_frac, R_max=max([s["R"] for s in S], default=0.0))
        out["books_peak"] = max(out["books_peak"], q["books"])
        w.scalars({k: float(x) for k, x in q.items()}, t=r.t, step=r.steps)
        if S:
            w.particles("voids", np.arange(len(S)), np.array([[s["x"], s["y"], 0.0] for s in S]), t=r.t, step=r.steps, units="c t_r",
                        attrs=np.array([[s["area"], s["R"], s["Gamma"], s["hand"]] for s in S]), attr_names=["area", "R", "Gamma", "hand"])
        out["samples"] += 1; out["voids_max"] = max(out["voids_max"], len(S)); out["everywhere"] += q["broken"] >= mk["everywhere"]
        if S and out["first_void"] is None:
            out["first_void"] = r.t; out["broke"] = True; w.event("void born", dict(n=len(S)), t=r.t, step=r.steps)
        if out["first_void"] is not None and calm_t is None and load_frac < mk["calm_frac"]:
            calm_t = r.t; R_calm = q["R_max"]; out["calm"] = calm_t; out["R_calm_cells"] = R_calm / r.dx; out["resolved"] = R_calm / r.dx >= mk["resolved_cells"]
            w.event("calm", dict(R=R_calm, cells=R_calm / r.dx, resolved=out["resolved"]), t=r.t, step=r.steps)
            lin[0] = P.Lineage(r, mk["min_void_cells"])
        out["life"].append((r.t, len(S), q["R_max"], q["broken"], load_frac))
        if n in frames:
            sm = lambda f: f.reshape(64, j["N"] // 64, 64, j["N"] // 64).mean((1, 3)) if j["N"] >= 64 else f  # noqa: E731
            rr, uu, vv = r.prim()
            F = np.stack([sm(rr), sm(np.hypot(uu, vv)), sm(r.vorticity()), sm(np.clip(a2, -10, 1)), sm(now.astype(float))]).astype(np.float32)
            w.field("summary", F, t=r.t, step=r.steps, grid=ams.grid(list(F.shape[1:]), spacing=L / F.shape[1], periodic=True, units="c t_r"), units="mixed", enc="q16",
                    compress=True, comp_shape=[5], components=["rho", "speed", "vorticity", "alpha_s2", "broken_now"])
        snaps[n] = r.state(); n += 1
        if calm_t is not None:
            # the same cavities, followed every step from calm (SA-2): a void elsewhere does not count, nor one reopened after its death
            tau = max(R_calm, 1e-300) * math.sqrt(1.0 / law.pc); g = lin[0]; ok = g.alive()
            out.update(died=g.dead, pieces_max=g.pieces_max, mergers=g.mergers)
            if g.dead is not None and out["reopened"] is None:
                from scipy import ndimage
                out["reopened"] = False; out["_last"] = ndimage.binary_dilation(np.tile(g.last, (3, 3)), iterations=2)[j["N"]:2 * j["N"], j["N"]:2 * j["N"]]
            if out.get("_last") is not None and (vm & out["_last"]).any():
                out["reopened"] = True
            end = calm_t + mk["outlive_tau"] * tau
            if (r.t >= end or g.dead is not None) and out["outlived"] is None:
                out["outlived"] = ok; w.event("outlived" if ok else "did not outlive", dict(tau=tau, died=g.dead, pieces=g.pieces_max, mergers=g.mergers), t=r.t, step=r.steps)
            if out["outlived"] is True or r.t >= end:
                return False                       # after a death, sampling goes on to the window's end: a reopening is recorded (an ambiguity), never a pass
    try:
        sample(run); run.run(T, every, sample, each=each)
    except FloatingPointError:
        out["blowup"] = True; w.event("blow-up", {}, t=run.t, step=run.steps)
    out.pop("_last", None)
    if calm_t is not None and out["outlived"] is None and not out["blowup"]:
        out["censored"] = True; w.event("censored: the horizon came before 10 tau_R after calm", {}, t=run.t, step=run.steps)
    if out["outlived"] is False and out["reopened"] is None:
        out["reopened"] = False
    ks = sorted(snaps)
    if len(ks) >= 2 and not out["blowup"]:                                             # determinism: one sampling interval again
        a_, b_ = ks[len(ks) // 2 - 1], ks[len(ks) // 2]
        r2 = P.Run(law, j["N"], L, rho, u, v, cut=j["cut"]); r2.load(snaps[a_])
        r2.run(snaps[b_]["t"], every)
        out["exact"] = all(np.array_equal(snaps[b_][k], r2.state()[k]) if isinstance(snaps[b_][k], np.ndarray) else snaps[b_][k] == r2.state()[k] for k in snaps[b_])
    w.event("determinism", dict(exact=out["exact"]), t=run.t, step=run.steps)
    w.close("ok" if not out["blowup"] else "blow-up")
    out.update(t_end=run.t, steps=run.steps, wall_s=round(time.time() - t0, 1), books=run.look()["books"])
    return out


def verdicts(R, mk=None):
    """per variant and closure: E1 and E3 by the frozen marks (SA-1 as amended by SA-2; read the amendment for the words)"""
    gain = (mk or dict(books_gain=0.01))["books_gain"]; V = {}
    for r in R:
        v = V.setdefault(f'{r["variant"]}|cut={r.get("cut", "any")}', dict(runs=0, not_generic=0, void_runs=0, generic=0, blowups=0, broke=0, everywhere_runs=0,
                                                                        outlived=0, calm=0, censored=0, unresolved=0, reopened=0, merged=0, split=0))
        v["runs"] += 1
        if not r["generic"]:
            v["not_generic"] += 1; continue
        if not r["blowup"] and (r.get("books_peak", r.get("books", 0)) > gain or r["exact"] is not True):
            v["void_runs"] += 1; continue                                               # a gain in the books, or no bit-for-bit replay
        v["generic"] += 1; v["blowups"] += r["blowup"]; v["broke"] += r["broke"] and not r["blowup"]
        v["everywhere_runs"] += r["samples"] > 0 and r["everywhere"] >= r["samples"] / 2
        if r["calm"] is not None and not r["blowup"]:
            if not r.get("resolved"):
                v["unresolved"] += 1
            elif r.get("censored"):
                v["censored"] += 1
            else:
                v["calm"] += 1; v["outlived"] += bool(r["outlived"])
                v["reopened"] += bool(r.get("reopened")); v["merged"] += bool(r.get("mergers")); v["split"] += (r.get("pieces_max") or 0) > 1
    for v in V.values():
        if v["generic"] == 0:
            v["E1"] = v["E3"] = "undecided: no eligible run"; continue
        v["E1"] = "passes" if v["broke"] > 0 and v["everywhere_runs"] < v["generic"] else "killed"
        v["E3"] = "passes" if v["outlived"] > 0 else ("killed at this block and grid (a kill stands only if block 1 and 256 cells agree)" if v["calm"] > 0
                                                      else "undecided: no resolved, uncensored run became calm")
    return V


def main():
    cmd = sys.argv[1]; data = sys.argv[sys.argv.index("--data") + 1] if "--data" in sys.argv else os.path.expanduser("~/amtflow-data/shatter2d")
    REC.mkdir(exist_ok=True)
    if cmd == "run":
        mk = marks(); procs, shard, ns = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        opt = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
        J = jobs(tuple(int(x) for x in opt("--seeds", "0").split(",")), int(opt("--N", "128")), tuple(opt("--variants", "A,B").split(",")), tuple(opt("--cuts", "any,broken").split(",")))
        J = [j for j in J if int(hashlib.sha256(j["id"].encode()).hexdigest(), 16) % ns == shard]
        out = REC / f"e13-{shard}.jsonl"
        done = {json.loads(l)["id"] for l in open(out)} if out.exists() else set()
        J = [j for j in J if j["id"] not in done]
        J.sort(key=lambda j: -j["scale"])                                               # the long ones first
        print(len(J), "runs", flush=True); t0 = time.time()
        with mp.get_context("spawn").Pool(procs) as p:
            for i, r in enumerate(p.imap_unordered(work, [(j, data, mk) for j in J])):
                with open(out, "a") as f:
                    f.write(json.dumps(r, default=float) + "\n")
                print(f"{i + 1}/{len(J)} {time.time() - t0:.0f} s {r['id']} broke {r['broke']} calm {r['calm'] is not None} outlived {r['outlived']} exact {r['exact']}", flush=True)
    if cmd == "table":
        R = [json.loads(l) for f in sorted(REC.glob("e13-[0-9]*.jsonl")) for l in open(f)]
        V = verdicts(R, marks())
        (REC / "e13.json").write_text(json.dumps(dict(runs=len(R), variants=V), indent=1) + "\n")
        for k, v in V.items():
            print(k, v)


if __name__ == "__main__":
    main()
