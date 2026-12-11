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

AMENDMENTS = ["A-001", "A-002", "A-003"]
H1B_SET = ["ddd", "uuu", "uud_lobe", "udd_lobe", "pi8", "b_rope", "b_gk", "b_eb", "b_quad", "b_obl"]   # GOVERNING §5
LOBE_EXTRA = ["uuu0", "n_tiltp", "n_tiltm", "p_tiltp", "p_tiltm", "n_lagp", "n_lagm", "p_lagp", "p_lagm"]
TOPOLOGY = ["ring1", "ring3", "tref_x1"]
MIRRORS = {"n": "n_bar", "p": "p_bar"}
SWAPS_BOTH = ["X_b", "X_b_R", "X_scale", "X_M"]           # seeds {0, 1}, both directions
SWAPS_BUNDLE = ["X_tw", "X_oval"]                          # A-003: on the 7-filament bundle core, seed 0
BOX = 4.0
U_MAX = 1.1                                                # c, A1 (PLAN §3 cost model)
RANK = {"gate": 0, "pair": 1, "swap": 2, "lobe": 3, "ladder": 4, "levels": 5, "reading": 6, "refine": 7, "hero": 8,
        "survivor": 9, "stretch": 10}


def horizon(stage, level):
    return {"S0": 5.0, "S1": 10.0 if level.startswith("M1") else S.T1, "S2": S.T2, "S3": S.T2, "S4": S.T3}[stage]


def est(N, horizon_tau0, cfl=0.5, box=BOX, tier="sweep", precision="float32", s_per_step_192=0.3):
    """(GPU memory GB, GPU minutes, disk GB): PLAN §3's cost model and §7's volumes; replaced by measured
    throughput when the loop has it (campaign.json `throughput`)."""
    steps = horizon_tau0 * S.TAU0 * U_MAX * N / (cfl * box)
    sps = s_per_step_192 * (N / 192) ** 3 * math.log(N) / math.log(192)
    mem = 85e-9 * N ** 3 * (2 if precision == "float64" else 1) + 0.4
    disk = {"sweep": 0.2, "refine": 4.0, "hero": 35.0}[tier]
    return round(mem, 2), round(steps * sps / 60, 1), disk


def item(cat, ic, st, N, seed, *, variant=None, control="none", pair_with=None, stage="S1", tier="sweep", cfl=0.5,
         box=BOX, precision="float32", build_id=None, host=None, why="", block=""):
    lv = st[0]
    T = horizon(stage, lv)
    mem, gmin, disk = est(N, T, cfl, box, tier, precision)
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


def pair_block(st, grids, seeds, chaos_seeds, cat="pair", block="Q1", stage="S1"):
    out = []
    for N in grids:
        for s in seeds:
            for ic in ("p", "n", "p_med"):
                base = S.run_id(ic, st, N, s)
                out.append(item(cat, ic, st, N, s, stage=stage, block=block, why="the pair (PREREG §7.5 seeds)",
                                pair_with=S.run_id("n", st, N, s) if ic == "p_med" else None))
                if ic != "p_med" and s in chaos_seeds:
                    out.append(item(cat, ic, st, N, s, variant="chaos", control="chaos", pair_with=base, stage=stage,
                                    block=block, why="chaos twin (PREREG §7.1)"))
        for ic in ("n", "p"):
            out.append(item(cat, MIRRORS[ic], st, N, 0, control="mirror", pair_with=S.run_id(ic, st, N, 0), stage=stage,
                            block=block, why="mirror control (PREREG §7.4)"))
    return out


def queue():
    """The whole declared queue, sorted by (rank, primary order, N, seed): the loop's static plan."""
    P0, P1, P2 = S.PRIMARY                 # (M0r2000,R1,A1), (M2b,R1,A1), (M0r2000,R2,A1)
    q = []
    # Q0 gates: smoke p and n at N 96 (S0), and the mirror test there
    for ic in ("p", "n"):
        q.append(item("gate", ic, P0, 96, 0, stage="S0", block="Q0", why="smoke: the whole pipeline (PLAN Q0)"))
        q.append(item("gate", MIRRORS[ic], P0, 96, 0, control="mirror", pair_with=S.run_id(ic, P0, 96, 0), stage="S0",
                      block="Q0", why="mirror test (PLAN Q0)"))
    # the pair in the primary strata, coarse before fine (Q1, Q3 grids, Q2's M2b, Q7's R2 A1)
    for st in (P0, P1, P2):
        q += pair_block(st, S.LADDER_GRIDS, (0, 1, 2), (0, 1), block="Q1/Q3")
    # Q4 swaps, primary stratum
    for x in SWAPS_BOTH:
        for s in (0, 1):
            for ic in ("n", "p"):
                q.append(item("swap", ic, P0, 192, s, variant=x, control=f"swap:{x}", pair_with=S.run_id(ic, P0, 192, s),
                              build_id=f"{ic}:{x}", block="Q4", why=f"null swap {x} (PREREG §7.3)"))
    for x in SWAPS_BUNDLE:
        for ic in ("n", "p"):
            q.append(item("swap", ic, P0, 192, 0, variant=x, control=f"swap:{x}", pair_with=S.run_id(ic, P0, 192, 0, "bundle"),
                          build_id=f"{ic}:{x}", block="Q4", why=f"{x} on the bundle core (A-003)"))
            q.append(item("swap", ic, P0, 192, 0, variant="bundle", control="bundle", build_id=f"{ic}:bundle", block="Q4",
                          why="bundle-core reference for X_tw, X_oval (A-003)"))
    # Q5 lobes: primary stratum seeds {0,1}; extras seed 0; then M1 and M2b seed 0
    for N in (192,):
        for ic in H1B_SET:
            for s in (0, 1):
                q.append(item("lobe", ic, P0, N, s, block="Q5", why="H1b set (GOVERNING §5)"))
        for ic in LOBE_EXTRA + TOPOLOGY:
            q.append(item("lobe", ic, P0, N, 0, block="Q5", why="reported beside the H1b set / topology control"))
    for st in (("M1", "R1", "A1"), P1):
        for ic in H1B_SET + LOBE_EXTRA + TOPOLOGY:
            q.append(item("lobe", ic, st, 144, 0, block="Q5", why="lobe list at his levels (PLAN Q5)"))
    # Q3 other ladder axes (primary stratum, n and p seed 0)
    for ic in ("n", "p"):
        base = S.run_id(ic, P0, 192, 0)
        for cfl in (0.25, 0.125):
            q.append(item("ladder", ic, P0, 192, 0, variant=f"cfl{cfl}", control="ladder:dt", pair_with=base, cfl=cfl, block="Q3", why="step ladder"))
        q.append(item("ladder", ic, P0, 192, 0, variant="box6", control="ladder:box", pair_with=base, box=6.0, block="Q3", why="box 1.5x"))
        q.append(item("ladder", ic, P0, 96, 0, variant="f64", control="ladder:precision", pair_with=S.run_id(ic, P0, 96, 0),
                      precision="float64", block="Q3", host="cake", why="float64 precision control on CPU"))
        for sg in ("0.75", "1.5"):
            q.append(item("ladder", ic, P0, 192, 0, variant=f"sig{sg}", control=f"ladder:sigma{sg}", pair_with=base, block="Q3", why="core sigma/r_t"))
        q.append(item("ladder", ic, P0, 192, 0, variant="dealias_alt", control="ladder:dealias", pair_with=base, block="Q3", why="alternative dealias"))
    # Q2 his levels, R1 (secondary strata): M1, M1b, M2b A2, M2a
    for st in [("M1", "R1", "A1"), ("M1", "R1", "A2"), ("M1b", "R1", "A1"), ("M1b", "R1", "A2"), ("M2b", "R1", "A2")]:
        q += pair_block(st, [144], (0, 1), (0,), cat="levels", block="Q2")
    for ic in ("n", "p"):
        q.append(item("levels", ic, ("M2a", "R1", "A1"), 216, 0, box=6.0, block="Q2", why="M2a (A-001), box 6 fm"))
    # Q7 reading R2: A2 (A-002), X_sgn, X_tw
    q += pair_block(("M0r2000", "R2", "A2"), [192], (0, 1), (0, 1), cat="reading", block="Q7")
    for x in ("X_sgn", "X_tw"):
        for ic in ("n", "p"):
            q.append(item("reading", ic, P2, 192, 0, variant=x, control=f"swap:{x}", pair_with=S.run_id(ic, P2, 192, 0),
                          build_id=f"{ic}:{x}", block="Q7", why=f"{x} under R2"))
    # Q8 hero runs (cake): n, p, p_med at 384; n, p at 512; then n, p at M2b
    for ic, N, st in [("n", 384, P0), ("p", 384, P0), ("p_med", 384, P0), ("n", 512, P0), ("p", 512, P0), ("n", 384, P1), ("p", 384, P1)]:
        q.append(item("hero", ic, st, N, 0, variant="hero", stage="S3", tier="hero", host="cake", block="Q8", why="hero run (PLAN Q8)"))
    # Q10 stretch
    for st in [("M0r500", "R1", "A1"), ("M0r2000", "R3", "A1")]:
        q += pair_block(st, [144], (0,), (), cat="stretch", block="Q10")
    q.append(item("stretch", "t25", P0, 192, 0, block="Q10", why="five lobes (stretch)"))
    seen, out = set(), []
    order = {tuple(s): i for i, s in enumerate(S.PRIMARY)}
    for it in sorted(q, key=lambda x: (x["rank"], order.get(tuple(x["stratum"]), 9), x["N"], x["seed"])):
        if it["run"] not in seen:
            seen.add(it["run"])
            out.append(it)
    for i, it in enumerate(out):
        it["prio"] = i
    return out
