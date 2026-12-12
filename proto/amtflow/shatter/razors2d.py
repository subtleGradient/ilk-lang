#!/usr/bin/env python3
"""Razors E1 and E3 of COLLIDER-PLAN section 4 on the 2D generic ensemble: evidence runs, nothing put in.

    python shatter/razors2d.py run PROCS SHARD NSHARDS [--N 128] [--seeds 0] [--variants A,B] [--cuts any,broken] [--data DIR]
    python shatter/razors2d.py table                                   receipts/e13-*.jsonl -> receipts/e13.json and the verdicts

GATE (2026-12-12, Tom's no-fudge rule, proto/amtflow/AGENTS.md): `run` makes evidence only in strict mode, and strict E1/E3 have no frozen
marks yet (an amendment SA-3 with fresh seeds), so `run` refuses. `run ... --regularized` replays the historical floor-and-cut-off path
(SA-1/SA-2 recipes) as a labelled diagnostic into receipts/e13diag-*.jsonl; it never feeds a verdict.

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


def jobs(seeds=(0,), N=128, variants=("A", "B"), cuts=("any", "broken"), strict=False):
    J = []
    for vn in variants:
        for cut in cuts:
            for fam, kw in CELLS:
                for M in (MACH if fam != "G6" else (0.0,)):
                    for s in SCALES:
                        for seed in seeds:
                            tag = fam + "".join(f".{k}={v}" for k, v in kw.items())
                            J.append(dict(id=f"{vn}|cut={cut}|{tag}|M{M}|s{s}|seed{seed}|N{N}" + ("|strict" if strict else ""), variant=vn, cut=cut,
                                          law=VARIANTS[vn], family=fam, kw=kw, M=M, scale=s, seed=seed, N=N, **({"strict": True} if strict else {})))
    return J


def recipe(j):
    r = dict(kind="evidence" if j.get("strict") else "diagnostic (regularized: density floor 1e-6, pressure cut-off)", stage="2D", strict=bool(j.get("strict")), razors=["E1", "E3"], solver="proto/amtflow/shatter/planar2d.py", generator="proto/amtflow/shatter/ensemble2d.py",
             commit=os.environ.get("AMTFLOW_COMMIT"), upstream="02617fb", prereg="SHATTER-PREREG.md e142224280f0c186 + SA-1 + SA-2", job={k: j[k] for k in ("id", "variant", "cut", "law", "family", "kw", "M", "scale", "seed", "N")},
             numerics=dict(cfl=0.4, dtmax=0.25, floor=1e-6, reconstruction="MC limiter", flux="HLL", integrator="SSP-RK2 + split relaxation"),
             closure=dict(cut=j["cut"], lineage="overlap, every step, reach 1 cell"),
             host=socket.gethostname().split(".")[0], precision="float64", device="cpu",
             ledger_sha256=hashlib.sha256((HERE.parent / "SHATTER-LEDGER.md").read_bytes()).hexdigest()[:16])
    r["sha256"] = hashlib.sha256(json.dumps(r, sort_keys=True, default=str).encode()).hexdigest()
    return r


READINGS = ("P0", "vac")                         # SA-2: the void read as let-go medium (P = 0), and as empty (rho < 1 % of the cut-off)


def masks(r):
    return dict(P0=r.void_mask(), vac=r.vacuum_mask())


def work(a):
    j, data, mk = a
    import amtstream as ams
    from scipy import ndimage
    law = Law(**j["law"]); t0 = time.time(); N = j["N"]
    strict = bool(j.get("strict")); rc = recipe(j)
    try:
        rho, u, v, L = E.make(j["family"], j["M"], j["scale"], j["seed"], N, law, strict=strict, **j["kw"])
        run = P.Run(law, N, L, rho, u, v, cut=j["cut"], strict=strict)
    except P.Unresolved as e:                                                                   # a start outside the law's domain
        return dict(j, recipe_sha=rc["sha256"], generic=None, unresolved=dict(e.info, at="start"))
    if PLANT:                                                                           # audit2d.py only: scripted voids, a planted check run
        PLANT(run); rc["kind"] = "planted"
    sid = "e13-" + rc["sha256"][:16]
    shutil.rmtree(Path(data) / "streams" / sid, ignore_errors=True)
    w = ams.Writer(Path(data) / "streams", label=j["id"], run_id=sid, series="shatter-2D-E1E3", synthetic=False, solver=rc["solver"], device="cpu", t_units="t_r",
                   units=dict(length="c t_r", speed="c", density="rho_0"), params=rc)
    out = dict(j, recipe_sha=rc["sha256"], stream=sid, L=L, generic=E.generic(run), blowup=False, everywhere=0, samples=0, books_peak=0.0, exact=None,
               E3={k: dict(broke=False, voids_max=0, first_void=None, calm=None, R_calm_cells=None, resolved=None, outlived=None, censored=False, died=None,
                           pieces_max=None, mergers=None, reopened=None) for k in READINGS}, life=[])
    if not out["generic"]:
        w.event("not generic", {}, t=0.0, step=0); w.close("not generic"); return out
    ell = j["scale"]; T = mk["horizon"] * ell                                          # horizon: 100 flow lengths at c
    every = T / mk["samples"]; frames = set(np.linspace(0, mk["samples"], 64).round().astype(int).tolist())
    snaps = {}; n = [0]; st = {k: dict(lin=None, tau=None, end=None, last=None) for k in READINGS}

    def each(r):
        for k in READINGS:
            if st[k]["lin"] is not None:
                st[k]["lin"].step(r)

    def sample(r):
        q = r.look(); M = masks(r)
        a2, now = P.state_fields(r.U, r.C, r.kind, law.pc, P.LOAD[law.load], P.TEST[law.test], law.de, law.tresca_k, law.alpha, law.tr, r.dx, r.floor, r.clip)
        out["books_peak"] = max(out["books_peak"], q["books"]); out["samples"] += 1; out["everywhere"] += q["broken"] >= mk["everywhere"]
        life = [r.t, q["broken"]]; done = True
        for k in READINGS:
            o, s_, vm = out["E3"][k], st[k], M[k]
            S = P.structures(r, mk["min_void_cells"], vm)
            near = ndimage.binary_dilation(np.tile(vm, (3, 3)), iterations=mk["calm_margin"])[N:2 * N, N:2 * N] if vm.any() else vm
            load_frac = float((now & ~near).mean()); R_max = max([x["R"] for x in S], default=0.0)
            q[f"voids_{k}"] = len(S); q[f"load_frac_{k}"] = load_frac; q[f"R_max_{k}"] = R_max; life += [len(S), R_max, load_frac]
            if S:
                w.particles(f"voids_{k}", np.arange(len(S)), np.array([[x["x"], x["y"], 0.0] for x in S]), t=r.t, step=r.steps, units="c t_r",
                            attrs=np.array([[x["area"], x["R"], x["Gamma"], x["hand"]] for x in S]), attr_names=["area", "R", "Gamma", "hand"])
            o["voids_max"] = max(o["voids_max"], len(S))
            if S and o["first_void"] is None:
                o["first_void"] = r.t; o["broke"] = True; w.event(f"void born ({k})", dict(n=len(S)), t=r.t, step=r.steps)
            if o["first_void"] is not None and o["calm"] is None and load_frac < mk["calm_frac"]:
                o["calm"] = r.t; o["R_calm_cells"] = R_max / r.dx; o["resolved"] = R_max / r.dx >= mk["resolved_cells"]
                s_["tau"] = max(R_max, 1e-300) * math.sqrt(1.0 / law.pc); s_["end"] = r.t + mk["outlive_tau"] * s_["tau"]
                s_["lin"] = P.Lineage(r, mk["min_void_cells"], (lambda rr, k=k: masks(rr)[k]))
                w.event(f"calm ({k})", dict(R=R_max, cells=o["R_calm_cells"], resolved=o["resolved"]), t=r.t, step=r.steps)
            g = s_["lin"]
            if g is not None:
                # the same cavities, followed every step from calm (SA-2): a void elsewhere does not count, nor one reopened after its death
                ok = g.alive(); o.update(died=g.dead, pieces_max=g.pieces_max, mergers=g.mergers)
                if g.dead is not None and s_["last"] is None:
                    o["reopened"] = False; s_["last"] = ndimage.binary_dilation(np.tile(g.last, (3, 3)), iterations=2)[N:2 * N, N:2 * N]
                if s_["last"] is not None and (vm & s_["last"]).any() and g.dead is not None and r.t > g.dead:
                    o["reopened"] = True
                if (r.t >= s_["end"] or g.dead is not None) and o["outlived"] is None:
                    o["outlived"] = ok
                    w.event(("outlived" if ok else "did not outlive") + f" ({k})", dict(tau=s_["tau"], died=g.dead, pieces=g.pieces_max, mergers=g.mergers), t=r.t, step=r.steps)
            # a reading is done when it outlived, or its window is over; a death keeps it sampling to the window's end (reopening recorded)
            done &= o["outlived"] is True or (s_["end"] is not None and r.t >= s_["end"])
        w.scalars({k: float(x) for k, x in q.items()}, t=r.t, step=r.steps); out["life"].append(life)
        if n[0] in frames:
            sm = lambda f: f.reshape(64, N // 64, 64, N // 64).mean((1, 3)) if N >= 64 else f  # noqa: E731
            rr, uu, vv = r.prim()
            F = np.stack([sm(rr), sm(np.hypot(uu, vv)), sm(r.vorticity()), sm(np.clip(a2, -10, 1)), sm(now.astype(float))]).astype(np.float32)
            w.field("summary", F, t=r.t, step=r.steps, grid=ams.grid(list(F.shape[1:]), spacing=L / F.shape[1], periodic=True, units="c t_r"), units="mixed", enc="q16",
                    compress=True, comp_shape=[5], components=["rho", "speed", "vorticity", "alpha_s2", "broken_now"])
        snaps[n[0]] = r.state(); n[0] += 1
        if done:
            return False
    try:
        sample(run); run.run(T, every, sample, each=each)
    except FloatingPointError:
        out["blowup"] = True; w.event("blow-up", {}, t=run.t, step=run.steps)
    except P.Unresolved as e:                                                                   # strict: stopped, last valid state kept
        out["unresolved"] = e.info; w.event("unresolved", e.info, t=run.t, step=run.steps)
        np.savez_compressed(Path(data) / "streams" / sid / "last_valid_state.npz", **{k: np.asarray(v) for k, v in run.state().items()})
    for k in READINGS:
        o = out["E3"][k]
        if o["calm"] is not None and o["outlived"] is None and not out["blowup"]:
            o["censored"] = True; w.event(f"censored ({k}): the horizon came before 10 tau_R after calm", {}, t=run.t, step=run.steps)
    ks = sorted(snaps)
    if len(ks) >= 2 and not out["blowup"]:                                             # determinism: one sampling interval again
        a_, b_ = ks[len(ks) // 2 - 1], ks[len(ks) // 2]
        r2 = P.Run(law, N, L, rho, u, v, cut=j["cut"], strict=strict); r2.load(snaps[a_])
        r2.run(snaps[b_]["t"], every)
        out["exact"] = all(np.array_equal(snaps[b_][k], r2.state()[k]) if isinstance(snaps[b_][k], np.ndarray) else snaps[b_][k] == r2.state()[k] for k in snaps[b_])
    w.event("determinism", dict(exact=out["exact"]), t=run.t, step=run.steps)
    w.close("ok" if not out["blowup"] else "blow-up")
    out.update(t_end=run.t, steps=run.steps, wall_s=round(time.time() - t0, 1), books=run.look()["books"], lost=run.lost, floor_mass=run.floor_mass)
    return out


def verdicts(R, mk=None):
    """per variant, closure and void reading: E1 and E3 by the frozen marks (SA-1 as amended by SA-2; read the amendment for the words)"""
    gain = (mk or dict(books_gain=0.01))["books_gain"]; V = {}
    for r in R:
        for k in READINGS:
            v = V.setdefault(f'{r["variant"]}|cut={r.get("cut", "any")}|void={k}', dict(runs=0, not_generic=0, void_runs=0, generic=0, blowups=0, broke=0,
                                                                                    everywhere_runs=0, outlived=0, calm=0, censored=0, unresolved=0, reopened=0, merged=0, split=0))
            o = r["E3"][k]; v["runs"] += 1
            if not r["generic"]:
                v["not_generic"] += 1; continue
            if not r["blowup"] and (r.get("books_peak", 0) > gain or r["exact"] is not True):
                v["void_runs"] += 1; continue                                           # a gain in the books, or no bit-for-bit replay
            v["generic"] += 1; v["blowups"] += r["blowup"]; v["broke"] += o["broke"] and not r["blowup"]
            v["everywhere_runs"] += r["samples"] > 0 and r["everywhere"] >= r["samples"] / 2
            if o["calm"] is not None and not r["blowup"]:
                if not o.get("resolved"):
                    v["unresolved"] += 1
                elif o.get("censored"):
                    v["censored"] += 1
                else:
                    v["calm"] += 1; v["outlived"] += bool(o["outlived"])
                    v["reopened"] += bool(o.get("reopened")); v["merged"] += bool(o.get("mergers")); v["split"] += (o.get("pieces_max") or 0) > 1
    for v in V.values():
        if v["generic"] == 0:
            v["E1"] = v["E3"] = "undecided: no eligible run"; continue
        v["E1"] = "passes" if v["broke"] > 0 and v["everywhere_runs"] < v["generic"] else "killed"
        v["E3"] = "passes" if v["outlived"] > 0 else ("killed at this block and grid (a kill stands only if block 2 and 256 cells agree)" if v["calm"] > 0
                                                      else "undecided: no resolved, uncensored run became calm")
    return V


def main():
    cmd = sys.argv[1]; data = sys.argv[sys.argv.index("--data") + 1] if "--data" in sys.argv else os.path.expanduser("~/amtflow-data/shatter2d")
    REC.mkdir(exist_ok=True)
    if cmd == "run":
        reg = "--regularized" in sys.argv
        if not reg and "**SA-3" not in (HERE.parent / "SHATTER-LEDGER.md").read_text():
            raise SystemExit("gated: E1/E3 evidence needs the strict solver and an amendment SA-3 (strict marks, fresh seeds); none exists. "
                             "--regularized replays the historical path as a diagnostic only")
        mk = marks(); procs, shard, ns = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        opt = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
        J = jobs(tuple(int(x) for x in opt("--seeds", "0").split(",")), int(opt("--N", "128")), tuple(opt("--variants", "A,B").split(",")), tuple(opt("--cuts", "any,broken").split(",")),
                 strict=not reg)
        J = [j for j in J if int(hashlib.sha256(j["id"].encode()).hexdigest(), 16) % ns == shard]
        out = REC / (f"e13diag-{shard}.jsonl" if reg else f"e13-strict-{shard}.jsonl")
        done = {json.loads(l)["id"] for l in open(out)} if out.exists() else set()
        J = [j for j in J if j["id"] not in done]
        J.sort(key=lambda j: -j["scale"])                                               # the long ones first
        print(len(J), "runs", flush=True); t0 = time.time()
        with mp.get_context("spawn").Pool(procs) as p:
            for i, r in enumerate(p.imap_unordered(work, [(j, data, mk) for j in J])):
                with open(out, "a") as f:
                    f.write(json.dumps(r, default=float) + "\n")
                print(f"{i + 1}/{len(J)} {time.time() - t0:.0f} s {r['id']} exact {r['exact']}", flush=True)                  # outcomes stay in the receipt
    if cmd == "table":
        R = [json.loads(l) for f in sorted(REC.glob("e13-[0-9]*.jsonl")) for l in open(f)]
        V = verdicts(R, marks())
        (REC / "e13.json").write_text(json.dumps(dict(runs=len(R), variants=V), indent=1) + "\n")
        for k, v in V.items():
            print(k, v)


if __name__ == "__main__":
    main()
