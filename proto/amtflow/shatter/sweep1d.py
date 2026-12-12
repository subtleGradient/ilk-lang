#!/usr/bin/env python3
"""Stage S1 of SHATTER-PREREG.md section 3: the 1D line probes, labelled `planted`. They give the scheduler priors; they kill and score
nothing.

    python shatter/sweep1d.py run PROCS SHARD NSHARDS [--data DIR]   runs its share of the jobs (deterministic split)
    python shatter/sweep1d.py confirm PROCS                          persisting variants again at 1200 shells and at c_q = 2
    python shatter/sweep1d.py table [GLOB]                           merges receipts/s1n-*.jsonl (or GLOB) -> receipts/s1.json and the report lines

Every run: amtstream (recipe + sha256, scalars, events, 16 profiles, full state at two times), and at its end a bit-for-bit re-run of
five turns (or a twentieth of what ran) from a stored state."""
import hashlib
import json
import math
import multiprocessing as mp
import os
import socket
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent.parent / "amtstream")]
from core1d import ALPHA0, Law, Run  # noqa: E402

REC = HERE / "receipts"
UPSTREAM = "02617fb"
SIZES = [0.01, 0.0745, 0.3, 1.0, 3.0, 10.0, 30.0, 137.04, 152.197, 300.0]          # 152.197: the planted wrong size (prereg section 3)
OFF = [0.0745, 137.04]
DEFAULT = Law().dict()


def variants():
    A = Law().dict(); B = dict(A, load="shear")
    axes = [("test", "cav"), ("test", "rate"), *[(("test", "tresca"), ("tresca_k", k)) for k in (0.5, 1.0, 2.0)], ("de", 0.5), ("de", 2.0),
            ("load", "P"), ("load", "shear"), ("load", "dh"), ("load", "vort"), *[("broken", b) for b in "YQNIK"], ("broken", "H14"),
            ("heal", 0.1), ("heal", 1.0), ("heal", 10.0), ("heal", -1.0), *[("tr", f) for f in (0.25, 0.5, 2.0, 4.0)], ("place", 1.0), ("tr", math.inf),
            ("mu", 0.5), ("mu", 2.0), ("press", "S"), ("press", "Q"), ("pc", 0.4), ("pc", 0.6), ("alpha", 1 / 100), ("alpha", 1 / 200)]
    out, seen = {"A": A, "B": B}, {json.dumps(A, sort_keys=True), json.dumps(B, sort_keys=True)}
    for name, base in (("A", A), ("B", B)):
        for ax in axes:
            v = dict(base)
            for a, x in (ax if ax and isinstance(ax[0], tuple) else [ax] if ax else []):
                v[a] = x
            key = json.dumps(v, sort_keys=True)
            if key in seen:
                continue
            seen.add(key)
            out[f"{name}." + "+".join(f"{a}={x}" for a, x in (ax if isinstance(ax[0], tuple) else [ax]))] = v
    return out


def knobs(v):
    """axes off his default value (SHATTER-PLAN section 3; the second of his two loads counts as off, conservatively)"""
    return sum(1 for a in ("press", "pc", "load", "test", "de", "broken", "heal", "tr", "place", "mu", "alpha") if v[a] != DEFAULT[a]) + (v["test"] == "tresca" and v["tresca_k"] != 1.0)


def jobs():
    J = []
    for vid, v in variants().items():
        for a in SIZES:
            J.append(dict(id=f"{vid}@{a}", variant=vid, law=v, a0=a, gf=1.0, N=600, cq=1.0))
        for a in OFF:
            for f in (0.5, 2.0):
                J.append(dict(id=f"{vid}@{a}x{f}", variant=vid, law=v, a0=a, gf=f, N=600, cq=1.0))
    ideal = {(v["press"], v["pc"], v["alpha"]) for v in variants().values()}
    for p, pc, al in sorted(ideal, key=str):
        for a in SIZES:
            J.append(dict(id=f"ideal[{p},{pc},{al:.5f}]@{a}", variant="ideal", law=dict(DEFAULT, press=p, pc=pc, alpha=al), a0=a, gf=1.0, N=600, cq=1.0, ideal=True))
    return J


def recipe(j):
    r = dict(kind="planted", stage="S1", solver="proto/amtflow/shatter/core1d.py", commit=os.environ.get("AMTFLOW_COMMIT"), upstream=UPSTREAM,
             prereg="SHATTER-PREREG.md e142224280f0c186", job={k: j[k] for k in ("id", "variant", "law", "a0", "gf", "N", "cq")}, ideal=bool(j.get("ideal")),
             numerics=dict(N=j["N"], n0=40 * j["N"] // 600, rout=1000.0, cfl=0.4, cq=j["cq"], cl=0.1, integrator="SSP-RK3 + split relaxation"),
             host=socket.gethostname().split(".")[0], precision="float64", device="cpu")
    r["sha256"] = hashlib.sha256(json.dumps(r, sort_keys=True, default=str).encode()).hexdigest()
    return r


def near(s, R):
    """swirl energy and angular impulse in cells inside R"""
    rc = np.sqrt((s.r[1:] ** 2 + s.r[:-1] ** 2) / 2); k = rc <= R
    X = np.log(s.r[1:] / s.r[:-1]) / (0.5 * np.diff(s.r ** 2))
    return float(0.5 * (s.m * s.l ** 2 * X)[k].sum()), float((s.m * s.l)[k].sum())


def make(j):
    L = Law(**{k: v for k, v in j["law"].items()}); L.cq = j["cq"]
    return Run(L, j["a0"], gamma_factor=j["gf"], N=j["N"], n0=40 * j["N"] // 600, rout=1000.0, mu_zero=bool(j.get("ideal")), strict=False)


def work(a):
    j, data = a
    import amtstream as ams
    t0 = time.time(); s = make(j); rc = recipe(j)
    T = 2 * math.pi * j["a0"] / s.uw                                                  # one turn
    sid = "s1-" + rc["sha256"][:16]
    import shutil
    shutil.rmtree(Path(data) / "streams" / sid, ignore_errors=True)                  # a recipe re-runs from scratch: it is deterministic
    w = ams.Writer(Path(data) / "streams", label=j["id"], run_id=sid, series="shatter-S1", synthetic=False, solver=rc["solver"], device="cpu",
                   t_units="t_r", units=dict(length="c t_r = r_e", speed="c", density="rho_0"), params=rc)
    E0n, J0n = near(s, 5 * j["a0"]); rows, snaps, dead = [], {}, None
    marks = [0.1 * i for i in range(1, 100)] + list(range(10, 301))                 # turns: finely at first
    prof_at = {round(x, 6) for x in list(np.geomspace(0.1, 300, 16))}
    def sample(tt):
        q = s.look(); e, Jn = near(s, 5 * j["a0"])
        q.update(turn=tt, E_near=e / E0n if E0n else 0.0, J_near=Jn / J0n if J0n else 0.0)
        rows.append(q); w.scalars({k: float(v) for k, v in q.items()}, t=s.t, step=s.steps)
    sample(0.0); snaps[0.0] = s.state()
    pi = 0
    for tt in marks:
        try:
            while s.t < tt * T - 1e-12 * T:
                s.step(t_end=tt * T)
                if s.r[0] < 1e-2 * j["a0"]:
                    break
        except (FloatingPointError, ValueError, ZeroDivisionError) as e:
            dead = "blow-up"; w.event("blow-up", dict(turn=tt, error=repr(e)[:200]), t=s.t, step=s.steps); break
        sample(tt); snaps[tt] = s.state()
        while pi < 16 and sorted(prof_at)[pi] <= tt + 1e-9:
            P = np.stack([np.sqrt((s.r[1:] ** 2 + s.r[:-1] ** 2) / 2), s.l / np.sqrt((s.r[1:] ** 2 + s.r[:-1] ** 2) / 2), s.m / (0.5 * np.diff(s.r ** 2)),
                          -s.law.alpha * s.law.mu * s.C[1, 1:], s.a2[1:], s.brk[1:].astype(float)])
            w.field("profile", P.astype(np.float32), t=s.t, step=s.steps, grid=ams.grid([P.shape[1]], axes=("shell",)), units="mixed", comp_shape=[6],
                    components=["r", "u_phi", "rho", "s_rphi", "alpha_s2", "broken"])
            pi += 1
        if s.r[0] < 1e-2 * j["a0"]:
            dead = "the cavity closed"; w.event("closed", dict(turn=tt), t=s.t, step=s.steps); break
        if not j.get("ideal") and rows[-1]["G"] < 0.5:
            dead = "spun down"; w.event("spun down", dict(turn=tt), t=s.t, step=s.steps); break
        if abs(rows[-1]["books"]) > 0.01:
            dead = "books"; w.event("books", dict(turn=tt, books=rows[-1]["books"]), t=s.t, step=s.steps); break
    # determinism: from a stored state, re-run to a later stored state, bit for bit
    keys = sorted(snaps); a_ = keys[len(keys) // 2]; b_ = next((k for k in keys if k >= a_ + 5), keys[-1])
    if b_ == a_ and len(keys) > 1:
        a_, b_ = keys[-2], keys[-1]
    s2 = make(j); s2.load(snaps[a_])
    try:
        for tt in [m for m in marks if a_ < m <= b_ + 1e-9]:                       # the same stops as the run made
            while s2.t < tt * T - 1e-12 * T:
                s2.step(t_end=tt * T)
        ref = snaps[b_]; st = s2.state()
        exact = all(np.array_equal(ref[k], st[k]) if isinstance(ref[k], np.ndarray) else ref[k] == st[k] for k in ref)
    except (FloatingPointError, ValueError, ZeroDivisionError):
        exact = False
    for k in (keys[len(keys) // 2], keys[-1]):
        S = snaps[k]
        flat = np.concatenate([S["r"], S["v"], S["m"], S["l"], S["C"].ravel(), np.maximum(S["last_broken"], -1e300)])
        w.field("state", flat, t=S["t"], step=S["steps"], grid=ams.grid([len(flat)], axes=("flat",)), enc="raw",
                units="mixed", comp_shape=[], attrs=dict(layout="r[N+1] v[N+1] m[N] l[N] C[4,N+1] last_broken[N+1]", N=len(S["m"]), turn=k, lost=S["lost"], lostq=S["lostq"], tout=S["tout"]))
    w.event("determinism", dict(from_turn=a_, to_turn=b_, exact=exact), t=s.t, step=s.steps)
    w.close("ok" if exact else "not reproducible", dead=dead)
    pick = lambda n: [r[n] for r in rows]  # noqa: E731
    return dict(j, recipe_sha=rc["sha256"], stream=sid, turn_s=T, dead=dead, exact=exact, wall_s=round(time.time() - t0, 1), steps=s.steps,
                turn=pick("turn"), G=pick("G"), E_near=pick("E_near"), J_near=pick("J_near"), r_broken=pick("r_broken"), a=pick("a"), books=pick("books"))


def halflife(turn, y):
    t, y = np.asarray(turn), np.abs(np.asarray(y))
    k = (t >= 100) & (t <= 300) & (y > 0)
    if k.sum() < 10:
        return None
    rate = -np.polyfit(t[k], np.log(y[k]), 1)[0]
    return math.inf if rate <= 0 else math.log(2) / rate


def classify(r, ideal=None):
    if r["dead"] in ("spun down", "the cavity closed"):
        return "dies"
    if r["dead"] == "books" or not r["exact"]:
        return "void"
    if r["dead"]:
        return "void"
    hl = {k: halflife(r["turn"], r[k]) for k in ("G", "E_near", "J_near")}
    if r["r_broken"][-1] > 0:
        hl["edge"] = halflife(r["turn"], r["r_broken"])
    ok = all(v is not None and v > 1e5 for v in hl.values())
    if not ok and ideal is not None:
        hi = {k: halflife(ideal["turn"], ideal[k]) for k in hl if k in ideal}
        ok = all(v is not None and (v > 1e5 or (hi.get(k) is not None and math.log(2) / v <= 2 * math.log(2) / max(hi[k], 1e-300))) for k, v in hl.items())
    return "persists" if ok else "slowly dying"


def main():
    if sys.argv[1] in ("run", "confirm") and "--regularized" not in sys.argv:
        # GATE (2026-12-12, Tom's no-fudge rule, proto/amtflow/AGENTS.md): S1 so far ran the regularized path; its receipts are diagnostic
        raise SystemExit("gated: strict S1 needs core1d strict=True with Law(cq=0, cl=0) and a dated amendment with fresh seeds; none exists. --regularized replays the historical path as a diagnostic only")
    cmd = sys.argv[1]; data = sys.argv[sys.argv.index("--data") + 1] if "--data" in sys.argv else os.path.expanduser("~/amtflow-data/shatter")
    REC.mkdir(exist_ok=True)
    if cmd in ("run", "confirm"):
        procs = int(sys.argv[2])
        if cmd == "run":
            shard, ns = int(sys.argv[3]), int(sys.argv[4])
            J = [j for j in jobs() if int(hashlib.sha256(j["id"].encode()).hexdigest(), 16) % ns == shard]
            out = REC / f"s1-{shard}.jsonl"
        else:
            T = json.loads((REC / "s1.json").read_text()); keep = {v for v, q in T["variants"].items() if q["persists_at"]}
            J = [dict(j, id=j["id"] + f".{tag}", **ch) for j in jobs() if j["variant"] in keep and j["gf"] == 1.0 for tag, ch in (("N1200", dict(N=1200)), ("cq2", dict(cq=2.0)))]
            out = REC / "s1-confirm.jsonl"
        done = {json.loads(l)["id"] for l in open(out)} if out.exists() else set()
        J = [j for j in J if j["id"] not in done]
        J.sort(key=lambda j: (j["a0"] != 0.0745, -j["a0"]))
        print(len(J), "jobs", flush=True); t0 = time.time()
        with mp.get_context("spawn").Pool(procs) as p:
            for i, r in enumerate(p.imap_unordered(work, [(j, data) for j in J])):
                with open(out, "a") as f:
                    f.write(json.dumps(r, default=float) + "\n")
                if i % 20 == 0:
                    print(f"{i + 1}/{len(J)} {time.time() - t0:.0f} s  {r['id']}  {r['dead'] or ''}  G {r['G'][-1]:.3f}  turns {r['turn'][-1]}  exact {r['exact']}", flush=True)
    if cmd == "table":
        R = {}
        for f in sorted(REC.glob(sys.argv[2] if len(sys.argv) > 2 else "s1n-*.jsonl")):          # native runs by default; "s1-[0-9]*.jsonl" for numba
            for l in open(f):
                q = json.loads(l); R[q["id"]] = q
        ideal = {(q["law"]["press"], q["law"]["pc"], round(q["law"]["alpha"], 6), q["a0"]): q for q in R.values() if q.get("ideal")}
        V = {}
        for q in R.values():
            if q.get("ideal"):
                continue
            c = classify(q, ideal.get((q["law"]["press"], q["law"]["pc"], round(q["law"]["alpha"], 6), q["a0"])))
            v = V.setdefault(q["variant"], dict(k=knobs(q["law"]), law=q["law"], at={}, off={}))
            (v["at"] if q["gf"] == 1.0 else v["off"])[f"{q['a0']}" if q["gf"] == 1.0 else f"{q['a0']}x{q['gf']}"] = c
        for vid, v in V.items():
            v["persists_at"] = [a for a in map(str, SIZES) if v["at"].get(a) == "persists"]
            ps = set(v["persists_at"])
            v["two_scales"] = "0.0745" in ps and "137.04" in ps
            # as frozen (SHATTER-PREREG section 3): persists at the size and DIES at both scanned neighbours ("does not persist" was used
            # until 2026-12-12, which also counted slowly dying neighbours; corrected after review, see SHATTER-S1.md)
            sel = lambda a: a in ps and all(v["at"].get(str(SIZES[i])) == "dies" for i in (SIZES.index(float(a)) - 1, SIZES.index(float(a)) + 1) if 0 <= i < len(SIZES))  # noqa: E731
            v["size_selects_137"], v["size_selects_planted"] = sel("137.04"), sel("152.197")
            v["gamma_selects"] = {a: (v["at"].get(a) == "persists" and v["off"].get(f"{a}x0.5") == "dies" and v["off"].get(f"{a}x2.0") == "dies") for a in map(str, OFF)}
        ideal_ok = {f"{k}": classify(q) for k, q in ideal.items()}
        out = dict(prereg="e142224280f0c186", runs=len(R), not_exact=[q["id"] for q in R.values() if not q["exact"]], ideal=ideal_ok, variants=V,
                   survivors=sorted(((vid, v["k"], v["persists_at"]) for vid, v in V.items() if v["persists_at"]), key=lambda x: (x[1], x[0])),
                   flags=dict(two_scales=sorted(vid for vid, v in V.items() if v["two_scales"]), size_137=sorted(vid for vid, v in V.items() if v["size_selects_137"]),
                              size_planted=sorted(vid for vid, v in V.items() if v["size_selects_planted"]), gamma=sorted(vid for vid, v in V.items() if any(v["gamma_selects"].values()))))
        (REC / "s1.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
        print("runs", len(R), "not exact", len(out["not_exact"]), "ideal classes", set(ideal_ok.values()))
        for vid, k, at in out["survivors"]:
            print(f"  {vid:34s} k={k}  persists at {at}")
        print("flags", {k: len(v) for k, v in out["flags"].items()}, out["flags"])


if __name__ == "__main__":
    main()
