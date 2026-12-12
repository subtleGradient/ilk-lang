"""PLAN.md §3 (queue Q0-Q10) and GOVERNING.md §5 (the initial conditions) as data, in the loop's priority order.

One item per run: its id (REPORT-SHAPE §2), the IC id nucleon.build() takes (swaps as "n:X_b"), stratum, grid,
seed, control and partner, stage, tier, horizon, numerics, and an estimate of GPU memory, GPU minutes and disk.
The order (orchestrator, 2026-12-10, within PLAN's blocks): the pair n, p, p_med and their chaos twins (and mirrors)
in the primary strata first, coarse grids before fine; then swaps; then lobes; then the other ladder axes, the
secondary levels and readings; refinement is appended by the loop's rules; hero runs go to the host that holds
them. Amendments A-001 (M2 = M2b primary, M2a secondary), A-002 (A2 at M0 for R2, R3) and A-003 (X_tw, X_oval on
the bundle core) are applied.

Everything here is a numerics or declared-grid choice (PLAN §5); nothing reads a result.
"""
from __future__ import annotations

import math

try:
    from . import schema as S
except ImportError:
    import schema as S

AMENDMENTS = ["A-001", "A-002", "A-003", "A-004", "A-005"]
# A-005: p_med is n scaled by 0.14 % (s = 0.706838 vs 0.705865 fm, GOVERNING §5); the scaled-box p_med run takes the
# box with it, 4.0 x 0.706838 / 0.705865 fm, so that only Gamma/nu-free shape remains. One per control set and grid.
PMED_BOX = round(4.0 * 0.706838 / 0.705865, 6)          # 4.005514
X_TW_NOTE = ("X_tw changes the t = 0 vorticity by only 0.92 % (relative L2), about as much as going from 6 to 12 "
             "strands at the same twist (A-004): a null result is weak evidence")
H1B_SET = ["ddd", "uuu", "uud_lobe", "udd_lobe", "pi8", "b_rope", "b_gk", "b_eb", "b_quad", "b_obl"]   # GOVERNING §5
LOBE_EXTRA = ["uuu0", "n_tiltp", "n_tiltm", "p_tiltp", "p_tiltm", "n_lagp", "n_lagm", "p_lagp", "p_lagm"]
TOPOLOGY = ["ring1", "ring3", "tref_x1"]
MIRRORS = {"n": "n_bar", "p": "p_bar"}
SWAPS_BOTH = ["X_b", "X_b_R", "X_scale", "X_M"]           # seeds {0, 1}, both directions
SWAPS_BUNDLE = ["X_tw", "X_oval"]                          # A-003: on the 7-filament bundle core, seed 0
BOX = 4.0
U_MAX = 1.1                                                # c, A1 (PLAN §3 cost model)
RANK = {"m3e": 1, "mirror_test": 0, "gate": 0, "pair": 1, "n384": 2, "seeds256": 2.5, "swap": 3, "lobe": 4, "m2r2": 5, "rest": 6, "refine": 7, "survivor": 8,
        # older names, kept for refinement items and tests
        "ladder": 6, "levels": 6, "reading": 5, "hero": 2, "stretch": 6}


def horizon(stage, level):
    return {"S0": 5.0, "S1": 10.0 if level.startswith("M1") else S.T1, "S2": S.T2, "S3": S.T2, "S4": S.T3}[stage]


# SOLVER.md "Throughput and grid limits" (measured 2026-12-10): ms per step on tosh; cake is 2.5-3.5x slower
MS_TOSH = {96: 11.5, 144: 38, 192: 88, 216: 125, 256: 202, 384: 693}
GB = {96: 0.07, 144: 0.25, 192: 0.57, 216: 0.8, 256: 1.4, 384: 4.5}


def est(N, horizon_tau0, cfl=0.5, box=BOX, tier="sweep", precision="float32", level="M0r2000"):
    """(GPU memory GB, tosh GPU minutes, disk GB) for one run, for packing and the ETA only (nothing is chosen by
    it). Steps per tau0 ~ 0.9 N at M0 (CFL 0.5); M2 ~ 750 (N 144) or 1330 (N 192) at 2.2x the step cost. At M0
    Re 2000 a run stops 5 tau0 after the knot unties (~2.5 tau0, measured), so ~7.5 tau0 is charged."""
    ms = MS_TOSH.get(N, 88 * (N / 192) ** 3)
    if level.startswith("M2"):
        steps_per = 750 * (N / 144) ** 1.5
        ms *= 2.2
    else:
        steps_per = 0.9 * N * (0.5 / cfl)
    T = min(horizon_tau0, 7.5) if level == "M0r2000" else horizon_tau0
    gmin = 1.75 * steps_per * T * ms / 6e4 * (2 if precision == "float64" else 1)   # 1.75: measured run/GPU (3.3 min at 192)
    mem = GB.get(N, 85e-9 * N ** 3 + 0.4) * (1.5 if box > 4 else 1)
    disk = {"sweep": 0.2, "refine": 4.0, "hero": 35.0}[tier]
    return round(mem, 2), round(gmin, 1), disk


def item(cat, ic, st, N, seed, *, variant=None, control="none", pair_with=None, stage="S1", tier="sweep", cfl=0.5,
         box=BOX, precision="float32", build_id=None, host=None, why="", block=""):
    lv = st[0]
    T = horizon(stage, lv)
    mem, gmin, disk = est(N, T, cfl, box, tier, precision, lv)
    rid = S.run_id(ic, st, N, seed, variant)
    return {"run": rid, "category": cat, "rank": RANK[cat], "block": block, "ic": ic, "build_id": build_id or ic,
            "stratum": list(st), "N": N, "seed": seed, "variant": variant, "control": control, "pair_with": pair_with,
            "stage": stage, "tier": tier, "horizon_tau0": T, "cfl": cfl, "box_fm": box, "precision": precision,
            "device": "cpu" if precision == "float64" else "gpu", "host": host, "est_mem_gb": mem, "est_gpu_min": gmin,
            "est_disk_gb": disk, "needs": needs(st), "why": why, "amendments": AMENDMENTS}


def needs(st):
    """Capabilities the runner must have for a stratum: the AMT terms of a level, a reading."""
    lv, rd, am = st
    out = []
    if not lv.startswith("M0"):
        out.append(f"level:{lv}")
    if rd != "R1":
        out.append(f"reading:{rd}")
    if am != "A1":
        out.append(f"amp:{am}")
    return out


def pair_block(st, grids, seeds, chaos_seeds, cat="pair", block="Q1", stage="S1", host=None, tier="sweep", variant=None):
    out = []
    for N in grids:
        for s in seeds:
            for ic in ("p", "n", "p_med"):
                base = S.run_id(ic, st, N, s, variant)
                out.append(item(cat, ic, st, N, s, stage=stage, block=block, host=host, tier=tier, variant=variant,
                                why="the pair (PREREG §7.5 seeds)", pair_with=S.run_id("n", st, N, s, variant) if ic == "p_med" else None))
                if ic != "p_med" and s in chaos_seeds:
                    out.append(item(cat, ic, st, N, s, variant="+".join(filter(None, [variant, "chaos"])), control="chaos",
                                    pair_with=base, stage=stage, block=block, host=host, why="chaos twin (PREREG §7.1)"))
        if 0 in seeds and not variant:
            out.append(item(cat, "p_med", st, N, 0, variant=f"box{PMED_BOX}", control="pmed_scaled", box=PMED_BOX,
                            pair_with=S.run_id("n", st, N, 0), stage=stage, block=block, host=host,
                            why="A-005: p_med with its box scaled by 0.14 % (explains the negative control or not)"))
        if 0 in seeds:
            for ic in ("n", "p"):
                out.append(item(cat, MIRRORS[ic], st, N, 0, control="mirror", pair_with=S.run_id(ic, st, N, 0, variant), stage=stage,
                                block=block, host=host, variant=variant, why="mirror control (PREREG §7.4)"))
    return out


HOLD_VARIANTS = []                     # X_tw, X_oval released (A-004: 12-strand bundle), low priority


NIGHT_ORDER_NOTE = ("Queue order of 2026-12-10 ~21:00 EST (orchestrator), decided before any verdict existed: breadth first "
                    "and video data first. Order is not a PREREG matter; no item was added or dropped by any result.")


def _pin(items, host, cat):
    return [dict(x, host=host, category=cat, rank=RANK.get(cat, 6)) for x in items]


def queue_m0():
    """Two host-pinned lists (the orchestrator's night order, 2026-12-10 ~21:00 EST), then the rest for either host.
    A chaos twin, mirror or scaled-box p_med always sits on its partner's host (same list).

    tosh: 1 hero p, n at N 256 seed 1 (Re 2000 R1) · 2 the minimum control set at 256 (seeds 0-2, chaos twins, mirrors,
          scaled-box p_med) · 3 broad sweep at 192 seed 1, refine tier: base n, p (+ chaos) on tosh, every one-factor
          swap, every lobe combination (H1b set, ring1, ring3, tref_x1) · 4 p, n hero and p_med refine at 384 seed 1 ·
          light nuclides d2, he4 (box 6 fm, N 216, hero) · 5 every lobe combination at 256 seed 1 (all of them, by cost:
          PREREG's two finest grids; none is picked by its outcome) · 6 seeds 3-7 at 256, then Re 500 at 256
    cake: Re 2000 control sets at 144/192 seeds 0-2 · the same broad sweep at 144 · Re 500 control sets at 144/192 ·
          R2 (A1) p, n, p_med at 144/192 · seeds 3-7 at 192
    rest (either host): ladder axes, M2b, R2 A2, his levels, R3, t25."""
    P0, P1, P2 = S.PRIMARY
    R500 = ("M0r500", "R1", "A1")
    gates = []
    for ic in ("p", "n"):
        gates.append(item("gate", ic, P0, 96, 0, stage="S0", block="Q0", why="smoke: the whole pipeline (PLAN Q0)"))
        gates.append(item("gate", MIRRORS[ic], P0, 96, 0, control="mirror", pair_with=S.run_id(ic, P0, 96, 0), stage="S0",
                          block="Q0", why="mirror test (PLAN Q0)"))
    T, C, R = [], [], []
    # tosh 1: hero p, n at 256 seed 1 (plain ids: they are also seed 1 of the control set)
    T += [item("pair", ic, P0, 256, 1, tier="hero", block="night1", why="video data: hero tier at 256") for ic in ("p", "n")]
    # tosh 2: minimum control set at 256, seeds 0-2 (seed 1 of p, n is the hero run above)
    T += [x for x in pair_block(P0, [256], (0, 1, 2), (0, 1), block="night2") if x["run"] not in {y["run"] for y in T}]
    # tosh 3: broad sweep at 192 seed 1, refine tier
    sw = [item("pair", ic, P0, 192, 1, tier="refine", block="night3", why="base of the sweep (same host as its swaps)") for ic in ("n", "p")]
    sw += [item("pair", ic, P0, 192, 1, variant="chaos", control="chaos", pair_with=S.run_id(ic, P0, 192, 1), block="night3",
                why="chaos twin of the sweep base") for ic in ("n", "p")]
    for x in SWAPS_BOTH:
        for ic in ("n", "p"):
            sw.append(item("swap", ic, P0, 192, 1, variant=x, control=f"swap:{x}", pair_with=S.run_id(ic, P0, 192, 1), tier="refine",
                           build_id=f"{ic}:{x}", block="night3", why=f"null swap {x} (PREREG §7.3)"))
    for x in SWAPS_BUNDLE:
        for ic in ("n", "p"):
            sw.append(item("swap", ic, P0, 192, 1, variant="bundle", control="bundle", build_id=f"{ic}:bundle", tier="refine",
                           block="night3", why="12-strand bundle reference (A-003, A-004)"))
            sw.append(dict(item("swap", ic, P0, 192, 1, variant=x, control=f"swap:{x}", pair_with=S.run_id(ic, P0, 192, 1, "bundle"),
                                build_id=f"{ic}:{x}", tier="refine", block="night3", why=f"{x} on the 12-strand bundle core"),
                           note=X_TW_NOTE if x == "X_tw" else None))
    lobes = H1B_SET + TOPOLOGY
    sw += [item("lobe", ic, P0, 192, 1, tier="refine", block="night3", why="lobe combination (H1b set or topology control)") for ic in lobes]
    T += sw
    # tosh 4: 384 seed 1; then the light nuclides
    T += [item("n384", ic, P0, 384, 1, tier="hero" if ic != "p_med" else "refine", block="night4",
               pair_with=S.run_id("n", P0, 384, 1) if ic == "p_med" else None, why="the finest grid (and the videos)") for ic in ("p", "n", "p_med")]
    T += [item("n384", nu, P0, 216, 0, variant="box6", box=6.0, tier="hero", block="night4",
               why="light nuclide, his Module 02 placement (data/nuclides.json); box 6 fm, N 216 = 4.4 cells per sigma") for nu in ("d2", "he4")]
    # tosh 5: every lobe combination at 256 seed 1 (the two finest grids for its class), cheapest first
    l256 = [item("lobe", ic, P0, 256, 1, block="night5", why="lobe class at the second grid (PREREG §4)") for ic in lobes]
    T += sorted(l256, key=lambda x: x["est_gpu_min"])
    # tosh 6: seeds 3-7 at 256, then Re 500 at 256
    T += [item("seeds256", ic, P0, 256, s, block="night6", pair_with=S.run_id("n", P0, 256, s) if ic == "p_med" else None,
               why="8 seeds per kind") for s in range(3, 8) for ic in ("p", "n", "p_med")]
    T += pair_block(R500, [256], (0, 1, 2), (0, 1), block="night6")
    # cake
    taken = {x["run"] for x in T}
    C += [x for x in pair_block(P0, [144, 192], (0, 1, 2), (0, 1), block="cake1") if x["run"] not in taken]
    sw144 = [item("pair", ic, P0, 144, 1, block="cake2", why="base of the 144 sweep") for ic in ("n", "p")]
    for x in SWAPS_BOTH:
        for ic in ("n", "p"):
            sw144.append(item("swap", ic, P0, 144, 1, variant=x, control=f"swap:{x}", pair_with=S.run_id(ic, P0, 144, 1),
                              build_id=f"{ic}:{x}", block="cake2", why=f"null swap {x}"))
    for x in SWAPS_BUNDLE:
        for ic in ("n", "p"):
            sw144.append(item("swap", ic, P0, 144, 1, variant="bundle", control="bundle", build_id=f"{ic}:bundle", block="cake2",
                              why="12-strand bundle reference"))
            sw144.append(dict(item("swap", ic, P0, 144, 1, variant=x, control=f"swap:{x}", pair_with=S.run_id(ic, P0, 144, 1, "bundle"),
                                   build_id=f"{ic}:{x}", block="cake2", why=f"{x} on the bundle core"), note=X_TW_NOTE if x == "X_tw" else None))
    sw144 += [item("lobe", ic, P0, 144, 1, block="cake2", why="lobe combination at 144") for ic in lobes]
    C += [x for x in sw144 if x["run"] not in {y["run"] for y in C}]
    C += pair_block(R500, [144, 192], (0, 1, 2), (0, 1), block="cake3")
    C += pair_block(P2, [144, 192], (0, 1, 2), (0, 1), block="cake4")
    C += [item("refine", ic, P0, 192, s, block="cake5", pair_with=S.run_id("n", P0, 192, s) if ic == "p_med" else None,
               why="8 seeds per kind at 192") for s in range(3, 8) for ic in ("p", "n", "p_med")]
    # the rest, either host
    for ic in ("n", "p"):
        for cfl in (0.25, 0.125):
            R.append(item("rest", ic, P0, 192, 0, variant=f"cfl{cfl}", control="ladder:dt", pair_with=S.run_id(ic, P0, 192, 0),
                          cfl=cfl, host="cake", block="Q3", why="step ladder (on the host of its partner)"))
        R.append(item("rest", ic, P0, 256, 0, variant="box6", control="ladder:box", pair_with=S.run_id(ic, P0, 256, 0), box=6.0,
                      host="tosh", block="Q3", why="box 1.5x"))
        R.append(item("rest", ic, P0, 96, 0, variant="f64", control="ladder:precision", pair_with=S.run_id(ic, P0, 96, 0),
                      precision="float64", host="cake", block="Q3", why="float64 precision control on CPU"))
        for sg in ("0.75", "1.5"):
            R.append(item("rest", ic, P0, 192, 0, variant=f"sig{sg}", control=f"ladder:sigma{sg}", pair_with=S.run_id(ic, P0, 192, 0),
                          host="cake", block="Q3", why="core sigma/r_t"))
        R.append(item("rest", ic, P0, 192, 0, variant="dealias_alt", control="ladder:dealias", pair_with=S.run_id(ic, P0, 192, 0),
                      host="cake", block="Q3", why="alternative dealias"))
    R += pair_block(P1, [144, 192], (0, 1, 2), (0, 1), cat="rest", block="Q2")
    R += pair_block(("M0r2000", "R2", "A2"), [144, 192], (0, 1, 2), (0, 1), cat="rest", block="Q7")
    for ic in ("n", "p"):
        R.append(item("rest", ic, P2, 192, 0, variant="X_sgn", control="swap:X_sgn", pair_with=S.run_id(ic, P2, 192, 0), host="cake",
                      build_id=f"{ic}:X_sgn", block="Q7", why="X_sgn under R2"))
    for st in [("M1", "R1", "A1"), ("M1", "R1", "A2"), ("M1b", "R1", "A1"), ("M1b", "R1", "A2"), ("M2b", "R1", "A2")]:
        R += pair_block(st, [144], (0, 1), (0,), cat="rest", block="Q2")
    for ic in ("n", "p"):
        R.append(item("rest", ic, ("M2a", "R1", "A1"), 216, 0, box=6.0, block="Q2", why="M2a (A-001), box 6 fm"))
    R += pair_block(("M0r2000", "R3", "A1"), [144], (0,), (), cat="rest", block="Q10")
    R.append(item("rest", "t25", P0, 192, 0, block="Q10", why="five lobes (stretch)"))
    # 2026-12-11 ~02:10: the mirror precision test first (cheap): f64 mirrors and chaos twins at N 96, on the host of
    # their partners (Re 2000 f64 n, p ran on cake; f32 p, p_bar on tosh and n, n_bar on cake); Re 500 all on tosh.
    MT, MC = [], []
    for ic in ("n", "p"):
        MC.append(item("mirror_test", MIRRORS[ic], P0, 96, 0, variant="f64", control="mirror", precision="float64",
                       pair_with=S.run_id(ic, P0, 96, 0, "f64"), stage="S0", block="mtest", why="mirror precision test"))
        MC.append(item("mirror_test", ic, P0, 96, 0, variant="f64+chaos", control="chaos", precision="float64",
                       pair_with=S.run_id(ic, P0, 96, 0, "f64"), stage="S0", block="mtest", why="float64 chaos twin"))
        (MT if ic == "p" else MC).append(item("mirror_test", ic, P0, 96, 0, variant="chaos", control="chaos",
                                              pair_with=S.run_id(ic, P0, 96, 0), stage="S0", block="mtest", why="float32 chaos twin at N 96"))
        for var, prec in ((None, "float32"), ("f64", "float64")):
            MT.append(item("mirror_test", ic, R500, 96, 0, variant=var, precision=prec, stage="S0", block="mtest",
                           control="none" if var is None else "ladder:precision",
                           pair_with=None if var is None else S.run_id(ic, R500, 96, 0), why="mirror precision test (Re 500)"))
            MT.append(item("mirror_test", MIRRORS[ic], R500, 96, 0, variant=var, precision=prec, control="mirror", stage="S0",
                           block="mtest", pair_with=S.run_id(ic, R500, 96, 0, var), why="mirror precision test (Re 500)"))
            MT.append(item("mirror_test", ic, R500, 96, 0, variant="+".join(filter(None, [var, "chaos"])), precision=prec, control="chaos",
                           stage="S0", block="mtest", pair_with=S.run_id(ic, R500, 96, 0, var), why="chaos twin (Re 500)"))
    T = MT + T
    C = MC + C
    # 2026-12-11 (orchestrator, after the false invalidation): the ~6 h left. tosh: swaps at 192 s1 (with their base
    # and its chaos twin) -> lobes + ring + flipped crossing at 192 s1 -> d2, he4 hero -> p, n at 384 s1 -> p_med at
    # 256 and 384 -> lobes at 256 -> the rest of tosh's list. cake: swaps and lobes at 144 first, then the control
    # sets (Re 2000, Re 500); R2 and extra seeds last. Decided before any verdict; no item added or dropped.
    def take(lst, pred):
        a_ = [x for x in lst if pred(x)]
        return a_, [x for x in lst if not pred(x)]
    mt_, T = take(T, lambda x: x["block"] == "mtest")
    first, T = take(T, lambda x: x["block"] == "night3" and x["category"] in ("pair", "swap"))
    lob, T = take(T, lambda x: x["block"] == "night3" and x["category"] == "lobe")
    nuc, T = take(T, lambda x: x["ic"] in ("d2", "he4"))
    big, T = take(T, lambda x: x["N"] == 384 and x["ic"] in ("p", "n"))
    pm, T = take(T, lambda x: x["ic"] == "p_med" and (x["N"] == 384 or (x["N"] == 256 and x["block"] == "night2")))
    l256, T = take(T, lambda x: x["block"] == "night5")
    # 2026-12-11 06:30 (orchestrator): n then p at 384 first (they decide whether the lifetime order holds at the
    # finest grid), lighter recording (refine), resumed from their checkpoints on tosh, else fresh on cake; then the
    # 1.5x box control for n and p; then p_med at 384. Decided from memory limits and missing controls, not results.
    big = [dict(x, tier="refine", fallback_host="cake") for x in sorted(big, key=lambda x: x["ic"] != "n")]
    pm = [dict(x, fallback_host="cake") if x["N"] == 384 else x for x in pm]
    box, R = take(R, lambda x: x.get("variant") == "box6" and x["ic"] in ("n", "p"))
    T = big + box + mt_ + first + lob + nuc + pm + l256 + T
    mc_, C = take(C, lambda x: x["block"] == "mtest")
    c144, C = take(C, lambda x: x["block"] == "cake2")
    late, C = take(C, lambda x: x["block"] in ("cake4", "cake5"))
    C = mc_ + c144 + C + late
    out, seen = [], set()
    for host, lst in (("any", gates), ("tosh", T), ("cake", C), ("any", R)):
        for x in lst:
            if x["run"] in seen:
                continue
            seen.add(x["run"])
            if host != "any":
                x = dict(x, host=host)
            x.setdefault("hold", None)
            out.append(x)
    # a control (chaos twin, mirror, scaled-box p_med, swap) without a pinned host follows its partner's
    hosts = {x["run"]: x.get("host") for x in out}
    for x in out:
        if x.get("host") is None and x.get("pair_with") in hosts and hosts[x["pair_with"]]:
            x["host"] = hosts[x["pair_with"]]
    for i, x in enumerate(out):
        x["prio"] = i
    return out


# --------------------------------------------------------------------------------------------------------------------
# 2026-12-11 (the user, via the orchestrator): "Who cares about plain fluid? We only care about the asymmetric metric
# tensor fluid." M0 (Navier-Stokes with our Re) is held (a scheduling hold, not an exclusion; finished data is kept);
# his elastic medium M3e (A-006, elastic/m3e.py with the campaign's unmodified run.py) goes first on both hosts; M1, M1b
# and M2 (his viscosity laws) stay, after M3e.
CAKE_RUNS_M3E = True                   # set True once elastic/m3e.py runs on MPS (its energy sum calls .double())
M3E = ("M3e", "R1", "A2")
M3E_A1 = ("M3e", "R1", "A1")           # the speed pair: n, p at Gamma = h/M beside A2 (stress test; void if det C < 1 on > 0.1 % of the volume)
M3E_NOTE = ("A1 is outside his compliance law (the wall speed exceeds v_s): a stress test, not a result. A run whose det C "
            "falls below 0.99 on more than 0.1 % of the volume at any time is void (A-006 follow-up, 2026-12-11)")


def est_m3e(N, tier="sweep"):
    """tosh minutes (measured 2026-12-11: N 144 ~2.5, N 192 ~6-13 hero); cake is ~3x slower"""
    return round(2.5 * (N / 144) ** 4.2 * (1.5 if tier == "hero" else 1), 1)


def m3e_item(ic, st, N, seed, **kw):
    x = item("m3e", ic, st, N, seed, **kw)
    x.update(runner="m3e", cfl=0.4, horizon_tau0=10.0, stage="S1", est_gpu_min=est_m3e(N, kw.get("tier", "sweep")),
             est_mem_gb=round(x["est_mem_gb"] * 3, 2))
    if st == M3E_A1:
        x["note"] = M3E_NOTE
    return x


def m3e_control_set(N, host, tier="refine", seeds=(0, 1, 2), st=M3E):
    out = []
    for s in seeds:
        for ic in ("n", "p", "p_med"):
            base = S.run_id(ic, st, N, s)
            out.append(m3e_item(ic, st, N, s, host=host, tier=tier, block="m3e-ctrl",
                                pair_with=S.run_id("n", st, N, s) if ic == "p_med" else None, why="M3e control set"))
            if ic != "p_med" and s in (0, 1):
                out.append(m3e_item(ic, st, N, s, variant="chaos", control="chaos", pair_with=base, host=host, tier=tier,
                                    block="m3e-ctrl", why="chaos twin"))
    for ic in ("n", "p"):
        out.append(m3e_item(MIRRORS[ic], st, N, 0, control="mirror", pair_with=S.run_id(ic, st, N, 0), host=host, tier=tier,
                            block="m3e-ctrl", why="mirror"))
    out.append(m3e_item("p_med", st, N, 0, variant=f"box{PMED_BOX}", control="pmed_scaled", box=PMED_BOX, pair_with=S.run_id("n", st, N, 0),
                        host=host, tier=tier, block="m3e-ctrl", why="A-005/A-007 scaled-box p_med"))
    return out


def m3e_swaps(N, host, tier="refine", seed=0, st=M3E):
    out = []
    for x in SWAPS_BOTH:
        for ic in ("n", "p"):
            out.append(m3e_item(ic, st, N, seed, variant=x, control=f"swap:{x}", pair_with=S.run_id(ic, st, N, seed), build_id=f"{ic}:{x}",
                                host=host, tier=tier, block="m3e-swap", why=f"null swap {x}"))
    for x in SWAPS_BUNDLE:
        for ic in ("n", "p"):
            out.append(m3e_item(ic, st, N, seed, variant="bundle", control="bundle", build_id=f"{ic}:bundle", host=host, tier=tier,
                                block="m3e-swap", why="12-strand bundle reference"))
            out.append(dict(m3e_item(ic, st, N, seed, variant=x, control=f"swap:{x}", pair_with=S.run_id(ic, st, N, seed, "bundle"),
                                     build_id=f"{ic}:{x}", host=host, tier=tier, block="m3e-swap", why=f"{x} on the bundle core"),
                            note=X_TW_NOTE if x == "X_tw" else None))
    return out


def queue():
    """The user's direction of 2026-12-11: his elastic medium first. Both hosts work M3e: cake at N 144, tosh at 192 (and
    the nuclides, the 6 fm box and the speed pair at 192/256); within a host: control set, swaps, lobes, then the rest.
    M1/M1b/M2 after M3e; every M0 item is held (hold, not exclusion)."""
    old = queue_m0()
    T = (m3e_control_set(192, "tosh") + m3e_swaps(192, "tosh", seed=0)
         + [m3e_item(ic, M3E, 192, 0, host="tosh", tier="refine", block="m3e-lobe", why="lobe combination (H1b set or topology control)")
            for ic in H1B_SET + TOPOLOGY]
         + [m3e_item(nu, M3E, 216, 0, variant="box6", box=6.0, host="tosh", tier="hero", block="m3e-nuc",
                     why="light nuclide, his Module 02 placement; box 6 fm, N 216") for nu in ("d2", "he4")]
         + [m3e_item(ic, M3E_A1, 192, 0, host="tosh", tier="refine", block="m3e-speed",
                     why="speed pair: Gamma = h/M beside A2 (stress test)", pair_with=None) for ic in ("n", "p")]
         + [m3e_item(ic, M3E, 256, 0, variant="box6", box=6.0, control="ladder:box", pair_with=S.run_id(ic, M3E, 192, 0), host="tosh",
                     tier="refine", block="m3e-box", why="1.5x box control (N 256, 5.2 cells per sigma)") for ic in ("n", "p")])
    C = (m3e_control_set(144, "cake") + m3e_swaps(144, "cake", seed=0)
         + [m3e_item(ic, M3E, 144, 0, host="cake", tier="refine", block="m3e-lobe", why="lobe combination at 144") for ic in H1B_SET + TOPOLOGY]
         + [m3e_item(ic, M3E_A1, 144, 0, host="cake", tier="refine", block="m3e-speed", why="speed pair at 144 (stress test)") for ic in ("n", "p")])
    # the A-006 seed-0 bases at N 144 ran on tosh: anything compared with them stays on tosh (one host per comparison)
    C = [dict(x, host="tosh") if (x.get("pair_with") or "").endswith(".N144.s0") and x["stratum"][0] == "M3e" else x for x in C]
    if not CAKE_RUNS_M3E:                      # elastic/m3e.py needs float64 sums that MPS lacks (2026-12-11): all of M3e on tosh
        C = [dict(x, host="tosh") for x in C]
    gates = [x for x in old if x["category"] == "gate"]
    rest, seen, out = [], set(), []
    for x in old:
        if x["category"] == "gate":
            continue
        lvl = x["stratum"][0]
        y = dict(x)
        if lvl.startswith(("M2", "M3")) and lvl != "M3e":
            y["hold"] = ("held 2026-12-12 (no-fudge rule): the M2 throttle carries a viscosity floor (terms.FLOOR) that hides the "
                         "alpha_s^2 <= 0 singularity; strict mode stops such runs as unresolved. A hold, not an exclusion")
        elif lvl.startswith("M0"):
            y["hold"] = "held 2026-12-11: plain Navier-Stokes (the user: only the AMT fluid matters); a hold, not an exclusion"
        rest.append(y)
    for x in T + C + rest:
        if x["run"] in seen:
            continue
        seen.add(x["run"])
        x.setdefault("hold", None)
        out.append(x)
    for i, x in enumerate(out):
        x["prio"] = i
    return out
