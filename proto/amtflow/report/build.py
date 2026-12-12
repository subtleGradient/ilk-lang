#!/usr/bin/env python3
"""Assemble the report's data products from whatever runs exist, REAL where they satisfy the schema and PREREG,
the SYNTHETIC fallback (report/fallback/) elsewhere. Never a silent mix: every row and figure array carries
`synthetic` and the run ids it came from; tables and figures state synthetic_fraction; a verdict computed from any
synthetic input reads "SYNTHETIC, no verdict".

Two steps, so heavy stream data never leaves its host:
  summarize  on each host (tosh, cake), light: one summary per run (run.json, diag series, distributions at their
             cadence, events, schema problems) into a folder of <run>.json.gz
               python3 proto/amtflow/report/build.py summarize ~/amtflow-data/streams --out ~/amtflow-data/summaries
  assemble   anywhere (gold is fine), from the summary folders (rsync them over first):
               python3 proto/amtflow/report/build.py assemble SUMMARY_DIR... [--out proto/amtflow/report]
Writes report/index.json, tables/*.json, figdata/*, verdicts.json, verdicts.md and build.json (what came from where).
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import math
import os
import socket
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent.parent / "amtstream"))
import amtstream as ams  # noqa: E402
import products as P  # noqa: E402
import schema as S  # noqa: E402
import verdicts as V  # noqa: E402

DIST_CADENCE = 0.5


# ------------------------------------------------------------------------------------------------- summarize

def _tau(r, meta):
    """record time in tau0 (streams are written in fm/c, REPORT-SHAPE §3)."""
    if r.t is None:
        return None
    tu = (r.meta.get("t_units") or meta.get("t_units") or "fm/c").lower()
    return float(r.t) if "tau0" in tu else float(r.t) / S.TAU0


def check_run(meta: dict, names: dict, diag_keys: set) -> list:
    """Schema problems of one run against REPORT-SHAPE §2-§3 (empty = usable). Grid sizes of fields are not checked
    (the fallback writes them reduced; real runs state theirs)."""
    probs = []
    prm = meta.get("params", {})
    missing = [k for k in S.RUN_PARAMS if k not in prm]
    if missing:
        probs.append(f"run.json params missing {missing}")
    if prm.get("prereg_sha256") != S.PREREG_SHA256:
        probs.append("prereg_sha256 is not the frozen PREREG")
    if not S.parse_run_id(meta.get("run", "")):
        probs.append(f"run id {meta.get('run')} does not follow <ic>.<level>.<reading>.<amp>.N<grid>.s<seed>[.<variant>]")
    tier = prm.get("tier", "sweep")
    for name, spec in S.records_for(tier).items():
        if name == "event":
            continue
        if (spec["kind"], name) not in names:
            probs.append(f"record {spec['kind']}/{name} missing for tier {tier}")
    lost = [k for k in S.DIAG if k not in diag_keys]
    if lost:
        probs.append(f"diag keys missing {lost}")
    return probs


def summarize(run_dir: Path) -> dict:
    run = ams.open_run(run_dir)
    meta = run.meta
    rec = run.dir / "records.jsonl"
    rows = run.records("scalars", "diag")
    keys = sorted({k for r in rows for k in r.meta["values"]})
    nn = lambda v: math.nan if v is None else ams.num(v)  # noqa: E731  (a solver may write null for "not measured")
    diag = {"t": [_tau(r, meta) for r in rows], **{k: [nn(r.meta["values"].get(k)) for r in rows] for k in keys}}
    # Only recognized strict versions attest to unclipped alpha_s^2.
    # Its clipped diagnostics are not data: they read NaN here, whatever the run's other columns say
    ident = meta.get("params", {}).get("solver_identity") or "legacy-floors"
    if ident not in ("strict-1", "strict-2"):
        for k in ("as_min", "as_min_M2a", "Vcav", "Vcav_M2a", "V_floor"):
            if k in diag:
                diag[k] = [math.nan] * len(diag[k])
    synthetic = bool(meta.get("synthetic")) or any(r.meta.get("synthetic") for r in run.records())
    dist = {}
    for name in ("hist_w", "hist_s", "hist_qr"):
        dist[name] = [{"t": _tau(r, meta), "counts": r.array("counts").tolist()} for r in run.records("hist", name)]
    dist["sh_w2"] = [{"t": _tau(r, meta), "P": r.array().tolist()} for r in run.records("field", "sh_w2")]
    dist["spec_E"] = [{"t": _tau(r, meta), "E": [nn(r.meta["values"][k]) for k in sorted(r.meta["values"])]}
                      for r in run.records("scalars", "spec_E")]
    events = [{"name": e["name"], "t": None if e.get("t") is None else float(ams.num(e["t"])) / S.TAU0, "data": e.get("data")}
              for e in run.events()]
    end = run.end
    status = "running"
    if end is not None:
        result = str(end["data"].get("status", ""))
        status = "done" if result == "ok" and not any(e["name"] == "abort" for e in events) else "aborted"
        if result.startswith("unresolved"):
            status = "unresolved"
    excluded = any(e["name"] == "tripwire" and isinstance(e.get("data"), dict) and e["data"].get("pass") is False for e in events)
    # M3e at A1 is a stress test outside his compliance law: void if det C < 0.99 on more than 0.1 % of the volume at any time
    probs_extra = []
    if (S.parse_run_id(meta.get("run", "")) or {}).get("level") == "M3e" and (S.parse_run_id(meta["run"]) or {}).get("amp") == "A1":
        vol = float(meta.get("params", {}).get("box_fm", 4.0)) ** 3
        vb = diag.get("V_det_below_1", [])
        if not vb or not all(math.isfinite(x) for x in vb) or not (0 < vol < math.inf):
            probs_extra.append("void: missing det C volume check for A1")
        elif max(vb) / vol > 1e-3:
            probs_extra.append(f"void: det C < 0.99 on {100 * max(vb) / vol:.2g} % of the volume (limit 0.1 %); A1 is outside his compliance law")
    return {"run": meta["run"], "host": socket.gethostname(), "path": str(run.dir.resolve()),
            "bytes": sum(f.stat().st_size for f in run.dir.rglob("*") if f.is_file()),
            "sha256_of_records_jsonl": hashlib.sha256(rec.read_bytes()).hexdigest(), "synthetic": synthetic,
            "status": "excluded" if excluded else status, "meta": meta, "diag": diag, "dist": dist, "events": events,
            "names": sorted(f"{k}/{n}" for k, n in run.names()), "problems": check_run(meta, run.names(), set(keys)) + run.problems + probs_extra,
            "wall_s": run.records()[-1].meta.get("wall") if run.records() else None}


def summarize_root(root: Path, out: Path):
    out.mkdir(parents=True, exist_ok=True)
    n = 0
    for d in sorted(Path(root).iterdir()) if Path(root).is_dir() else []:
        if not (d / "run.json").is_file():
            continue
        try:
            s = summarize(d)
        except Exception as e:  # noqa: BLE001  (a run still arriving by rsync, or torn: skipped this cycle)
            print(f"summarize {d.name}: skipped ({type(e).__name__}: {e})"[:300])
            continue
        (out / f"{s['run']}.json.gz").write_bytes(gzip.compress(json.dumps(P._clean(s)).encode(), 6))
        n += 1
    print(f"{n} summaries in {out}")


def load_summaries(dirs):
    out = []
    for d in dirs:
        for f in sorted(Path(d).glob("*.json.gz")):
            s = json.loads(gzip.decompress(f.read_bytes()))
            # JSON has no NaN: _clean wrote it as null. Series come back as floats with NaN
            s["diag"] = {k: [math.nan if x is None else x for x in v] for k, v in s["diag"].items()}
            out.append(s)
    return out


# ------------------------------------------------------------------------------------------------- pooling real runs

class Pool:
    """Usable REAL runs (no synthetic record, no schema problem, not excluded), by stratum, ic, grid, control."""

    def __init__(self, summaries):
        self.all = summaries
        acc = (os.environ.get("AMTFLOW_ACCEPT_COMMITS") or "").split()
        for s in summaries:                        # one solver version per comparison: the deployed one (loop deploy)
            cm = str(s["meta"].get("provenance", {}).get("git_commit") or "")
            if acc and not any(cm.startswith(x) or x.startswith(cm) for x in acc if cm):
                s["problems"] = s["problems"] + [f"made by commit {cm or '?'}, not the deployed solver"]
            if s["meta"].get("params", {}).get("smoke_only"):
                s["problems"] = s["problems"] + ["smoke_only"]
            ident = s["meta"].get("params", {}).get("solver_identity") or "legacy-floors"
            lvl = (S.parse_run_id(s["run"]) or {}).get("level", "")
            params = s["meta"].get("params", {})
            if ident not in ("legacy-floors", "strict-1", "strict-2"):
                s["problems"] = s["problems"] + [f"unknown solver identity: {ident}"]
            if lvl.startswith(("M2", "M3")) and lvl != "M3e":
                s["problems"] = s["problems"] + [f"{ident}: throttle campaign held pending a fresh freeze (STRICT-CROSS)"]
            if lvl == "M3e" and (ident != "strict-2" or [
                    t.get("prov") for t in params.get("amt_terms") or []
                    if isinstance(t, dict) and t.get("term") == "numerics: point formulas"] != ["eager"]):
                s["problems"] = s["problems"] + ["M3e requires checked root stages and eager provenance (STRICT-CROSS)"]
            if ident == "strict-2" and params.get("solver_backend") != "cpu":
                s["problems"] = s["problems"] + ["strict-2: only CPU admitted; accelerator parity is diagnostic (STRICT-CROSS)"]
            if s["status"] == "done":
                diag = s.get("diag", {})
                t = np.asarray(diag.get("t", []), float)
                if not len(t) or not np.isfinite(t).all() or not (np.diff(t) > 0).all() or any(
                        len(diag.get(k, [])) != len(t) or not np.isfinite(diag[k]).all() for k in ("ncomp", "adet", "wmax")):
                    s["problems"] = s["problems"] + ["incomplete lifetime observations"]
            if s["status"] == "unresolved" or any(e["name"] == "unresolved" for e in s.get("events", [])):
                s["problems"] = s["problems"] + ["unresolved: the model is singular here; not a result (see its receipt)"]
        # a stream without its end record (running, or stopped part-way: incomplete) is never read as finished
        self.real = [s for s in summaries if not s["synthetic"] and not s["problems"] and s["status"] == "done"]
        self.rejected = {s["run"]: (["synthetic"] if s["synthetic"] else []) + s["problems"] + ([s["status"]] if s["status"] != "done" else [])
                         for s in summaries if s not in self.real}
        self.by = defaultdict(list)
        for s in self.real:
            rid = S.parse_run_id(s["run"])
            prm = s["meta"]["params"]
            st = (rid["level"], rid["reading"], rid["amp"])
            s["_control"] = prm.get("control") or "none"
            ic = S.MIRROR_OF.get(rid["ic"], rid["ic"]) if s["_control"] == "mirror" else rid["ic"]   # n_bar mirrors n
            s["_st"], s["_ic"], s["_N"], s["_seed"] = st, ic, int(rid["grid"]), int(rid["seed"])
            self.by[(st, ic, int(rid["grid"]), s["_control"])].append(s)
        self.ids = {s["run"]: s for s in self.real}

    def strata(self):
        return sorted({k[0] for k in self.by})

    def grids(self, st, ics=("p", "n")):
        return sorted({k[2] for k in self.by if k[0] == st and k[3] == "none" and k[1] in ics})

    def base(self, st, ic, N):
        return sorted(self.by.get((st, ic, N, "none"), []), key=lambda s: s["_seed"])

    def control(self, st, ic, N, control):
        return self.by.get((st, ic, N, control), [])


def _series(s, m, n):
    v = np.asarray(s["diag"].get(m, [math.nan] * n), float)[:n]
    if m == "s999" or m == "smax":
        pass                                  # instruments already give |S| = sqrt(2 S:S) (REPORT-SHAPE §3)
    return v


def _dist_series(s, name):
    """[(t, array)] of a distribution record."""
    key = {"hist_w": "counts", "hist_s": "counts", "hist_qr": "counts", "sh_w2": "P", "spec_E": "E"}[name]
    return [(d["t"], np.asarray(d[key], float)) for d in s["dist"].get(name, [])]


DFUN = {"D_sh": ("sh_w2", V.rel_l2), "D_spec": ("spec_E", V.d_spec), "D_qr": ("hist_qr", V.js_distance), "D_hist": ("hist_w", V.js_distance)}


def distance_series(a, b, d):
    name, f = DFUN[d]
    A, B = dict(_dist_series(a, name)), dict(_dist_series(b, name))
    ts = sorted(set(round(t, 6) for t in A) & set(round(t, 6) for t in B))
    A = {round(t, 6): v for t, v in A.items()}
    B = {round(t, 6): v for t, v in B.items()}
    return np.asarray(ts), np.asarray([f(A[t], B[t]) for t in ts])


# Findings that keep a stratum without a verdict and are not chased tonight (orchestrator, 2026-12-11)
UNEXPLAINED = {s: ("R2's scaled-box twin differs from n by 9e-3 at t = 0 even in its own units (elastic/receipts/scaledbox.json): "
                   "part of the R2 initial condition does not scale with the knot. Unexplained; the stratum stays without a verdict")
               for s in ("M0r2000.R2.A1", "M0r2000.R2.A2")}


def mirror_precision_test(summaries):
    """The discriminating test for a mirror residual that grows faster than chaos (orchestrator, 2026-12-11): n/n_bar
    and p/p_bar at N 96 in float32 and float64, with the float64 chaos twins. Smoke runs are used here (an instrument
    test, not a verdict input). Per stratum: the residual's starting level (median over t in (0, 0.5] tau0) in both
    precisions, and the float64 residual's growth against the float64 chaos twin by GROWTH_DEF.
    round-off: the start drops by >= 1e4 with float64 and the float64 residual does not grow faster than chaos.
    asymmetry: the start drops by < 1e2. Otherwise, or with runs missing: incomplete."""
    ids = {s["run"]: s for s in summaries if not s["synthetic"] and s["status"] == "done"
           and not (set(s["problems"]) - {"smoke_only"})}
    metrics = ["E", "Z", "H", "w999", "s999", "wmax", "smax", "eps"]
    out = {}
    for st in sorted({tuple(r.split(".")[1:4]) for r in ids if r.split(".")[4] == "N96"}):
        sid = ".".join(st)
        rows = {}
        for kind in ("n", "p"):
            g = lambda ic, var=None: ids.get(S.run_id(ic, st, 96, 0, var))  # noqa: E731
            b32, m32, b64, m64, c64 = g(kind), g(kind + "_bar"), g(kind, "f64"), g(kind + "_bar", "f64"), g(kind, "f64+chaos")
            if not all([b32, m32, b64, m64, c64]):
                rows[kind] = {"status": "incomplete", "missing": [n for n, x in zip(("f32", "f32 mirror", "f64", "f64 mirror", "f64 chaos"),
                                                                                   (b32, m32, b64, m64, c64)) if not x]}
                continue
            per = {}
            for m in metrics:
                def res_(a, c):
                    k = min(len(a["diag"]["t"]), len(c["diag"]["t"]))
                    return np.asarray(a["diag"]["t"][:k]), V.mirror_residual(m, _series(a, m, k), _series(c, m, k))
                t32, r32 = res_(b32, m32)
                t64, r64 = res_(b64, m64)
                k = min(len(t64), len(c64["diag"]["t"]))
                ch = np.abs(V.lr_of(_series(b64, m, k), _series(c64, m, k)))
                with np.errstate(all="ignore"):
                    s32 = float(np.nanmedian(r32[(t32 > 0) & (t32 <= 0.5)]))
                    s64 = float(np.nanmedian(r64[(t64 > 0) & (t64 <= 0.5)]))
                g64 = V.growth_vs_chaos(t64[:k], r64[:k], ch[None])
                per[m] = {"start_f32": s32, "start_f64": s64, "drop": (s32 / s64) if s64 > 0 else (math.inf if s32 > 0 else None),
                          "f64_growth": g64}
            drops = [x["drop"] for x in per.values() if x["drop"] is not None]
            dmed = float(np.median(drops)) if drops else None
            faster = [m for m, x in per.items() if x["f64_growth"]["fires"]]
            if dmed is None:
                stt = "incomplete"
            elif dmed < 1e2:
                stt = "asymmetry"
            elif dmed >= 1e4 and not faster:
                stt = "round-off"
            else:
                stt = "unclear"
            rows[kind] = {"status": stt, "median_drop": dmed, "f64_faster_than_chaos": faster, "metrics": per}
        sts = {r["status"] for r in rows.values()}
        overall = "asymmetry" if "asymmetry" in sts else "round-off" if sts == {"round-off"} else "incomplete" if "incomplete" in sts else "unclear"
        out[sid] = {"status": overall, "kinds": rows}
    return out


def stratum_evidence(pool: Pool, st):
    """StratumEvidence of one stratum from REAL runs (None if p and n were never both run), plus its run ids."""
    grids = [N for N in pool.grids(st) if pool.base(st, "p", N) and pool.base(st, "n", N)]
    if not grids:
        return None
    res, runs = [], []
    horizon = math.inf
    for N in grids:
        ps, ns = pool.base(st, "p", N), pool.base(st, "n", N)
        seeds = sorted({s["_seed"] for s in ps} & {s["_seed"] for s in ns})
        ps = [s for s in ps if s["_seed"] in seeds]
        ns = [s for s in ns if s["_seed"] in seeds]
        allr = ps + ns
        nT = min(len(s["diag"]["t"]) for s in allr)
        t = np.asarray(ps[0]["diag"]["t"][:nT], float)
        horizon = min(horizon, float(t[-1]))
        p = {m: np.stack([_series(s, m, nT) for s in ps]) for m in S.PRIMARY_SCALARS}
        n = {m: np.stack([_series(s, m, nT) for s in ns]) for m in S.PRIMARY_SCALARS}
        same, mir = defaultdict(list), {}
        chaos_pairs = {"p": [], "n": []}
        for kind in ("p", "n"):
            for c in pool.control(st, kind, N, "chaos"):
                a = pool.ids.get(c["meta"]["params"].get("pair_with"))
                if not a:
                    continue
                chaos_pairs[kind].append((a, c))
                k = min(nT, len(c["diag"]["t"]))
                for m in S.PRIMARY_SCALARS:
                    same[m].append(np.pad(V.lr_of(_series(a, m, k), _series(c, m, k)), (0, nT - k), constant_values=np.nan))
            for c in pool.control(st, kind, N, "mirror"):
                a = pool.ids.get(c["meta"]["params"].get("pair_with"))
                if not a:
                    continue
                k = min(nT, len(c["diag"]["t"]))
                for m in S.PRIMARY_SCALARS:
                    x = V.mirror_residual(m, _series(a, m, k), _series(c, m, k))     # relative (§7.4, A30)
                    x = np.pad(x, (0, nT - k), constant_values=np.nan)
                    mir[m] = x if m not in mir else np.maximum(mir[m], x)
            runs += [x["run"] for pair in chaos_pairs[kind] for x in pair]
        D = {}
        for d in S.DISTANCES:
            pn = [distance_series(a, b, d) for a, b in zip(ps, ns)]
            if not pn or not len(pn[0][0]):
                continue
            td = pn[0][0]
            k = min(len(x[1]) for x in pn)
            entry = {"pn": np.interp(t, td[:k], np.median([x[1][:k] for x in pn], 0))}
            for kind, key in (("p", "pp"), ("n", "nn")):
                pr = [distance_series(a, c, d) for a, c in chaos_pairs[kind]]
                pr = [x for x in pr if len(x[0])]
                entry[key] = np.interp(t, pr[0][0], np.median([x[1][:len(pr[0][0])] for x in pr if len(x[1]) >= len(pr[0][0])], 0)) if pr else None
            D[d] = entry
        life = lambda ss: [(e["t_life"], e["censored"]) for e in (V.events_from_series(s["diag"]["t"], s["diag"], s["diag"].get("sigma_core", [0.1])[0], horizon) for s in ss)]  # noqa: E731
        r_ = V.Res(N, t, p, n, {m: np.stack(v) for m, v in same.items() if v}, {}, mir, D, life(ps), life(ns))
        # A-005 inputs: the flow's sensitivity to p_med's 0.14 % scaling, and the first untying of the p and n runs
        pm = [s for s in pool.base(st, "p_med", N) if s["_seed"] in seeds]
        if pm:
            k = min(nT, *(len(s["diag"]["t"]) for s in pm))
            for m in S.PRIMARY_SCALARS:
                med = np.median(np.stack([_series(s, m, k) for s in pm]), 0)
                r_.pmed_lr[m] = np.pad(np.abs(V.lr_of(med, np.median(n[m][:, :k], 0))), (0, nT - k), constant_values=np.nan)
            for d in S.DISTANCES:
                byseed = {s["_seed"]: s for s in pm}
                xs = [distance_series(a, byseed[a["_seed"]], d) for a in ns if a["_seed"] in byseed]
                xs = [x for x in xs if len(x[0])]
                if xs:
                    L = min(len(x[0]) for x in xs)
                    r_.pmed_D[d] = np.interp(t, xs[0][0][:L], np.median([x[1][:L] for x in xs], 0))
            runs += [s["run"] for s in pm]
        tu = [e["t_untie"] for e in (V.events_from_series(s["diag"]["t"], s["diag"], s["diag"].get("sigma_core", [0.1])[0], horizon) for s in allr)
              if e["t_untie"] is not None]
        r_.t_untie = min(tu) if tu else math.inf
        res.append(r_)
        runs += [s["run"] for s in allr]
    # D_num: seed 0 of p at the two finest grids, for every distance
    if len(grids) >= 2:
        a, b = pool.base(st, "p", grids[-1])[0], pool.base(st, "p", grids[-2])[0]
        for d in S.DISTANCES:
            td, x = distance_series(a, b, d)
            if len(td):
                for r in res[-2:]:
                    if d in r.D:
                        r.D[d]["num"] = np.interp(r.t, td, x)
    for r in res:                                   # distances without both same-kind controls cannot give an SCR
        for d in list(r.D):
            for key in ("pp", "nn"):
                if r.D[d].get(key) is None:
                    r.D[d][key] = np.full(len(r.t), np.nan)
            r.D[d].setdefault("num", None)
    # numerical error bar per t from the three finest grids (PREREG §7.2), relative
    if len(res) >= 3:
        fin = res[-3:]
        k = min(len(r.t) for r in fin)
        for m in S.PRIMARY_SCALARS:
            rel = np.empty(k)
            for i in range(k):
                vals = [float(np.median(r.p[m][:, i])) for r in fin]
                rr = V.richardson([r.grid for r in fin], vals)
                rel[i] = rr["gci"] / abs(rr["extrap"]) if rr["extrap"] else math.inf
            for r in res:
                r.num_rel[m] = np.pad(rel[:len(r.t)], (0, max(0, len(r.t) - k)), constant_values=np.nan)
    fin2 = grids[-2:]
    pmed = [pool.base(st, "p_med", N) for N in fin2]
    swaps_ok = all(any(pool.control(st, ic, N, f"swap:{x}") for N in grids) for x in S.SWAPS if x != "X_sgn" or st[1] == "R2" for ic in ("p", "n"))
    controls = {
        "chaos": all(pool.control(st, k, N, "chaos") for k in ("p", "n") for N in fin2),
        "ladder": len(grids) >= 3,
        "swaps": swaps_ok,
        "mirror": all(any(pool.control(st, k, N, "mirror") for N in grids) for k in ("p", "n")),
        "seeds": all(len(r.life_p) >= S.SEEDS_SWEEP for r in res[-2:]),
        "negative_control": all(pmed),
    }
    ev = V.StratumEvidence(stratum=st, res=res, horizon=horizon, controls=controls, synthetic=False, runs=sorted(set(runs)))
    # A-005: does the scaled-box p_med match n (D_sh <= 1e-3 up to t_untie) at the two finest grids?
    expl = []
    for N in grids[-2:]:
        sc, n0 = pool.control(st, "p_med", N, "pmed_scaled"), pool.base(st, "n", N)[:1]
        r_ = next(x for x in res if x.grid == N)
        if not sc or not n0:
            expl.append(None)
            continue
        td, x = distance_series(n0[0], sc[0], "D_sh")
        keep = td <= r_.t_untie
        xs = x[keep] if len(x) else x
        expl.append(None if (not len(xs) or not np.isfinite(xs).all()) else bool(np.all(xs <= 1e-3)))
        ev.runs.append(sc[0]["run"])
    ev.pmed_scaled_explains = None if (not expl or None in expl) else all(expl)
    # A-007: the same check in each run's own box units, from the stored velocity (needs the stream folders: tosh)
    ev.a007 = {}
    if pool.stream_roots:
        e7 = []
        for N in grids[-2:]:
            sc, n0 = pool.control(st, "p_med", N, "pmed_scaled"), pool.base(st, "n", N)[:1]
            r_ = next(x for x in res if x.grid == N)
            dirs = [next((Path(rt) / x["run"] for rt in pool.stream_roots if (Path(rt) / x["run"]).is_dir()), None) for x in (n0 + sc)[:2]]
            if len(sc) == 0 or not n0 or None in dirs:
                e7.append(None)
                ev.a007[N] = {"explains": None, "why": "scaled-box run or its stream not here"}
                continue
            import scaledbox_units as SU
            try:
                ck = SU.check(dirs[0], dirs[1], r_.t_untie)
            except Exception as e:  # noqa: BLE001
                ck = {"explains": None, "why": f"{type(e).__name__}: {e}"[:200]}
            ev.a007[N] = {k: v for k, v in ck.items() if k != "series"}
            e7.append(ck["explains"])
        ev.pmed_scaled_explains_a007 = None if (not e7 or None in e7) else all(e7)
    ours = 0
    for s in pool.base(st, "p", grids[-1])[:1]:
        ours = json.dumps(s["meta"]["params"]).count('"OURS')
    ev.ours_terms = ours
    ev.amendments = sorted({a for s in pool.real if s.get("_st") == st for a in s["meta"]["params"].get("amendments", [])})
    V.finish_evidence(ev)
    fails = []
    for r_ in res[-2:]:
        for m in S.PRIMARY_SCALARS:
            if r_.mirror_lr.get(m) is not None and V.mirror_check(m, r_.t, r_.mirror_lr[m], r_.same_lr.get(m), r_.t_untie)[1]:
                x = np.asarray(r_.mirror_lr[m], float)
                fails.append(f"{m}@N{r_.grid} (residual max {np.nanmax(x):.1g}; no minimum size in the frozen rule)")
    ev.mirror_growth_fail = fails
    t0 = []
    for r_ in res[-2:]:
        for m in S.PRIMARY_SCALARS:
            x = r_.mirror_lr.get(m)
            if x is not None and np.isfinite(x[0]) and x[0] > 1e-3:
                t0.append(f"{m}@N{r_.grid} (t = 0 residual {x[0]:.3g} > 1e-3)")
    ev.mirror_t0_fail = t0
    if all(pmed):
        ok, computable = True, False
        for N, pm in zip(fin2, pmed):
            r = next(x for x in res if x.grid == N)
            W = V.window(r, ev.horizon)
            for m in S.PRIMARY_SCALARS:
                k = min(len(r.t), *(len(s["diag"]["t"]) for s in pm))
                med = np.median(np.stack([_series(s, m, k) for s in pm]), 0)
                lr = V.lr_of(med, np.median(r.n[m][:, :k], 0))
                F = V.lr_floor(r, m)[:k]
                fin_ = np.isfinite(lr[W[:k]]) & np.isfinite(F[W[:k]])
                computable |= bool(fin_.any())
                if np.any((np.abs(lr) > F)[W[:k]] & fin_):
                    ok = False
        ev.negative_control_pass = ok if computable else None              # nothing computable: unknown
        ev.runs += [s["run"] for pm_ in pmed for s in pm_]
    return ev


# ------------------------------------------------------------------------------------------------- real rows

def real_tables(pool: Pool, evs: dict):
    T = defaultdict(list)
    for s in pool.all:
        if s["synthetic"]:
            continue
        rid = S.parse_run_id(s["run"]) or {}
        prm = s["meta"].get("params", {})
        e = V.events_from_series(s["diag"]["t"], s["diag"], (s["diag"].get("sigma_core") or [0.1])[0],
                                 s["diag"]["t"][-1] if s["diag"]["t"] else 0, rid.get("level", ""))
        trip = [x for x in s["events"] if x["name"] == "tripwire"]
        T["runs"].append(P.row(".".join([rid.get("level", "?"), rid.get("reading", "?"), rid.get("amp", "?")]), prm.get("grid_N"), 1, False, [s["run"]],
                               id=s["run"], status=s["status"], solver_identity=prm.get("solver_identity") or "legacy-floors", stage=prm.get("stage"), tier=prm.get("tier"), wall_s=s.get("wall_s"),
                               steps=None, bytes=s["bytes"], t_rec=e["t_rec"], t_untie=e["t_untie"], t_core=e["t_core"], t_cav=e["t_cav"],
                               t_life=e["t_life"], censored=e["censored"],
                               tripwire=("fail" if any(isinstance(x["data"], dict) and x["data"].get("pass") is False for x in trip) else "pass") if trip else None,
                               receipt=prm.get("receipt"), problems=pool.rejected.get(s["run"], [])))
    for st, ev in evs.items():
        sid = S.stratum_id(st)
        for m, lad in getattr(ev, "ladder", {}).items():
            for kind in ("p", "n"):
                rr = lad[f"rich_{kind}"]
                T["ladder"].append(P.row(sid, lad["grids"][-1], ev.n_seeds(), False, ev.runs, ic=kind, metric=m, axis="grid",
                                         grids=lad["grids"], values=lad[kind], p_obs=rr["p_obs"], richardson=rr["extrap"], gci=rr["gci"],
                                         converged=bool(ev.converged.get(m))))
        for r in ev.res:
            W = V.window(r, ev.horizon)
            for m in S.PRIMARY_SCALARS:
                lr, F = V.lr_median(r, m), V.lr_floor(r, m)
                a, b = np.nanmean(r.p[m][:, W], 1), np.nanmean(r.n[m][:, W], 1)
                measured = W.any() and np.isfinite(lr[W]).all() and np.isfinite(F[W]).all()
                above = float(np.mean(((lr != 0) & (np.abs(lr) >= 3 * F))[W])) if measured else None
                rtf = float(np.mean(np.abs(lr[W]) / F[W])) if measured and np.all(F[W] > 0) else None
                er = ev.effect_rich.get(m, (None, None))
                T["pn"].append(P.row(sid, r.grid, len(r.life_p), False, ev.runs, metric=m, p=float(a.mean()), n=float(b.mean()),
                                     log_ratio=float(np.nanmean(lr[W])) if W.any() else None, floor=float(np.mean(F[W])) if W.any() else None,
                                     ratio_to_floor=rtf, frac_window_above_3floors=above, richardson_effect=er[0], richardson_err=er[1],
                                     hedges_g=V.hedges_g(a, b), hedges_g_ci=list(V.bootstrap(V.hedges_g, a, b, n=500, seed=r.grid))))
                if r.mirror_lr.get(m) is not None:
                    ok, grows = V.mirror_check(m, r.t, r.mirror_lr[m], r.same_lr.get(m), r.t_untie)
                    gd = V.mirror_check_detail(m, r.t, r.mirror_lr[m], r.same_lr.get(m), r.t_untie)
                    old = V.mirror_check_old(m, r.t, r.mirror_lr[m], r.same_lr.get(m), r.t_untie)
                    x = np.asarray(r.mirror_lr[m], float)
                    T["mirror"].append(P.row(sid, r.grid, 1, False, ev.runs, ic="p,n", metric=m,
                                             residual=float(np.nanmax(x)) if np.isfinite(x).any() else None,
                                             residual_t0=float(x[0]) if np.isfinite(x[0]) else None,
                                             **{"pass": ok}, status={True: "pass", False: "failed", None: "unknown"}[ok],
                                             grows_faster_than_chaos=grows, growth=gd, grows_old_definition=old,
                                             precision_test=(pool.precision or {}).get(sid)))
            for d, D in r.D.items():
                for kind, key in (("p", "pp"), ("n", "nn")):
                    x = np.asarray(D[key], float)
                    pos = x > 0
                    gr = float(np.polyfit(r.t[pos], np.log(x[pos]), 1)[0]) if pos.sum() > 3 else None
                    tsat = float(r.t[np.argmax(x >= 0.5 * x.max())]) if x.max() > 0 else None
                    T["chaos"].append(P.row(sid, r.grid, len(r.life_p), False, ev.runs, ic=kind, distance=d, growth_rate=gr, t_sat=tsat,
                                            level_sat=float(x.max()), same_kind_spread=None, lyapunov=gr, lyapunov_ci=None))
            for m in ("w999", "s999", "E", "Z"):
                if m in r.same_lr:
                    T["chaos"].append(P.row(sid, r.grid, len(r.life_p), False, ev.runs, ic="p,n", distance=m, growth_rate=None, t_sat=None,
                                            level_sat=None, same_kind_spread=float(np.nanmax(np.abs(r.same_lr[m]))), lyapunov=None, lyapunov_ci=None))
        # swaps: time-mean LR of a swapped run against its pair, over the finest grid's window
        r = ev.res[-1]
        W = V.window(r, ev.horizon)
        for x in S.SWAPS:
            for ic, direction in (("n", "n_with_p"), ("p", "p_with_n")):
                for N in [q.grid for q in ev.res]:
                    for sw in pool.control(st, ic, N, f"swap:{x}"):
                        base = pool.ids.get(sw["meta"]["params"].get("pair_with"))
                        if not base:
                            continue
                        for m in ("w999", "s999"):
                            k = min(len(sw["diag"]["t"]), len(base["diag"]["t"]), len(r.t))
                            eff = float(np.nanmean(V.lr_of(_series(sw, m, k), _series(base, m, k))[W[:k]]))
                            pn = float(np.nanmean(V.lr_median(r, m)[W]))
                            T["swap"].append(P.row(sid, N, 1, False, [sw["run"], base["run"]], swap=x, direction=direction, metric=m,
                                                   effect=eff, share=eff / pn if pn else None, floor=float(np.mean(V.lr_floor(r, m)[W]))))
    # lifetimes: every ic with base runs, per stratum and grid
    for (st, ic, N, control), runs in pool.by.items():
        if control != "none":
            continue
        ev_ = [V.events_from_series(s["diag"]["t"], s["diag"], (s["diag"].get("sigma_core") or [0.1])[0], s["diag"]["t"][-1], st[0]) for s in runs]
        tl = np.array([e["t_life"] for e in ev_])
        cens = [e["censored"] for e in ev_]
        H = min(s["diag"]["t"][-1] for s in runs)
        med = float(np.median(tl))
        causes = [V.assign_cause(s["diag"]["t"], s["diag"], e, (s["diag"].get("sigma_core") or [0.1])[0], st[0], st[1])[0]
                  for s, e in zip(runs, ev_)]
        known = [c for c in causes if c]
        cause = max(set(known), key=known.count) if known else None
        d0 = runs[0]["diag"]
        adet0, ncomp0 = (d0.get("adet") or [None])[0], (d0.get("ncomp") or [None])[0]
        merged = (adet0 != 3 or ncomp0 != 1) if ic in TREFOIL_ICS else None
        note = None
        if ic in MULTI_KNOT:
            nc = np.asarray(d0.get("ncomp", []), float)
            k = np.nonzero(nc != nc[0])[0] if len(nc) else []
            if len(k):
                i = int(k[0])
                note = (f"first event at {d0['t'][i]:.2f} tau0: core-line components {nc[0]:.0f} -> {nc[i]:.0f} with det "
                        f"{d0['adet'][0]:.0f} -> {d0['adet'][i]:.0f}: strands of different nucleons merging, not one nucleon untying "
                        "(the single-knot untie rule does not fit an assembly; read its t_life as the first merger)")
        T["lifetimes"].append(P.row(S.stratum_id(st), N, len(runs), False, [s["run"] for s in runs], ic=ic, t_life_median=med,
                                    merged_at_start=merged, tracker_det0=adet0, tracker_ncomp0=ncomp0,
                                    survived_run=bool(all(cens)), assembly_note=note,
                                    reading=("survived the run (censored at the horizon), not a lifetime" if all(cens) else
                                             "set by the initial condition: strands overlap at t = 0" if merged else None),
                                    t_life_ci=list(V.bootstrap(np.median, tl, n=500)) if len(tl) > 1 else [med, med],
                                    censored_count=int(sum(cens)), **{"class": V.lifetime_class(med, all(cens), H)},
                                    cause=cause, cause_agrees_across_grids=None))
    by = defaultdict(list)
    for r in T["lifetimes"]:
        by[(r["ic"], r["stratum"])].append(r)
    for rows in by.values():
        rows.sort(key=lambda r: r["grid_N"])
        agree = len(rows) >= 2 and rows[-1]["cause"] == rows[-2]["cause"]
        for r in rows:
            r["cause_agrees_across_grids"] = agree
    return T


TREFOIL_ICS = {"n", "p", "p_med", "ddd", "uuu", "uuu0", "uud_lobe", "udd_lobe", "b_rope", "b_gk", "b_eb", "b_quad", "b_obl",
               "n_tiltp", "n_tiltm", "p_tiltp", "p_tiltm", "n_lagp", "n_lagm", "p_lagp", "p_lagm", "n_bar", "p_bar"}
MULTI_KNOT = {"d2", "t3", "he3", "he4"}


def lobe_rows(pool: Pool, T):
    """tables/lobes: one row per lobe combination and stratum, from the lifetimes rows and run.json geometry."""
    out = []
    life = {}
    for r in T.get("lifetimes", []):
        life.setdefault((r["ic"], r["stratum"]), []).append(r)
    for (ic, sid), rows in sorted(life.items()):
        if ic not in set(S.IC_LOBES) | set(S.IC_BESIDE) | {"ring1", "ring3", "tref_x1", "t25"}:
            continue
        rows.sort(key=lambda r: r["grid_N"])
        fin = rows[-2:]
        run0 = pool.ids.get(fin[-1]["runs"][0]) if fin[-1]["runs"] else None
        icp = (run0 or {}).get("meta", {}).get("params", {}).get("ic_params", {}) if run0 else {}
        geo = {k: icp.get(k) for k in ("b_u", "L_fm", "scale_fm", "sigma_core_fm", "R0_u", "a_u")}
        tl = {r["grid_N"]: r["t_life_median"] for r in fin}
        out.append(P.row(sid, fin[-1]["grid_N"], fin[-1]["n_seeds"], False, [x for r in fin for x in r["runs"]], combination=ic,
                         geometry=geo, closure_deficit=S.CLOSURE_DEFICIT.get(ic), **{"class": [r["class"] for r in fin]},
                         cause=[r["cause"] for r in fin], t_life_by_grid=tl, merged_at_start=any(r.get("merged_at_start") for r in fin),
                         survived_run=all(r.get("survived_run") for r in fin), in_h1b_set=ic in S.IC_LOBES,
                         kendall_tau_P_order=None))
    for sid in {r["stratum"] for r in out}:
        lt = {}
        for ic in S.CLOSURE_DEFICIT:
            rr = [r for r in T.get("lifetimes", []) if r["ic"] == ic and r["stratum"] == sid]
            if rr:
                lt[ic] = max(rr, key=lambda r: r["grid_N"])["t_life_median"]
        tau = V.p_order_tau(lt)
        for r in out:
            if r["stratum"] == sid:
                r["kendall_tau_P_order"] = None if tau != tau else tau
    return out


def real_verdicts(pool: Pool, evs: dict, T):
    rows = []
    for st, ev in evs.items():
        rows += [V.both_readings(V.h0_verdict, ev), V.both_readings(V.h1a_verdict, ev), V.both_readings(V.h1c_verdict, ev)]
        sid = S.stratum_id(st)
        life = defaultdict(dict)
        for r in T.get("lifetimes", []):
            if r["stratum"] == sid:
                life[r["ic"]][r["grid_N"]] = (r["class"], r["cause"])
        fin = sorted(life.get("p", {}))[-2:]
        combos = {ic: [life[ic][N] for N in fin] for ic in S.IC_LOBES if all(N in life.get(ic, {}) for N in fin)} if len(fin) == 2 else {}
        kw = dict(grids=fin or (0, 0), controls=ev.controls, runs=[x for r in T.get("lifetimes", []) if r["stratum"] == sid for x in r["runs"]],
                  n_seeds=ev.n_seeds(), ours_terms=ev.ours_terms, amendments=ev.amendments)
        pcl = [life["p"][N][0] for N in fin] if len(fin) == 2 else [None]
        row = V.h1b_verdict(st, combos, pcl, **kw)
        merged = {r["ic"] for r in T.get("lifetimes", []) if r["stratum"] == sid and r.get("merged_at_start")}
        alt = V.h1b_verdict(st, {k: v for k, v in combos.items() if k not in merged}, pcl, **kw)
        row["without_merged_at_start"] = {"excluded": sorted(merged & set(combos)), "verdict": alt["verdict"], "reason": alt.get("reason"),
                                          "value": alt.get("value"), "note": "for information: the frozen rule (all combinations) decides the cell"}
        rows.append(row)
    return rows


# ------------------------------------------------------------------------------------------------- assemble

def merge_rows(name, real, fallback):
    """Real rows replace fallback rows with the same key; the rest of the fallback stays, flagged synthetic."""
    key = lambda r: tuple(json.dumps(r.get(k), sort_keys=True) for k in S.TABLE_KEYS[name])  # noqa: E731
    have = {key(r) for r in real}
    return list(real) + [r for r in fallback if key(r) not in have]


def real_F1(ev):
    """F1 arrays of one stratum from real evidence at its finest grid (t on the stratum's own samples)."""
    r = ev.res[-1]
    out = {}
    for name, kind in (("p", r.p), ("n", r.n)):
        out[f"{name}_median"] = np.stack([np.median(kind[m], 0) if m in kind else np.full(len(r.t), np.nan) for m in S.F1_METRICS])
        out[f"{name}_band"] = np.stack([np.stack(np.percentile(kind[m], [5, 95], 0), -1) if m in kind else np.full((len(r.t), 2), np.nan)
                                        for m in S.F1_METRICS])
    fl = np.stack([V.lr_floor(r, m) if m in r.p else np.full(len(r.t), np.nan) for m in S.F1_METRICS])
    out["floor_band"] = np.stack([out["n_median"] * np.exp(-fl), out["n_median"] * np.exp(fl)], -1)
    return r.t, out


def assemble(summary_dirs, fallback: Path, out: Path, stream_roots=None):
    sums = load_summaries(summary_dirs)
    pool = Pool(sums)
    pool.stream_roots = [Path(x) for x in (stream_roots or [])]
    pool.precision = mirror_precision_test(sums)
    evs = {st: ev for st in pool.strata() if (ev := stratum_evidence(pool, st)) is not None}
    T = real_tables(pool, evs)
    T["lobes"] = lobe_rows(pool, T)
    provenance = {}
    for name in S.TABLES:
        fb = P.read_table(fallback / "tables" / f"{name}.json")["rows"] if (fallback / "tables" / f"{name}.json").is_file() else []
        rows = merge_rows(name, T.get(name, []), fb)
        P.write_table(out / "tables", name, rows, units={"time": "tau0", "length": "fm", "speed": "c"},
                      sources={"real_rows": len(T.get(name, [])), "fallback_rows": len(rows) - len(T.get(name, []))})
        provenance[f"tables/{name}"] = {"real": len(T.get(name, [])), "synthetic": len(rows) - len(T.get(name, []))}
    # figure data: F1 per stratum real where evidence exists; the rest from the fallback as it stands
    fd = out / "figdata"
    fd.mkdir(parents=True, exist_ok=True)
    for f in sorted((fallback / "figdata").glob("*.json")):
        fid = f.stem
        doc = P.read_figdata(f)
        if fid == "F1" and evs:
            st_ids = list(doc["arrays"]["stratum"])
            syn_by = {s: True for s in st_ids}
            arrays = {k: np.asarray(v) for k, v in doc["arrays"].items() if k not in ("stratum", "metric")}
            runs = []
            for st, ev in evs.items():
                sid = S.stratum_id(st)
                t, real = real_F1(ev)
                if sid not in st_ids:
                    continue
                i = st_ids.index(sid)
                for k, v in real.items():
                    tgt = arrays[k]
                    vv = np.full(tgt.shape[1:], np.nan)
                    k_ = min(vv.shape[1], v.shape[1])
                    vv[:, :k_] = v[:, :k_]
                    arrays[k][i] = vv
                syn_by[sid] = False
                runs += ev.runs
            frac = sum(syn_by.values()) / len(syn_by)
            P.write_figdata(fd, "F1", {**arrays, "stratum": st_ids, "metric": doc["arrays"]["metric"],
                                       "synthetic_by_stratum": [syn_by[s] for s in st_ids]},
                            axes=doc["axes"], units=doc["units"], runs=runs, synthetic=frac > 0, synthetic_fraction=frac)
            provenance["figdata/F1"] = {"synthetic_fraction": frac}
            continue
        if fid == "F12":
            continue
        P.write_figdata(fd, fid, doc["arrays"], axes=doc.get("axes"), units=doc.get("units"), runs=doc.get("runs", []),
                        synthetic=doc.get("synthetic", True), synthetic_fraction=doc.get("synthetic_fraction", 1.0),
                        extra={"note": "SYNTHETIC fallback: no real builder input yet" if doc.get("synthetic", True) else None})
        provenance[f"figdata/{fid}"] = {"synthetic_fraction": doc.get("synthetic_fraction", 1.0)}
    # verdicts: real rows per stratum with real evidence; fallback rows for the rest
    fbv = json.loads((fallback / "verdicts.json").read_text()) if (fallback / "verdicts.json").is_file() else {"rows": []}
    rv = real_verdicts(pool, evs, T)
    have = {(r["hypothesis"], r["stratum"]) for r in rv}
    rows = rv + [r for r in fbv["rows"] if (r["hypothesis"], r["stratum"]) not in have]
    import fallback as FB  # noqa: E402  (the same renderer for verdicts.md)
    FB.verdict_docs(rows, out)
    hyp = S.HYPOTHESES
    st_all = sorted({r["stratum"] for r in rows})
    P.write_figdata(fd, "F12", {"hypothesis": hyp, "stratum": st_all,
                                "verdict": [[next((r["verdict"] for r in rows if r["hypothesis"] == h and r["stratum"] == s), None) for s in st_all] for h in hyp],
                                "grade": [[next((r["grade"] for r in rows if r["hypothesis"] == h and r["stratum"] == s), None) for s in st_all] for h in hyp],
                                "deciding_metric": [[next((r["deciding_metric"] for r in rows if r["hypothesis"] == h and r["stratum"] == s), None) for s in st_all] for h in hyp]},
                    runs=sorted({x for r in rows for x in r["runs"]}), synthetic=any(r["synthetic"] for r in rows),
                    synthetic_fraction=sum(r["synthetic"] for r in rows) / max(1, len(rows)))
    provenance["verdicts"] = {"real": len(rv), "synthetic": len(rows) - len(rv)}
    idx = [{k: s[k] for k in ("run", "host", "path", "bytes", "sha256_of_records_jsonl", "synthetic", "status")}
           | {"stage": s["meta"].get("params", {}).get("stage"), "tier": s["meta"].get("params", {}).get("tier"),
              "usable": s["run"] in pool.ids, "problems": pool.rejected.get(s["run"], [])} for s in sums]
    (out / "index.json").write_text(json.dumps({"header": P.header(rows=idx), "runs": idx}, indent=1) + "\n")
    build = {"summaries": [str(d) for d in summary_dirs], "runs": len(sums), "usable_real": len(pool.real),
             "strata_with_evidence": [S.stratum_id(s) for s in evs], "controls": {S.stratum_id(s): ev.controls for s, ev in evs.items()},
             "converged": {S.stratum_id(s): ev.converged for s, ev in evs.items()},
             "negative_control_pass": {S.stratum_id(s): ev.negative_control_pass for s, ev in evs.items()},
             "pmed_scaled_explains": {S.stratum_id(s): ev.pmed_scaled_explains for s, ev in evs.items()},
             "pmed_scaled_explains_a007": {S.stratum_id(s): ev.pmed_scaled_explains_a007 for s, ev in evs.items()},
             "a007_detail": {S.stratum_id(s): getattr(ev, "a007", {}) for s, ev in evs.items()},
             "unexplained": {S.stratum_id(s): UNEXPLAINED[S.stratum_id(s)] for s in evs if S.stratum_id(s) in UNEXPLAINED},
             "mirror_growth_fail": {S.stratum_id(s): ev.mirror_growth_fail for s, ev in evs.items()},
             "mirror_t0_fail": {S.stratum_id(s): ev.mirror_t0_fail for s, ev in evs.items()},
             "mirror_precision_test": pool.precision, "mirror_growth_definition": V.GROWTH_DEF,
             "products": provenance, "rejected_runs": pool.rejected}
    (out / "build.json").write_text(json.dumps(P._clean(build), indent=1) + "\n")
    print(f"assembled from {len(sums)} runs ({len(pool.real)} usable REAL) into {out}; strata with evidence: {build['strata_with_evidence']}")
    return build


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("summarize")
    s.add_argument("root", type=Path)
    s.add_argument("--out", type=Path, required=True)
    s = sub.add_parser("assemble")
    s.add_argument("summaries", nargs="*", type=Path)
    s.add_argument("--fallback", type=Path, default=HERE / "fallback")
    s.add_argument("--out", type=Path, default=HERE)
    s.add_argument("--streams", type=Path, nargs="*", default=[], help="stream roots, for A-007 (tosh)")
    a = ap.parse_args(argv)
    if a.cmd == "summarize":
        summarize_root(a.root, a.out)
    else:
        assemble(a.summaries, a.fallback, a.out, a.streams)
    return 0


if __name__ == "__main__":
    sys.exit(main())
