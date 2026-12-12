#!/usr/bin/env python3
"""Rung 0b: every declared reading of CAVITY-PREREG.md section 3, its controls, and the classes of section 2.

Historical diagnostic only. Outputs: ~/amtflow-data/cavity-diagnostic/streams and receipts/diagnostic/.
    python cavity/rung0b.py --regularized run [PROCS] [REGEX]
    python cavity/rung0b.py --regularized long [PROCS]
    python cavity/rung0b.py --regularized table"""
from functools import partial
import json
import math
import multiprocessing as mp
import os
import re
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent.parent / "amtstream")]
from radial import *  # noqa: E402
from historical import HOLD, REPLAY as REC, replay_args
import amtstream as ams  # noqa: E402

DATA = Path("~/amtflow-data/cavity-diagnostic").expanduser()
L_N, RMAX_N = 8.1083, 0.7058652
HIS = {"K", "T", "I", "N"}
# name: (a0, G0 = r u_phi, hold, p_out, p_in, his)
CASES = {"hM_rc": (RC, RC, "spin", P_C, 0, False), "hM_rt": (RT, RC, "spin", P_C, 0, False), "hM-stream_rc": (RC, RC, "fixed", 0, 0, False)}
for n, a in (("rc", RC), ("rt", RT)):
    CASES |= {f"vs-spin_{n}": (a, a * VS, "spin", P_C, 0, True), f"vs-budget_{n}": (a, a * VS, "spin", VS ** 2 / 2, 0, False),
              f"vs-curv_{n}": (a, a * VS, "curv", P_HOLD, P_HOLD, n == "rc"), f"vs-stream_{n}": (a, a * VS, "fixed", 0, 0, True)}
EXT = {"line": None, "ring": L_N / (2 * math.pi), "trefoil": RMAX_N}


def swirl(G, R):
    return lambda r: G * np.ones_like(r) if R is None else G / (1 + (r / R) ** 4)


def jobs():
    J = []
    for c, (a, G, hold, po, pi, his) in CASES.items():
        for law in LAWS:
            for x, R in EXT.items():
                for N in (800, 1600):
                    J.append(dict(id=f"{c}.{law}.{x}.N{N}", kind="reading", case=c, law=law, ext=x, N=N, a=a, G=G, R=R, hold=hold, p_out=po, p_in=pi, his=his and law in HIS, face="mean"))
                if law in "TSQY" and x == "line":                                                 # laws whose stress depends on the face rule
                    J += [dict(J[-1], id=f"{c}.{law}.{x}.N{N}.{f}", face=f, kind="face", N=N) for f in ("min", "max") for N in (800, 1600)]
    base = dict(ext="line", R=None, his=False, face="mean", N=800, law="K", p_in=0)
    for n, a in (("rc", RC), ("rt", RT)):
        J += [dict(base, id=f"driven_{n}.{law}.line.N800", kind="driven", case=f"driven_{n}", law=law, a=a, G=a * VS, hold="fixed", p_out=0, wall="driven", u_wall=VS) for law in LAWS]
    C = lambda name, case, **k: J.append(dict(base, id=f"control-{name}.{case}", kind="control", case=case, **dict(zip(("a", "G", "hold", "p_out", "p_in"), CASES[case][:5])), **k))  # noqa: E731
    C("mu0", "hM_rc", mu=0.0); C("mu0", "vs-curv_rc", mu=0.0)
    for c in ("hM_rc", "vs-curv_rc", "vs-stream_rt"):
        C("solid", c, tr=1e9)
        C("ucm", c, convected="ucm")
    for f in (0.5, 2.0):
        for c, l in (("hM_rc", "Y"), ("hM_rc", "K"), ("vs-curv_rc", "K")):
            C(f"gamma{f}-{l}", c); J[-1]["G"] *= f; J[-1]["law"] = l
    C("nospin", "hM_rc"); J[-1]["G"] = 0.0
    C("nospin", "vs-spin_rt"); J[-1]["G"] = 0.0
    return J


def make(j):
    return Line(j["a"], swirl(j["G"], j["R"]), law=j["law"], hold=j["hold"], p_out=j["p_out"], p_in=j["p_in"], N=j["N"], n0=j["N"] // 4, face=j["face"], kind=j.get("convected", "alm"),
                wall=j.get("wall", "free"), u_wall=j.get("u_wall", 0.0), **{k: j[k] for k in ("mu", "tr") if k in j})


def work(a, *, regularized=False):
    if regularized is not True:
        raise PermissionError(HOLD)
    j, T, every, stream = a
    t0 = time.time(); s = make(j); rows = []; w = None
    if stream:
        import shutil
        shutil.rmtree(DATA / "streams" / j["id"], ignore_errors=True)
        w = ams.Writer(DATA / "streams", label=j["id"], run_id=j["id"], series="cavity-rung0b-diagnostic", synthetic=False, solver="proto/amtflow/cavity/radial.py", device="cpu", t_units="fm/c",
                       units=dict(length="fm", speed="c", density="1 (rho_tau)"), params=dict(j, tau0_fm_c=TAU0, prereg="CAVITY-PREREG.md", t_end_tau0=T, smoke_only=True),
                       extra=dict(shells="a shell keeps its area from the wall m = (r^2 - a^2)/2; wall radius is scalar a"))
    def on(s):
        v = s.look(); v["tau"] = s.t / TAU0; rows.append(v)
        if w:
            w.scalars({k: float(x) for k, x in v.items()}, t=s.t, step=s.steps)
            w.field("shells", s.profile().astype(np.float32), t=s.t, step=s.steps, grid=ams.grid([256], axes=("shell",)), units="mixed", comp_shape=[7],
                    components=["r", "u_phi", "s_rphi", "s_rr", "s_phiphi", "alpha_s", "m"])
    s.dead = None
    s.run(T * TAU0, every * TAU0, on, max_steps=1_500_000 if T <= 100 else 20_000_000)
    if w:
        w.close("ok" if not s.dead else s.dead)
    G0 = rows[0]["L_wall"] or 1.0
    k = lambda n: [round(float(v[n]), 9) for v in rows]  # noqa: E731
    return dict(j, scope="regularized diagnostic", dead=s.dead, steps=s.steps, wall_s=round(time.time() - t0, 1), T=T, commit=os.environ.get("AMTFLOW_COMMIT"), tau=k("tau"), G=[v["L_wall"] / G0 for v in rows], radius=k("a"), r_yield=k("r_yield"), J=k("J"),
                **({"torque": k("torque"), "work": k("work")} if j["kind"] == "driven" else {}),
                books=abs((sum(v for q, v in rows[-1].items() if q[:2] == "E_") + rows[-1]["lost"] + rows[-1]["out"] - rows[-1]["work"]) / s.E0 - 1) if s.E0 else None)


def half(tau, G):
    """first time after which |G| < 0.5 for at least 5 tau0; None if never"""
    g, t = np.abs(np.array(G)), np.array(tau)
    for i in range(len(t)):
        if g[i] < 0.5 and (g[(t >= t[i]) & (t <= t[i] + 5)] < 0.5).all() and (t[-1] >= t[i] + 5 or i == len(t) - 1):
            return float(t[i])
    return None


def classify(r, long=None, *, regularized=False):
    """Historical labels for replay comparisons only, including the 1% radius stop."""
    if regularized is not True:
        raise PermissionError(HOLD)
    h, at = half(r["tau"], r["G"]), lambda x: r["G"][int(np.argmin(abs(np.array(r["tau"]) - x)))]
    if r["dead"] and "closed" in r["dead"]:
        return "fails", h if h is not None else r["tau"][-1], "cavity closes"
    if r["dead"]:
        return "unfinished", h, r["dead"]
    if h is not None and h < 20:
        return "fails", h, "spins down"
    rad = np.mean([a for a, t in zip(r["radius"], r["tau"]) if t >= 90]) / r["radius"][0]
    ok = at(100) >= 0.9 and abs(rad - 1) <= 0.05
    g1000 = None if not long else long["G"][int(np.argmin(abs(np.array(long["tau"]) - 1000)))]
    if h is None and long:
        h = half(long["tau"], long["G"])
    if ok and g1000 is not None and g1000 >= 0.5:
        return "persists", h, ""
    return "slowly dying", h, "" if ok else f"G(100) {at(100):.3f}, radius x{rad:.3f}"


def save(rows, name):
    REC.mkdir(parents=True, exist_ok=True)
    with open(REC / name, "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")


def load(name, root=REC):
    path = root / name
    if not path.exists():
        return {}
    with path.open() as f:
        return {r["id"]: r for r in map(json.loads, f)}


if __name__ == "__main__":
    args = replay_args()
    cmd, procs = args[0], int(args[1]) if len(args) > 1 else 4
    if cmd == "run":
        J = [j for j in jobs() if len(args) < 3 or re.search(args[2], j["id"])]
        A = [(j, 100, 0.25, j["N"] == 1600 and j["kind"] == "reading" or j["kind"] in ("driven", "control")) for j in J]
        old = [r for r in load("part-run.jsonl").values() if r["dead"] != "blow-up"]
        A = [a for a in A if a[0]["id"] not in {r["id"] for r in old}]
        print(len(A), "runs,", len(old), "kept", flush=True)
    elif cmd == "long":
        R = load("0b-runs.jsonl")
        A = [({k: v for k, v in r.items() if k in ("id", "kind", "case", "law", "ext", "N", "a", "G", "R", "hold", "p_out", "p_in", "his", "face", "mu", "tr", "convected", "wall", "u_wall")}, 2000, 5.0, False)
             for r in R.values() if r["kind"] in ("reading", "face") and r["N"] == 800 and not r["dead"] and r["G"][-1] >= 0.5]
        G = {j["id"]: j["G"] for j in jobs()}                                        # the series overwrote the start value under the same key
        for a in A:
            a[0]["G"] = G[a[0]["id"]]
        print(len(A), "continued", flush=True)
    if cmd in ("run", "long"):
        out, t0 = (list(old) if cmd == "run" else []), time.time()
        with mp.get_context("spawn").Pool(procs) as p:
            for i, r in enumerate(p.imap_unordered(partial(work, regularized=True), sorted(A, key=lambda a: (a[0]["N"], a[0]["law"] in "SQI")))):
                out.append(r)
                with open(REC / ("part-" + cmd + ".jsonl"), "a" if i or cmd == "run" else "w") as f:
                    f.write(json.dumps(r) + "\n")
                if i % 10 == 0 or cmd == "long":
                    print(f"{i + 1}/{len(A)} {time.time() - t0:.0f} s  {r['id']}  G(end) {r['G'][-1]:.3f}  a x{r['radius'][-1] / r['radius'][0]:.3f}  {r['dead'] or ''}", flush=True)
        save(out, "0b-runs.jsonl" if cmd == "run" else "0b-long.jsonl")
    if cmd == "table":
        replay_class = partial(classify, regularized=True)
        R, Lg, T = load("0b-runs.jsonl"), load("0b-long.jsonl"), []
        for i, r in R.items():
            if r["kind"] == "reading" and r["N"] == 1600:
                q = R[i.replace("N1600", "N800")]; cl = replay_class(r, Lg.get(q["id"])); c8 = replay_class(q, Lg.get(q["id"]))
                fs = {f: replay_class(R[f"{i}.{f}"], Lg.get(f"{q['id']}.{f}"))[0] for f in ("min", "max") if f"{i}.{f}" in R}
                note = cl[2]
                if c8[0] != cl[0] or (not r["dead"] and not q["dead"] and abs(r["G"][-1] - q["G"][-1]) > 0.02):
                    note += f" UNRESOLVED (800 shells: {c8[0]}, G {q['G'][-1]:.3f})"
                if any(v != cl[0] for v in fs.values()):
                    note += f" RULE-DEPENDENT {fs}"
                T.append(dict(case=r["case"], law=r["law"], ext=r["ext"], his=r["his"], cls=cl[0], half_tau0=cl[1], G100=r["G"][-1], radius=r["radius"][-1] / r["radius"][0], note=note.strip()))
        ctl = [{k: r.get(k) for k in ("id", "dead", "books")} | dict(half_tau0=half(r["tau"], r["G"]), G100=r["G"][-1], Gdev=max(abs(g - 1) for g in r["G"]), radius=r["radius"][-1] / r["radius"][0], t_end=r["tau"][-1]) for r in R.values() if r["kind"] == "control"]
        drv = [dict(id=r["id"], torque_end=r["torque"][-1], power_MeV_per_fm_per_tau0=r["torque"][-1] * VS / r["a"] * RHO * TAU0, work_100tau0_MeV_per_fm=r["work"][-1] * RHO,
                    tau0_to_spend_rest_energy=next((t for t, w in zip(r["tau"], r["work"]) if w * RHO * L_N >= M_N), None)) for r in R.values() if r["kind"] == "driven"]
        (REC / "rung0b.json").write_text(json.dumps(dict(scope="regularized diagnostic", readings=T, controls=ctl, driven=drv), indent=1) + "\n")
        from collections import Counter
        print(Counter((t["cls"], "HIS-only" if t["his"] else "") for t in T))
        for c in CASES:
            print(f"{c:14s}", *[f"{law}:" + "/".join(f"{t['cls'][:4]}{'' if t['half_tau0'] is None else format(t['half_tau0'], '.1f')}{'*' if 'UNRES' in t['note'] else ''}{'!' if 'RULE' in t['note'] else ''}" for t in T if t["case"] == c and t["law"] == law) for law in LAWS], sep="  ")
        for t in T:
            if t["cls"] != "fails" or "UNRES" in t["note"] or "RULE" in t["note"]:
                print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in t.items()})
        for q in ctl + drv:
            print({k: (float(f"{v:.4g}") if isinstance(v, float) else v) for k, v in q.items()})
