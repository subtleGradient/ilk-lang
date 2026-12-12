#!/usr/bin/env python3
"""Stage S1 through the native column crun (proto/amtline.ilk), with everything sweep1d.work() records: the recipe and its sha256,
scalars at every mark, the event log, 16 profiles, the full state at two times, and a bit-for-bit re-run from a stored state.
sweep1d.py (numba) stays the oracle; this file only changes who does the arithmetic, and says so in each run's provenance.

    python shatter/s1native.py run PROCS SHARD NSHARDS [--data DIR]     its share of sweep1d.jobs(), longest first, chunks of one mode set
    python shatter/s1native.py compare                                   classes of the native runs against the numba runs that exist

Results go to receipts/s1n-SHARD.jsonl in sweep1d's format (so sweep1d.classify and `table` read them), streams to DIR/streams/s1n-<sha>."""
import hashlib
import json
import math
import multiprocessing as mp
import os
import shutil
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PROTO = HERE.parent.parent
sys.path[:0] = [str(HERE), str(PROTO / "amtline"), str(PROTO / "amtstream")]
import sweep1d as SW  # noqa: E402

MARKS = [0.1 * i for i in range(1, 100)] + list(range(10, 301))
PROF = sorted({round(x, 6) for x in np.geomspace(0.1, 300, 16)})
PRIM = ["t", "a", "G", "u_wall", "rho_wall", "r_broken", "n_broken", "voids_inside", "J", "books", "lost", "lostq", "E_radial", "E_swirl", "E_internal",
        "E_elastic", "E_outer", "E_total", "E_near", "J_near"]
DEAD = [None, "blow-up", "the cavity closed", "spun down", "books", "step limit"]
PRESS, LOAD, TEST, BROKEN = ("K", "S", "Q"), ("P", "shear", "dh", "vort"), ("state", "cav", "rate", "tresca", "never"), ("Y", "T", "Q", "N", "I", "H14", "K")


def segments():
    """the marks cut where a profile is due: a profile is taken at the first mark at or past each profile time"""
    cut, out, cur = [next(m for m in MARKS if m >= p - 1e-9) for p in PROF], [], []
    for m in MARKS:
        cur.append(m)
        if m in cut:
            out.append(cur); cur = []
    return out + ([cur] if cur else [])


def unpack(v, N):
    o = 16
    def take(n):
        nonlocal o
        a = v[o:o + n]; o += n; return a
    r, vv, last, C0, C1, C2, C3 = (take(N + 1) for _ in range(7))
    l, m = take(N), take(N)
    return dict(t=v[0], steps=v[1], r=r, v=vv, last=last, C=np.stack([C0, C1, C2, C3]), l=l, m=m, dead=v[13], nrec=v[14])


def chunk_work(a):
    jobs, data = a
    import lines
    import core1d as C
    import platform
    tier = json.loads((lines.SCRATCH / "binding.json").read_text()).get("crun")
    cells = json.loads((lines.PROTO / "ledger.json").read_text())["cells"]
    ev = cells.get(f"amtline:crun/{tier}@{platform.system().lower()}-{platform.machine().replace('aarch64', 'arm64')}", {}).get("status", "unchecked")
    prov = dict(tier=tier, lib=lines.library_sha(), evidence=ev, oracle="shatter/core1d.py (numba)", commit=os.environ.get("AMTFLOW_COMMIT"))
    t0 = time.time(); N = jobs[0]["N"]; B = len(jobs)
    L0 = jobs[0]["law"]
    modes = (PRESS.index(L0["press"]), LOAD.index(L0["load"]), TEST.index(L0["test"]), BROKEN.index(L0["broken"]), int(bool(jobs[0].get("ideal"))))
    AXN = ("de", "tresca_k", "heal", "tr", "place", "mu")
    pcv = np.array([j["law"]["pc"] for j in jobs], np.float64)
    law = np.array([[j["law"][k] for k in AXN] + [j["cq"]] for j in jobs], np.float64)
    alp = np.array([j["law"]["alpha"] for j in jobs], np.float64); clv = np.array([j["law"]["cl"] for j in jobs], np.float64)
    geo = np.array([[j["a0"], j["gf"]] for j in jobs], np.float64); ro = np.full(B, 1000.0)
    uw = np.array([C.wall_speed(j["law"]["press"], j["law"]["pc"]) for j in jobs]); T = 2 * math.pi * geo[:, 0] / uw
    rows = [[] for _ in jobs]; dead = [None] * B; states = [dict() for _ in jobs]; steps = [0] * B
    st, t_now = None, np.zeros(B)
    for k, seg in enumerate(segments()):
        tm = np.concatenate([t_now[:, None], np.array(seg)[None, :] * T[:, None]], 1)
        rec, st = lines.call_crun((pcv, law.ravel(), alp, clv, geo.ravel(), ro, tm.ravel()), B, N, 40 * N // 600, len(seg) + 1, modes, 10 ** 9, state=st, regularized=True)
        for b in range(B):
            if dead[b] is not None:
                continue
            n = int(rec[b, len(seg) + 1, 2])
            start = 0 if k == 0 else 1                                      # a continuation's first record is where it resumed
            for r in range(start, n):
                rows[b].append(dict(zip(PRIM, rec[b, r, :20].tolist()), turn=([0.0] + seg)[r] if r else (0.0 if k == 0 else rows[b][-1]["turn"])))
            steps[b] = int(rec[b, len(seg) + 1, 0])
            code = int(rec[b, len(seg) + 1, 1])
            if code:
                dead[b] = DEAD[code]
            else:
                states[b][seg[-1]] = st[b].copy()
        t_now = np.array([st[b, 0] for b in range(B)])
        if all(d is not None for d in dead):
            break
    # determinism: re-run, from a stored state, to the next stored state, and compare the bits
    exact = [True] * B
    for b in range(B):
        ks = sorted(states[b])
        if len(ks) < 2:
            continue
        i = len(ks) // 2 - 1
        ka, kb = ks[i], ks[i + 1]
        seg = [m for m in MARKS if ka < m <= kb + 1e-9]
        tm = np.concatenate([[states[b][ka][0]], np.array(seg) * T[b]])[None]
        sl = slice(b, b + 1)
        _, s2 = lines.call_crun((pcv[sl], law[sl].ravel(), alp[sl], clv[sl], geo[sl].ravel(), ro[sl], tm.ravel()), 1, N, 40 * N // 600, len(seg) + 1, modes, 10 ** 9, state=states[b][ka][None], regularized=True)
        exact[b] = bool(np.array_equal(s2[0].view(np.int64), states[b][kb].view(np.int64)))
    out = []
    import amtstream as ams
    for b, j in enumerate(jobs):
        rc = SW.recipe(j); rc["solver_tier"] = prov
        sid = "s1n-" + rc["sha256"][:16]
        shutil.rmtree(Path(data) / "streams" / sid, ignore_errors=True)
        w = ams.Writer(Path(data) / "streams", label=j["id"], run_id=sid, series="shatter-S1", synthetic=False, solver="proto/amtline.ilk crun", device="cpu",
                       t_units="t_r", units=dict(length="c t_r = r_e", speed="c", density="rho_0"), params=rc)
        for q in rows[b]:
            w.scalars({k: float(v) for k, v in q.items()}, t=q["t"], step=0)
        Lw = j["law"]
        for kk in sorted(states[b]):
            S = unpack(states[b][kk], N)
            rc_ = np.sqrt((S["r"][1:] ** 2 + S["r"][:-1] ** 2) / 2)
            a2, now = C.faces_state(S["r"], S["v"], S["l"], S["C"], S["m"], C.PRESS[Lw["press"]], Lw["pc"], C.LOAD[Lw["load"]], C.TEST[Lw["test"]], Lw["de"], Lw["tresca_k"], Lw["alpha"], Lw["tr"])
            P = np.stack([rc_, S["l"] / rc_, S["m"] / (0.5 * np.diff(S["r"] ** 2)), -Lw["alpha"] * Lw["mu"] * S["C"][1, 1:], a2[1:], now[1:].astype(float)])
            w.field("profile", P.astype(np.float32), t=float(S["t"]), step=int(S["steps"]), grid=ams.grid([P.shape[1]], axes=("shell",)), units="mixed", comp_shape=[6],
                    components=["r", "u_phi", "rho", "s_rphi", "alpha_s2", "broken_now"])
        ks = sorted(states[b])
        for kk in (ks[len(ks) // 2 - 1], ks[-1]) if len(ks) >= 2 else ks:
            w.field("state", states[b][kk], t=float(states[b][kk][0]), step=int(states[b][kk][1]), grid=ams.grid([len(states[b][kk])], axes=("flat",)), enc="raw", units="mixed",
                    comp_shape=[], attrs=dict(layout="crun state: 16 header, r v last C0 C1 C2 C3 [N+1], l m [N]", N=N, turn=kk))
        if dead[b]:
            w.event(dead[b], dict(turn=rows[b][-1]["turn"]), t=rows[b][-1]["t"], step=steps[b])
        w.event("determinism", dict(exact=exact[b], tier=prov["tier"]), t=rows[b][-1]["t"], step=steps[b])
        w.close("ok" if exact[b] else "not reproducible", dead=dead[b])
        pick = lambda n: [q[n] for q in rows[b]]  # noqa: E731
        out.append(dict(j, recipe_sha=rc["sha256"], stream=sid, turn_s=float(T[b]), dead=dead[b], exact=exact[b], wall_s=round((time.time() - t0) / B, 2), steps=steps[b],
                        turn=pick("turn"), G=pick("G"), E_near=pick("E_near"), J_near=pick("J_near"), r_broken=pick("r_broken"), a=pick("a"), books=pick("books"), **prov))
    return out


def main():
    if sys.argv[1] in ("run", "confirm") and "--regularized" not in sys.argv:
        # GATE (2026-12-12, Tom's no-fudge rule, proto/amtflow/AGENTS.md): S1 so far ran the regularized path; its receipts are diagnostic
        raise SystemExit("gated: the native crun has no strict path (artificial viscosity, floors); strict S1 also needs a dated amendment. --regularized replays the historical path as a diagnostic only")
    cmd = sys.argv[1]; data = sys.argv[sys.argv.index("--data") + 1] if "--data" in sys.argv else os.path.expanduser("~/amtflow-data/shatter")
    REC = SW.REC; REC.mkdir(exist_ok=True)
    if cmd == "run":
        procs, shard, ns = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        J = [j for j in SW.jobs() if int(hashlib.sha256(j["id"].encode()).hexdigest(), 16) % ns == shard]
        out = REC / f"s1n-{shard}.jsonl"
        done = {json.loads(l)["id"] for l in open(out)} if out.exists() else set()
        J = [j for j in J if j["id"] not in done]
        prior = {}                                                                      # longest first: numba runs that exist tell how far each got
        for f in REC.glob("s1-[0-9]*.jsonl"):
            for l in open(f):
                q = json.loads(l); prior[q["id"]] = q["steps"]
        groups = {}
        for j in J:
            L = j["law"]; groups.setdefault((L["press"], L["load"], L["test"], L["broken"], bool(j.get("ideal"))), []).append(j)
        chunks = []
        for g in groups.values():
            g.sort(key=lambda j: -prior.get(j["id"], 1e7 if j["variant"].startswith("B") or j.get("ideal") else 1e6))
            chunks += [g[i:i + 8] for i in range(0, len(g), 8)]
        chunks.sort(key=lambda c: -sum(prior.get(j["id"], 1e7 if j["variant"].startswith("B") or j.get("ideal") else 1e6) for j in c))
        print(len(J), "jobs in", len(chunks), "chunks", flush=True); t0 = time.time(); n = 0
        with mp.get_context("spawn").Pool(procs) as p:
            for res in p.imap_unordered(chunk_work, [(c, data) for c in chunks]):
                with open(out, "a") as f:
                    for r in res:
                        f.write(json.dumps(r, default=float) + "\n")
                n += len(res)
                print(f"{n}/{len(J)} {time.time() - t0:.0f} s  last: {res[-1]['id']} {res[-1]['dead'] or ''} exact {all(r['exact'] for r in res)} tier {res[-1]['tier']}", flush=True)
    if cmd == "confirm":                                                                    # SHATTER-PREREG section 3: persisting variants at 1200 shells and at c_q = 2
        procs = int(sys.argv[2])
        T_ = json.loads((REC / "s1.json").read_text()); keep = {v for v, q in T_["variants"].items() if q["persists_at"]}
        J = [dict(j, id=j["id"] + f".{tag}", **ch) for j in SW.jobs() if j["variant"] in keep for tag, ch in (("N1200", dict(N=1200)), ("cq2", dict(cq=2.0)))]
        out = REC / "s1n-confirm.jsonl"
        done = {json.loads(l)["id"] for l in open(out)} if out.exists() else set()
        J = [j for j in J if j["id"] not in done]
        groups = {}
        for j in J:
            L = j["law"]; groups.setdefault((L["press"], L["load"], L["test"], L["broken"], bool(j.get("ideal")), j["N"]), []).append(j)
        chunks = [g[i:i + 8] for g in groups.values() for i in range(0, len(g), 8)]
        chunks.sort(key=lambda c: -c[0]["N"])
        print(len(J), "jobs in", len(chunks), "chunks", flush=True); t0 = time.time(); n = 0
        with mp.get_context("spawn").Pool(procs) as p:
            for res in p.imap_unordered(chunk_work, [(c, data) for c in chunks]):
                with open(out, "a") as f:
                    for r in res:
                        f.write(json.dumps(r, default=float) + "\n")
                n += len(res); print(f"{n}/{len(J)} {time.time() - t0:.0f} s", flush=True)
    if cmd == "compare":
        nat, num = {}, {}
        for f in REC.glob("s1n-*.jsonl"):
            for l in open(f):
                q = json.loads(l); nat[q["id"]] = q
        for f in REC.glob("s1-[0-9]*.jsonl"):
            for l in open(f):
                q = json.loads(l); num[q["id"]] = q
        both = sorted(set(nat) & set(num)); same = [i for i in both if SW.classify(nat[i]) == SW.classify(num[i])]
        print(f"{len(both)} runs in both: same class {len(same)}; differ:")
        for i in both:
            if i not in same:
                print("  ", i, "native", SW.classify(nat[i]), "numba", SW.classify(num[i]), "G", round(nat[i]["G"][-1], 4), round(num[i]["G"][-1], 4), "turns", nat[i]["turn"][-1], num[i]["turn"][-1])


if __name__ == "__main__":
    main()
