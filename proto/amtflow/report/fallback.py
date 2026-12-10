#!/usr/bin/env python3
"""The SYNTHETIC fallback report: every data product of REPORT-SHAPE.md at its schema, from random numbers.

Two parts:
  streams   three amtstream runs (sweep n, refine p, hero p) holding every record name of REPORT-SHAPE §3 at its kind,
            shape, encoding and cadence, on the reduced grid of §9 (32^3 fields), plus a checkpoint folder. Not in git:
            ~/amtflow-data/streams-synthetic/ on the host that runs it (or --root).
  products  tables (§4), figure data (§5), verdicts (§6) and an index (§1), into report/fallback/ (in git). build.py
            falls back to these, product by product and row by row, wherever real runs do not yet satisfy the schema.

Every record, row and array is flagged synthetic; verdicts read "SYNTHETIC, no verdict". The numbers mean nothing.

  python3 proto/amtflow/report/fallback.py products            # light (seconds): report/fallback/
  python3 proto/amtflow/report/fallback.py streams [--root R] [--horizon 2]   # ~20-60 MB; on tosh or cake
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent.parent / "amtstream"))
import amtstream as ams  # noqa: E402
import planted  # noqa: E402
import products as P  # noqa: E402
import schema as S  # noqa: E402
import verdicts as V  # noqa: E402

FALLBACK = HERE / "fallback"
RNG = np.random.default_rng(20261210)
G = 32                                   # REPORT-SHAPE §9: reduced grid
SYN_STRATUM = ("M0r2000", "R1", "A1")


# ------------------------------------------------------------------------------------------------- streams

def run_params(ic, stratum, grid, seed, tier, stage, control="none", pair_with=None):
    prov = lambda tag: {"prov": tag}  # noqa: E731
    lv, rd, am = stratum
    return {
        "ic": ic, "ic_params": {k: {"value": float(RNG.uniform(0.1, 1)), **prov("SYNTHETIC")} for k in
                                ["b_u", "R0_u", "a_u", "scale_fm", "L_fm", "Gamma", "sigma_core_fm", "twist_rib",
                                 "axial_speed", "oval_eta"]} | {"core_profile": "gaussian", "mirror": False, "per_lobe": []},
        "level": lv, "nu": 1.31959 / 2000, "Re_Gamma": 2000, "amt_terms": [{"term": "none", "prov": "SYNTHETIC"}],
        "reading": rd, "amplitude": am, "grid_N": grid, "box_fm": 4.0, "dt": 0.001, "cfl": 0.5, "dealias": "2/3",
        "precision": "float32", "seed": seed, "rotation": np.eye(3).tolist(), "offset_fm": [0.0, 0.0, 0.0],
        "perturb_amp": 0.0, "perturb_seed": seed, "control": control, "pair_with": pair_with, "stage": stage, "tier": tier,
        "prereg_sha256": S.PREREG_SHA256, "amendments": [], "tau0_fm_c": S.TAU0,
        "units": {"length": "fm", "speed": "c", "time": "fm/c", "solver_length_fm": 1.0, "solver_time_fm_c": 1.0},
        "alpha": 1 / 137.036, "t_planck_fm_c": S.T_PLANCK, "SYNTHETIC": True,
    }


def times(name, tier, horizon):
    c = S.cadence(name, tier)
    return [horizon] if c is None else list(np.round(np.arange(0, horizon + 1e-9, c), 6))


def _grid3(n):
    return ams.grid([n] * 3, spacing=4.0 / n, origin=-2.0, periodic=True, units="fm")


def write_stream(root: Path, ic, tier, stage, horizon, seed=0):
    rid = S.run_id(ic, SYN_STRATUM, G, seed, "SYN")
    params = run_params(ic, SYN_STRATUM, G, seed, tier, stage)
    w = ams.Writer(root, label=rid, params=params, synthetic=True, solver="fallback.py (no solver)", device="none",
                   seed=seed, run_id=rid, series=f"{ic}.{'.'.join(SYN_STRATUM)}", t_units="fm/c",
                   units={"length": "fm", "speed": "c", "time": "fm/c"}, compress=False,
                   notes="SYNTHETIC fallback: random numbers at the schema of REPORT-SHAPE.md")
    recs = S.records_for(tier)
    tf = lambda tau: float(tau) * S.TAU0  # noqa: E731
    g3 = _grid3(G)
    plane = ams.grid([G, G], spacing=4.0 / G, origin=-2.0, axes=("a", "b"), units="fm")
    shg = {"shape": [24, 13], "spacing": [2.5 / 24, 1.0], "origin": [2.5 / 48, 0.0], "periodic": [False, False],
           "units": "fm (r_shell), 1 (l)", "axes": ["r_shell", "l"], "layout": "pseudo-grid (A3)"}
    s_core = np.linspace(0, 2 * np.pi, 97)[:-1]

    def knot(tau):
        ph = 0.05 * tau
        x = np.sin(s_core + ph) + 2 * np.sin(2 * s_core + ph)
        y = np.cos(s_core + ph) - 2 * np.cos(2 * s_core + ph)
        return (np.stack([x, y, -np.sin(3 * s_core)], 1) * 0.25).astype(np.float32)

    for tau in times("diag", tier, horizon):
        vals = {k: float(RNG.lognormal(0, 0.3)) for k in S.DIAG}
        vals.update(ncomp=1.0, adet=3.0, Wr=-3.9 + RNG.normal(0, 0.01), H=float(RNG.normal(1, 0.1)))
        w.scalars(vals, t=tf(tau), step=int(round(tau / 0.05)), name="diag", units={k: "SYNTHETIC" for k in vals})
        if abs(tau / 0.5 - round(tau / 0.5)) < 1e-9:
            K = G // 2
            w.scalars({f"k{k:03d}": float(k ** -2.0 * RNG.lognormal(0, 0.1)) for k in range(1, K + 1)}, t=tf(tau),
                      step=int(round(tau / 0.05)), name="spec_E", units={"E": "c^2 fm^3 (SYNTHETIC)"})
    for tau in times("hist_w", tier, horizon):
        for nm in ("hist_w", "hist_s"):
            edges = np.logspace(-6, 0, 129) * 10.0
            w.hist(nm, RNG.poisson(50, 128).astype(np.int64), edges, t=tf(tau), step=None, units="c/fm")
        e2 = np.stack([np.linspace(-5, 5, 65), np.linspace(-5, 5, 65)])
        w.hist("hist_qr", RNG.poisson(5, (64, 64)).astype(np.int64), e2, t=tf(tau), step=None, units="(Q, R) / <S:S>^(1, 3/2)")
        w.field("sh_w2", RNG.lognormal(0, 1, (24, 13)).astype(np.float32), t=tf(tau), step=None, grid=shg,
                units="c^4/fm^4", enc="f32", comp_shape=[])
    for tau in times("core", tier, horizon):
        v = knot(tau)
        core = np.concatenate([v, v[:1]])
        attrs = RNG.normal(0, 1, (len(core), len(S.CORE_ATTRS))).astype(np.float32)
        w.polylines("core", core, [0, len(core)], t=tf(tau), step=None, units="fm", attrs_v=attrs,
                    attr_names=S.CORE_ATTRS, line_ids=[0], closed=[1])
    for name, comp in (("u_lo", 3), ("u_mid", 3), ("vid", 6)):
        if name in recs:
            for tau in times(name, tier, horizon):
                w.field(name, RNG.normal(0, 0.05, (comp, G, G, G)).astype(np.float32), t=tf(tau), step=None, grid=g3,
                        units="c" if comp == 3 else "mixed (vid: u/c, |w| c/fm, |S| c/fm, alpha_s^2)", enc="f16",
                        comp_shape=[comp], components=S.VID_COMPONENTS if comp == 6 else ["ux", "uy", "uz"],
                        reduced_from=S.RECORDS[name]["grid"])
    w.field("u_final", RNG.normal(0, 0.05, (3, G, G, G)).astype(np.float32), t=tf(horizon), step=None, grid=g3,
            units="c", enc="f32", comp_shape=[3], components=["ux", "uy", "uz"])
    for k, sl in enumerate(S.SLICES):
        if sl in recs:
            for tau in times(sl, tier, horizon):
                w.slice(sl, RNG.normal(0, 1, (10, G, G)).astype(np.float32), t=tf(tau), step=None, axis="custom",
                        index=-1, position=0.0, grid=plane, units="mixed", enc="f16", comp_shape=[10],
                        components=S.SLICE_COMPONENTS, plane={"normal": RNG.normal(0, 1, 3).tolist(), "origin": [0, 0, 0],
                                                               "size_fm": 1.2 if "th" in sl else 4.0})
    for name, n, attrs in (("tracers", 4096, S.TRACER_ATTRS), ("amt_probe", 72 * 9, S.PROBE_ATTRS), ("stream_seeds", 512, [])):
        if name in recs:
            for tau in times(name, tier, horizon):
                w.particles(name, np.arange(n), RNG.normal(0, 1, (n, 3)).astype(np.float32), t=tf(tau), step=None, units="fm",
                            attrs=RNG.normal(0, 1, (n, len(attrs))).astype(np.float32) if attrs else None, attr_names=attrs,
                            interp="trilinear (SYNTHETIC)" if name == "tracers" else None)
    if "stream" in recs:
        for tau in times("stream", tier, horizon):
            v = RNG.normal(0, 1, (512 * 256, 3)).astype(np.float32)
            w.polylines("stream", v, np.arange(0, 512 * 256 + 1, 256), t=tf(tau), step=None, units="fm")
    names = S.RECORDS["event"]["names"] if tier == "hero" else ["near_miss"]
    for i, ev in enumerate(names):
        w.event(ev, {"SYNTHETIC": True, "series": {"dmin": 0.1, "wmax": 1.0}, "note": "placeholder event"},
                t=tf(horizon * (i + 1) / (len(names) + 1)), step=None)
    w.close("ok")
    ck = root.parent / "ckpt-synthetic" / rid
    ck.mkdir(parents=True, exist_ok=True)
    np.save(ck / "u_t0000.000.npy", RNG.normal(0, 0.05, (3, G, G, G)).astype(np.float32))
    (ck / "ckpt.json").write_text(json.dumps({"run": rid, "SYNTHETIC": True, "t_tau0": [0.0], "files": ["u_t0000.000.npy"],
                                              "cadence_tau0": 5 if tier == "hero" else 10}) + "\n")
    return w.dir


def streams(root: Path, horizon=2.0):
    root.mkdir(parents=True, exist_ok=True)
    for d in root.iterdir():                     # regenerate: replace earlier synthetic fallback runs only
        m = d / "run.json"
        if m.is_file() and d.name.endswith(".SYN") and json.loads(m.read_text()).get("synthetic") is True:
            import shutil
            shutil.rmtree(d)
    return [write_stream(root, "n", "sweep", "S0", horizon), write_stream(root, "p", "refine", "S2", horizon),
            write_stream(root, "p", "hero", "S3", horizon, seed=1)]


# ------------------------------------------------------------------------------------------------- products

def _u(*a):
    return float(RNG.uniform(*a))


def _syn_runs(ic, st, N, seeds=3, variant=None):
    return [S.run_id(ic, st, N, s, variant) for s in range(seeds)]


def tables(out: Path):
    T = {}
    st_ids = [S.stratum_id(s) for s in S.PRIMARY]
    rows = []
    for s in S.PRIMARY:
        for ic in ["n", "p", "p_med"]:
            for N in S.LADDER_GRIDS:
                for seed in range(3):
                    rid = S.run_id(ic, s, N, seed)
                    tl = _u(1, 20)
                    rows.append(P.row(S.stratum_id(s), N, 1, True, [rid], id=rid, status="done", stage="S1", tier="sweep",
                                      wall_s=_u(100, 5000), steps=int(_u(1e3, 1e5)), bytes=int(_u(1e8, 1e10)), t_rec=None,
                                      t_untie=None, t_core=tl, t_cav=None, t_life=tl, censored=False, tripwire="pass",
                                      receipt=None))
    T["runs"] = rows
    rows = []
    for ic, col in (("n", 0), ("p", 1)):
        for q, vals in S.IC_CHECK.items():
            his = vals[col]
            dec = len(repr(his).split(".")[1]) if "." in repr(his) else 0
            tol = 0.5 * 10 ** -dec
            ours = his + RNG.normal(0, tol / 3)
            rows.append(P.row(None, 256, 1, True, [S.run_id(ic, S.PRIMARY[0], 256, 0)], ic=ic, quantity=q, his=his,
                              ours=ours, deviation=ours - his, tolerance=tol, **{"pass": abs(ours - his) <= tol}, source=vals[2]))
    T["ic_check"] = rows
    rows = []
    for s in st_ids:
        for ic in ["n", "p", "p_med"]:
            for m in S.PRIMARY_SCALARS:
                v = [_u(1, 2) for _ in S.LADDER_GRIDS]
                r = V.richardson(S.LADDER_GRIDS, v)
                rows.append(P.row(s, S.LADDER_GRIDS[-1], 3, True, [], ic=ic, metric=m, axis="grid", grids=S.LADDER_GRIDS,
                                  values=v, p_obs=r["p_obs"], richardson=r["extrap"], gci=r["gci"], converged=V.converged(r)))
            for axis, lv in (("dt", [0.5, 0.25, 0.125]), ("box", [1.0, 1.5]), ("precision", ["float32", "float64"]), ("dealias", ["2/3", "36th-order"])):
                rows.append(P.row(s, 192, 1, True, [], ic=ic, metric="w999", axis=axis, grids=lv, values=[_u(1, 2) for _ in lv],
                                  p_obs=None, richardson=None, gci=_u(0, 0.1), converged=bool(RNG.integers(0, 2))))
    T["ladder"] = rows
    T["chaos"] = [P.row(s, N, 3, True, [], ic=ic, distance=d, growth_rate=_u(0, 1), t_sat=_u(5, 20), level_sat=_u(0, 0.5),
                        same_kind_spread=_u(0, 0.1), lyapunov=_u(0, 1), lyapunov_ci=sorted([_u(0, 1), _u(0, 1)]))
                  for s in st_ids for ic in ["n", "p"] for N in S.LADDER_GRIDS for d in S.DISTANCES + ["w999", "s999", "E", "Z"]]
    T["pn"] = [P.row(s, N, 3, True, [], metric=m, p=_u(1, 2), n=_u(1, 2), log_ratio=_u(-0.3, 0.3), floor=_u(0, 0.1),
                     ratio_to_floor=_u(0, 5), frac_window_above_3floors=_u(0, 1), richardson_effect=_u(-0.3, 0.3),
                     richardson_err=_u(0, 0.1), hedges_g=_u(-2, 2), hedges_g_ci=sorted([_u(-2, 2), _u(-2, 2)]))
               for s in st_ids for N in S.LADDER_GRIDS for m in S.PRIMARY_SCALARS + S.DISTANCES]
    T["swap"] = [P.row(s, 192, 3, True, [], swap=x, direction=d, metric=m, effect=_u(-0.3, 0.3), share=_u(0, 1), floor=_u(0, 0.1))
                 for s in st_ids for x in S.SWAPS + ["p_med_vs_n"] for d in ["n_with_p", "p_with_n"] for m in ["w999", "s999", "D_sh"]]
    T["mirror"] = [P.row(s, 192, 1, True, [], ic=ic, metric=m, residual=_u(0, 1e-3), **{"pass": True})
                   for s in st_ids for ic in ["n", "p"] for m in S.PRIMARY_SCALARS]
    T["lifetimes"] = []
    for s in st_ids:
        for ic in S.IC_NUCLEON + S.IC_LOBES + S.IC_CONTROLS:
            for N in S.LADDER_GRIDS:
                tl = _u(1, 20)
                T["lifetimes"].append(P.row(s, N, 3, True, [], ic=ic, t_life_median=tl, t_life_ci=[tl * 0.8, tl * 1.2],
                                            censored_count=int(RNG.integers(0, 3)), **{"class": V.lifetime_class(tl, False, 20)},
                                            cause=str(RNG.choice(["reconnect", "diffuse", "core_instability", "unclassified"])),
                                            cause_agrees_across_grids=bool(RNG.integers(0, 2))))
    T["lobes"] = [P.row(s, 256, 3, True, [], combination=c, geometry={"b_u": _u(0, 1), "R_max_fm": _u(0.5, 1), "L_fm": _u(6, 9)},
                        closure_deficit=S.CLOSURE_DEFICIT.get(c), **{"class": "short"}, cause="reconnect",
                        kendall_tau_P_order=_u(-1, 1))
                  for s in st_ids for c in ["p", "n"] + S.IC_LOBES]
    T["his_numbers"] = [P.row(s, 256, 3, True, [], quantity=q, his=h, source=src, measured=_u(0, 2),
                              deviation=None if h is None else _u(-0.5, 0.5)) for s in st_ids for q, h, src in S.HIS_NUMBERS]
    T["budget"] = [P.row(None, None, None, True, [], host=h, runs_done=int(_u(0, 100)), gpu_hours=_u(0, 12),
                         bytes_written=int(_u(1e9, 1e11)), bytes_free=int(_u(1e10, 1e12))) for h in ("tosh", "cake")]
    for name, rows in T.items():
        assert all(set(S.TABLES[name]) <= set(r) for r in rows), name
        P.write_table(out / "tables", name, rows, units={"time": "tau0", "length": "fm", "speed": "c"})
    return T


def figdata(out: Path):
    fd = out / "figdata"
    t = np.round(np.arange(0, S.T1 + 1e-9, 0.05), 6)
    st = [S.stratum_id(s) for s in S.PRIMARY]
    nS, nT, nM = len(st), len(t), len(S.F1_METRICS)
    lvl = RNG.lognormal(0, 0.2, (nS, nM, 1)) * np.ones((1, 1, nT))
    F1 = {"t": t, "stratum": st, "metric": S.F1_METRICS, "p_median": lvl * 1.1, "n_median": lvl,
          "p_band": np.stack([lvl * 0.9, lvl * 1.3], -1), "n_band": np.stack([lvl * 0.8, lvl * 1.2], -1),
          "floor_band": np.stack([lvl * 0.95, lvl * 1.05], -1)}
    P.write_figdata(fd, "F1", F1, axes={"p_median": ["stratum", "metric", "t"], "p_band": ["stratum", "metric", "t", "5|95 %"]},
                    units={"t": "tau0"})
    tD = np.round(np.arange(0, S.T1 + 1e-9, 0.5), 6)
    G3 = S.LADDER_GRIDS
    D = RNG.uniform(0, 0.3, (nS, len(G3), len(S.DISTANCES), 4, len(tD)))
    P.write_figdata(fd, "F2", {"t": tD, "stratum": st, "grid_N": G3, "distance": S.DISTANCES, "which": ["D_pn", "D_pp'", "D_nn'", "D_num"],
                               "D": D, "SCR": D[:, :, :, 0] / D[:, :, :, 1:].max(3)},
                    axes={"D": ["stratum", "grid_N", "distance", "which", "t"], "SCR": ["stratum", "grid_N", "distance", "t"]}, units={"t": "tau0"})
    ft = [5, 10, 20, 40, 60]
    vals = RNG.uniform(1, 2, (nS, len(S.PRIMARY_SCALARS), 2, len(G3), len(ft)))
    P.write_figdata(fd, "F3", {"N": G3, "stratum": st, "metric": S.PRIMARY_SCALARS, "kind": ["p", "n"], "t": ft, "values": vals,
                               "richardson": vals[:, :, :, -1], "gci": RNG.uniform(0, 0.1, (nS, len(S.PRIMARY_SCALARS), 2, len(ft)))},
                    axes={"values": ["stratum", "metric", "kind", "N", "t"]})
    ftt = S.FIG_TIMES
    P.write_figdata(fd, "F4", {"t": ftt, "edges_w": np.logspace(-6, 0, 129), "edges_s": np.logspace(-6, 0, 129), "kind": ["p", "n"],
                               "stratum": st, "hist_w": RNG.poisson(50, (nS, 2, len(ftt), 128)), "hist_s": RNG.poisson(50, (nS, 2, len(ftt), 128))},
                    axes={"hist_w": ["stratum", "kind", "t", "bin"]}, units={"edges": "c/fm"})
    P.write_figdata(fd, "F5", {"t": ftt, "edges_Q": np.linspace(-5, 5, 65), "edges_R": np.linspace(-5, 5, 65), "kind": ["p", "n"],
                               "stratum": st, "qr": RNG.poisson(5, (nS, 2, len(ftt), 64, 64))},
                    axes={"qr": ["stratum", "kind", "t", "Q", "R"]})
    k = np.arange(1, 129)
    P.write_figdata(fd, "F6", {"t": ftt, "k": k, "kind": ["p", "n"], "stratum": st,
                               "E_k": (k ** -1.67)[None, None, None] * RNG.lognormal(0, 0.1, (nS, 2, len(ftt), len(k)))},
                    axes={"E_k": ["stratum", "kind", "t", "k"]})
    P.write_figdata(fd, "F7", {"stratum": st, "swap": S.SWAPS, "direction": ["n_with_p", "p_with_n"],
                               "share": RNG.uniform(0, 1, (nS, len(S.SWAPS), 2)), "share_ci": RNG.uniform(0, 1, (nS, len(S.SWAPS), 2, 2))},
                    axes={"share": ["stratum", "swap", "direction"]})
    combos = ["p", "n"] + S.IC_LOBES
    tl = RNG.uniform(1, 20, (len(combos), nS))
    P.write_figdata(fd, "F8", {"combination": combos, "stratum": st, "t_life_median": tl, "t_life_ci": np.stack([tl * .8, tl * 1.2], -1),
                               "class": [[V.lifetime_class(x, False, 20) for x in r] for r in tl], "cause": [["reconnect"] * nS] * len(combos)},
                    axes={"t_life_median": ["combination", "stratum"]}, units={"t_life": "tau0"})
    bu = np.linspace(0.2, 0.6, 9)
    P.write_figdata(fd, "F9", {"b_u": bu, "t_life": RNG.uniform(1, 20, 9), "w999_mean": RNG.uniform(1, 5, 9), "s999_mean": RNG.uniform(1, 5, 9),
                               "dmin0_over_2sigma": RNG.uniform(0.5, 3, 9), "writhe": RNG.uniform(-4, -3, 9),
                               "landmarks": {"n": math.sqrt(2) / 6, "p": math.sqrt(2) / 3}}, units={"t_life": "tau0"})
    hero = S.run_id("p", SYN_STRATUM, G, 1, "SYN")
    P.write_figdata(fd, "F10", {"runs": [hero], "records": S.SLICES[1:], "frames": {s: list(np.round(np.arange(0, 2.01, 0.1), 3)) for s in S.SLICES[1:]},
                                "event_times": {"rec": 0.6, "near_miss": 0.3}}, units={"t": "tau0"})
    P.write_figdata(fd, "F11", {"runs": [hero], "record": "core", "t": np.round(np.arange(0, 2.01, 0.05), 3),
                                "knot_type": ["trefoil"] * 41, "ncomp": [1] * 41}, units={"t": "tau0"})
    for vid, recs in (("V1", ["vid", "core"]), ("V2", S.SLICES[1:]), ("V3", ["tracers", "stream", "stream_seeds"]), ("V4", ["vid", "core", "slice_th0"])):
        P.write_figdata(fd, vid, {"runs": [hero] if vid != "V1" else [hero, S.run_id("n", SYN_STRATUM, G, 0, "SYN")],
                                  "records": recs, "frame_count": 21, "cadence_tau0": 0.1, "grid": [G] * 3,
                                  "value_ranges": {"w": [0.0, 10.0], "S": [0.0, 10.0], "u": [-0.1, 0.1]},
                                  "event_times": {"near_miss": 0.3}, "note": "global ranges over the p and n runs"})


def verdict_rows():
    """The four hypothesis parts per primary stratum, from the rules applied to random planted evidence."""
    rows = []
    for i, s in enumerate(S.PRIMARY):
        ev = planted.plant(effect=float(RNG.normal(0, 0.3)), chaos=0.05, seeds=3, seed=100 + i, synthetic=True, stratum=s,
                           runs=_syn_runs("p", s, 256) + _syn_runs("n", s, 256))
        rows += [V.h0_verdict(ev), V.h1a_verdict(ev)]
        combos = {ic: [(str(RNG.choice(V.CLASSES[:3])), "reconnect")] * 2 for ic in S.IC_LOBES}
        rows.append(V.h1b_verdict(s, combos, ["long", "long"], grids=S.LADDER_GRIDS[-2:], synthetic=True, controls=planted.CONTROLS,
                                  runs=[r for ic in S.IC_LOBES for r in _syn_runs(ic, s, 256)], n_seeds=3))
        rows.append(V.h1c_verdict(ev))
    return rows


def verdict_docs(rows, out: Path):
    over = {h: V.overall([r for r in rows if r["hypothesis"] == h]) for h in S.HYPOTHESES}
    doc = {"header": P.header({"time": "tau0"}, rows), "rows": rows, "overall": over,
           "attribution": None, "ambiguities": [list(a) for a in S.AMBIGUITIES]}
    (out / "verdicts.json").write_text(json.dumps(P._clean(doc), indent=1) + "\n")
    lines = ["# Verdicts", "", f"PREREG sha256 `{S.PREREG_SHA256[:16]}…`; amendments: none. "
             f"Synthetic fraction {doc['header']['synthetic_fraction']:.2f}.", "",
             "| hypothesis | stratum | verdict | reason | grade | deciding metric | value | grids | seeds |", "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        v = "SYNTHETIC placeholder" if r["synthetic"] else r["verdict"]
        val = r.get("value")
        val = f"{val:.3g}" if isinstance(val, (int, float)) and val is not None else ("" if val is None else "…")
        lines.append(f"| {r['hypothesis']} | {r['stratum']} | {v} | {r['reason'] or ''} | {r['grade'] or ''} | "
                     f"{r['deciding_metric'] or ''} | {'' if r['synthetic'] else val} | {r['grids']} | {r['n_seeds']} |")
    lines += ["", "Overall (PREREG §2, A15):", ""] + [f"- {h}: {o['verdict']}" for h, o in over.items()]
    (out / "verdicts.md").write_text("\n".join(lines) + "\n")
    return doc


def index_entries(root: Path | None):
    out = []
    if root and root.is_dir():
        for run in ams.Stream(root).runs():
            rec = run.dir / "records.jsonl"
            out.append({"run": run.id, "host": run.meta.get("host"), "path": str(run.dir), "bytes": sum(f.stat().st_size for f in run.dir.rglob("*") if f.is_file()),
                        "sha256_of_records_jsonl": ams._sha(rec.read_bytes()), "synthetic": True,
                        "status": "done" if run.end else "running", "stage": run.meta["params"].get("stage"), "tier": run.meta["params"].get("tier")})
    return out


def products(out: Path = FALLBACK, root: Path | None = None):
    out.mkdir(parents=True, exist_ok=True)
    tables(out)
    figdata(out)
    verdict_docs(verdict_rows(), out)
    idx = {"header": P.header(rows=[{"synthetic": True}]), "runs": index_entries(root)}
    (out / "index.json").write_text(json.dumps(idx, indent=1) + "\n")
    size = sum(f.stat().st_size for f in out.rglob("*") if f.is_file())
    print(f"fallback products in {out}: {sum(1 for _ in out.rglob('*.json'))} JSON files, {size / 1e6:.2f} MB")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("what", choices=["products", "streams", "all"])
    ap.add_argument("--root", type=Path, default=Path.home() / "amtflow-data" / "streams-synthetic")
    ap.add_argument("--out", type=Path, default=FALLBACK)
    ap.add_argument("--horizon", type=float, default=2.0, help="tau0 of synthetic stream (cadences are exact)")
    a = ap.parse_args(argv)
    if a.what in ("streams", "all"):
        for d in streams(a.root, a.horizon):
            print("wrote", d)
    if a.what in ("products", "all"):
        products(a.out, a.root if a.what == "all" else None)
    return 0


if __name__ == "__main__":
    sys.exit(main())
