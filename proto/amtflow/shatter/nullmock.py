#!/usr/bin/env python3
"""The selection null of SHATTER-NULL.md (frozen design, sections 1-4): mock catalogues through the species rule of COLLIDER-PLAN section 3.
No physics; mock dev targets only (never H1-H7).

    python shatter/nullmock.py run PROCS [NCAT_SCALE]     -> receipts/nullmock.json  (NCAT_SCALE 1 = the frozen 1000/500 per setting)
    python shatter/nullmock.py test                       known answers of the selection code itself"""
import json
import math
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

HERE = Path(__file__).resolve().parent
TOL = math.log(1.05)
FAMS = ["G1", "G2", "G12", "G3", "G3", "G3", "G4", "G5"] + ["G6"] * 6                    # 14 family settings, as razors2d.CELLS
MACH = (0.1, 0.3, 0.6, 0.9, 1.2)
SCALES = (0.01, 0.1, 1.0, 10.0, 100.0)
CELLS = [(k, (M if FAMS[k] != "G6" else 0.0), s) for k in range(14) for M in (MACH if FAMS[k] != "G6" else (0.0,)) for s in SCALES]   # 230
NV, GRIDS = 4, (128, 256)
FAMILY = dict(a=3.0, s=0.08, g=1.0, M=2.0)
COLS = [0, 3] if os.environ.get("NULL_FEATURES") == "2" else [0, 1, 2, 3]          # amendment N-1: a 2D run measures size and mass only
SALT = [2] if os.environ.get("NULL_FEATURES") == "2" else []


def catalogue(rng, lam, q=0.0):
    """-> structured rows, one per (structure, grid, limiter) that is catalogued: columns v, cell, block, grid, lim, status, feats(4), sid"""
    rows = []; sid = 0
    for v in range(NV):
        for c, (k, M, l) in enumerate(CELLS):
            det = FAMS[k] == "G6"
            base = {}
            for b in range(2):
                src = 0 if det else b                                                  # a deterministic start: both blocks are the same start
                if src not in base:
                    n = rng.poisson(lam); st = []
                    for _ in range(n):
                        f = np.array([math.log(l) + rng.uniform(-1.5, 0) * math.log(10), math.log(0.1) + rng.normal(0, 0.5), rng.normal(0, 0.3), rng.normal(0, 1)])
                        u = rng.random(); status = 0 if u < 0.3 else (1 if u < 0.4 else 2)   # persistent, censored, dead
                        st.append((f, status, 0)); 
                    if q and v == 0 and FAMILY["a"] < 2 * l and rng.random() < q:
                        f = np.log([FAMILY["a"], FAMILY["s"], FAMILY["g"], FAMILY["M"]]) + rng.normal(0, 0.005, 4)
                        st.append((f, 0 if rng.random() < 0.8 else 2, 1))
                    base[src] = [(f, s_, fam, sid + i) for i, (f, s_, fam) in enumerate(st)]; sid += len(st)
                for f, status, fam, i in base[src]:
                    jg = rng.normal(0, 0.01, 4) if True else 0
                    for gi, N in enumerate(GRIDS):
                        dx = 8 * l / N; cells = math.exp(f[0]) / dx
                        if cells < 4 or math.exp(f[0]) >= 4 * l:                          # floor; a void wider than the box is not one
                            continue
                        st_g = status if gi == 0 or rng.random() > 0.1 else (2 if status == 0 else status)
                        for m in range(2):
                            ff = f + (jg if gi else 0) + (rng.normal(0, 0.02, 4) if m == 0 else 0)
                            rows.append((v, c, b, gi, m, st_g, *ff, i, fam))
    dt = [("v", "i4"), ("c", "i4"), ("b", "i4"), ("g", "i4"), ("m", "i4"), ("status", "i4"), ("la", "f8"), ("ls", "f8"), ("lg", "f8"), ("lM", "f8"), ("sid", "i8"), ("fam", "i4")]
    return np.array(rows, dtype=dt)


def neighbours(F):
    D = np.ones((len(F), len(F)), bool)
    for q in range(F.shape[1]):
        D &= np.abs(F[:, q, None] - F[None, :, q]) <= TOL
    return D


def clusters(F, how="greedy"):
    """index lists. greedy: densest +-5 % box, then members within 5 % of that group's median (frozen primary); linkage: chained"""
    if len(F) < 3:
        return []
    D = neighbours(F)
    if how == "linkage":
        n, lab = connected_components(csr_matrix(D), directed=False)
        return [np.nonzero(lab == k)[0] for k in range(n) if (lab == k).sum() >= 3]
    left = np.ones(len(F), bool); out = []
    while True:
        cnt = (D & left[None, :]).sum(1) * left
        s = int(np.argmax(cnt))
        if cnt[s] < 3:
            return out
        grp = np.nonzero(D[s] & left)[0]; med = np.median(F[grp], 0)
        mem = np.nonzero(left & (np.abs(F - med) <= TOL).all(1))[0]
        if len(mem) < 3:
            left[s] = False; continue
        out.append(mem); left[mem] = False


def species_ok(R, strict=True):
    """the recurrence rule of COLLIDER-PLAN section 3 on one cluster's rows"""
    fams = {FAMS[CELLS[c][0]] for c in R["c"]}; machs = {CELLS[c][1] for c in R["c"]}
    if strict:
        starts = {(c, 0 if FAMS[CELLS[c][0]] == "G6" else b) for c, b in zip(R["c"], R["b"])}
        blocks = {b for c, b in zip(R["c"], R["b"]) if FAMS[CELLS[c][0]] != "G6"} | ({0} if any(FAMS[CELLS[c][0]] == "G6" for c in R["c"]) else set())
        n = len(starts)
    else:
        n = len({(c, b, g, m) for c, b, g, m in zip(R["c"], R["b"], R["g"], R["m"])}); blocks = set(R["b"].tolist())
    return n >= 3 and len(fams) >= 2 and len(machs) >= 2 and len(blocks) >= 2 and len(set(R["g"].tolist())) == 2 and len(set(R["m"].tolist())) == 2


def species(cat, how="greedy", strict=True):
    """per variant: list of species medians (persistent rows only)"""
    out = {}
    for v in range(NV):
        R = cat[(cat["v"] == v) & (cat["status"] == 0)]
        F = np.stack([R["la"], R["ls"], R["lg"], R["lM"]], 1)[:, COLS] if len(R) else np.zeros((0, len(COLS)))
        sp = []
        for idx in clusters(F, how):
            if species_ok(R[idx], strict):
                med = np.full(4, np.nan); med[COLS] = np.median(F[idx], 0)
                sp.append(dict(med=med, n=len(idx), family=float(R["fam"][idx].mean())))
        out[v] = sp
    return out


def score(sp, T):
    """hits of the 4 mock targets (size, spin, moment, mass ratio), and with one free length factor"""
    if not sp:
        return 0, 0
    M = np.array([s["med"] for s in sp])
    h = [bool((np.abs(M[:, q] - T[q]) <= TOL).any()) for q in range(3)]                  # nan (a feature not measured) never hits
    h.append(bool(any(abs(M[i, 3] - M[j, 3] - T[3]) <= TOL for i in range(len(M)) for j in range(len(M)) if i != j)))
    return sum(h), 1 + sum(h[1:])                                                      # a free length factor buys the size target


def subset(cat, rng, mode):
    """full design, the adaptive replay (section 4), or a cost-matched random draw of runs"""
    if mode == "full":
        return cat, NV * len(CELLS) * 8
    hit1 = {(v, c) for v, c, b, g, m, s in zip(cat["v"], cat["c"], cat["b"], cat["g"], cat["m"], cat["status"]) if b == 0 and g == 0 and m == 1 and s == 0}
    allvc = [(v, c) for v in range(NV) for c in range(len(CELLS))]
    rest = [x for x in allvc if x not in hit1]; extra = int(math.ceil(0.1 * len(hit1)))
    pick = set(hit1) | {rest[i] for i in rng.choice(len(rest), min(extra, len(rest)), replace=False)}
    n_runs = len(allvc) + 7 * len(pick)
    keep_ad = np.array([(b == 0 and g == 0 and m == 1) or (v, c) in pick for v, c, b, g, m in zip(cat["v"], cat["c"], cat["b"], cat["g"], cat["m"])], bool)
    if mode == "adaptive":
        return cat[keep_ad], n_runs
    design = [(v, c, b, g, m) for v in range(NV) for c in range(len(CELLS)) for b in range(2) for g in range(2) for m in range(2)]
    chosen = {design[i] for i in rng.choice(len(design), n_runs, replace=False)}
    keep = np.array([(v, c, b, g, m) in chosen for v, c, b, g, m in zip(cat["v"], cat["c"], cat["b"], cat["g"], cat["m"])], bool)
    return cat[keep], n_runs


def one(a):
    kind, idx, par, n = a
    rng = np.random.default_rng([2026, 1212, kind, idx, n] + SALT)
    cat = catalogue(rng, par if kind == 0 else 1.0, 0.0 if kind == 0 else par)
    T = np.array([math.log(10) * rng.uniform(-2, math.log10(300)), math.log(10) * rng.uniform(-2, 0), math.log(rng.uniform(0.5, 2)), math.log(10) * rng.uniform(math.log10(2), 3)])
    res = {}
    for mode in ("full", "adaptive", "random"):
        sub, nr = subset(cat, rng, mode)
        for how, strict in (("greedy", True), ("greedy", False), ("linkage", True)):
            sp = species(sub, how, strict); key = f"{mode}|{how}|{'strict' if strict else 'loose'}"
            null_sp = {v: [s for s in sp[v] if s["family"] < 0.5] for v in sp}                  # species not made of the planted family
            best = max(score(null_sp[v], T)[0] for v in sp); best_free = max(score(null_sp[v], T)[1] for v in sp)
            res[key] = dict(runs=nr, rows=len(sub), false_species=sum(len(x) for x in null_sp.values()), any_false=any(null_sp.values()),
                            found_family=any(s["family"] >= 0.5 and np.all(np.abs(s["med"] - np.log(list(FAMILY.values())))[COLS] <= TOL) for s in sp[0]),
                            best=best, best_free=best_free)
    return dict(kind=kind, idx=idx, par=par, n=n, rows=len(cat), res=res)


def test():
    ok = True
    def t(name, c):
        nonlocal ok
        ok &= bool(c); print("ok  " if c else "FAIL", name)
    F = np.log(np.array([[1, 1, 1, 1], [1.02, 1, 1, 1], [0.99, 1.01, 1, 1], [2, 1, 1, 1], [2.04, 1, 1, 1], [3, 1, 1, 1]]))
    t("greedy: three within 5 % make one cluster; a pair does not", [sorted(x.tolist()) for x in clusters(F)] == [[0, 1, 2]])
    ch = np.log(np.array([[1.04 ** k, 1, 1, 1] for k in range(12)]))
    t("linkage chains a 4 %-step ladder into one cluster spanning 60 %; greedy does not", len(clusters(ch, "linkage")) == 1 and all(np.ptp(ch[x, 0]) <= 2 * TOL for x in clusters(ch)))
    def rows(spec):
        dt = [("v", "i4"), ("c", "i4"), ("b", "i4"), ("g", "i4"), ("m", "i4")]
        return np.array(spec, dtype=dt)
    c1 = CELLS.index((0, 0.1, 1.0)); c2 = CELLS.index((1, 0.3, 1.0)); g6 = CELLS.index((8, 0.0, 1.0))
    full = [(0, c, b, g, m) for c, b in ((c1, 0), (c2, 1), (c1, 1)) for g in (0, 1) for m in (0, 1)]
    t("species: 3 starts, 2 families, 2 Mach, 2 blocks, both grids and limiters", species_ok(rows(full)))
    t("species: one start at 2 grids x 2 limiters x 2 blocks is not 3 starts (strict); is 8 runs (loose)",
      not species_ok(rows([(0, c1, b, g, m) for b in (0, 1) for g in (0, 1) for m in (0, 1)])) and not species_ok(rows([(0, c1, b, g, m) for b in (0, 1) for g in (0, 1) for m in (0, 1)]), False))
    t("species: a deterministic G6 start in both blocks counts once and gives one block",
      not species_ok(rows([(0, c, b, g, m) for c, b in ((g6, 0), (g6, 1), (c1, 0), (c2, 0)) for g in (0, 1) for m in (0, 1)])))
    t("species: missing the second grid fails", not species_ok(rows([x for x in full if x[3] == 0])))
    sp = [dict(med=np.log([3.0, 0.08, 1.0, 2.0])), dict(med=np.log([10.0, 0.5, 1.5, 6.0]))]
    t("score: size and spin and moment and a mass ratio of 3", score(sp, np.log([3.1, 0.081, 1.02, 3.0]))[0] == 4)
    t("score: a 6 % miss is a miss", score(sp, np.log([3.18, 0.5, 9, 100]))[0] == 1)
    return ok


if __name__ == "__main__":
    if sys.argv[1] == "test":
        sys.exit(0 if test() else 1)
    if sys.argv[1] == "run":
        procs = int(sys.argv[2]); sc = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
        J = [(0, i, lam, n) for i, lam in enumerate((0.1, 1.0, 3.0)) for n in range(int(1000 * sc))] + [(1, i, q, n) for i, q in enumerate((0.01, 0.03, 0.1)) for n in range(int(500 * sc))]
        t0 = time.time(); R = []
        with mp.get_context("spawn").Pool(procs) as p:
            for k, r in enumerate(p.imap_unordered(one, J, chunksize=4)):
                R.append(r)
                if (k + 1) % 200 == 0:
                    print(f"{k + 1}/{len(J)} {time.time() - t0:.0f} s", flush=True)
        S = {}
        for r in R:
            for key, x in r["res"].items():
                d = S.setdefault(f'{"N" if r["kind"] == 0 else "F"}|{r["par"]}|{key}', dict(catalogues=0, any_false=0, false_species=0, found_family=0, best=[], best_free=[], runs=[]))
                d["catalogues"] += 1; d["any_false"] += x["any_false"]; d["false_species"] += x["false_species"]; d["found_family"] += x["found_family"]
                d["best"].append(x["best"]); d["best_free"].append(x["best_free"]); d["runs"].append(x["runs"])
        for d in S.values():
            n = d["catalogues"]; p_ = d["any_false"] / n
            d.update(familywise_false=p_, familywise_false_95up=float(min(1, p_ + 1.96 * math.sqrt(max(p_ * (1 - p_), 1 / n) / n))), mean_false_species=d["false_species"] / n,
                     family_recovery=d["found_family"] / n, best_p95=float(np.percentile(d["best"], 95)), best_free_p95=float(np.percentile(d["best_free"], 95)),
                     best_hist=np.bincount(d["best"], minlength=5).tolist(), best_free_hist=np.bincount(d["best_free"], minlength=5).tolist(), mean_runs=float(np.mean(d["runs"])))
            for k in ("best", "best_free", "runs"):
                d.pop(k)
        (HERE / "receipts").mkdir(exist_ok=True)
        name = "nullmock-N1.json" if SALT else "nullmock.json"
        (HERE / "receipts" / name).write_text(json.dumps(dict(design="SHATTER-NULL.md sections 1-4" + (" + N-1" if SALT else ""), features=COLS, commit=os.environ.get("AMTFLOW_COMMIT"), scale=sc, catalogues=len(R), summary=S), indent=1) + "\n")
        for k, d in sorted(S.items()):
            print(k, {x: d[x] for x in ("familywise_false", "mean_false_species", "family_recovery", "best_p95", "best_free_p95", "mean_runs")})
