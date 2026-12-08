#!/usr/bin/env python3
"""Property machine #1b: block-bond (binding energy and charge radius for every (Z,N)).

Preregistered in nuclear/theory/results/block-bond-prereg.md (commit 2d7d9fa) BEFORE
any comparison with measurement. Rules, in short:

  partition  A8: n_alpha = min(Z//2, N//2); leftover -> d | t + ... | h + ... | 2n/2p | n/p;
             11Li hard-coded 3t + 2n (NG L1374-1380).
  geometry   every block on one FCC lattice, d0 = 4.20 fm (V_BO minimum, NG L1204).
             alphas first (machine #1 central-shell rule), then d,t,h,2n,2p,n,p each on the
             free site with most alpha contacts, then most contacts, then nearest centroid,
             then lexicographic (A-BB-1).
  energy     E = sum E_I(0) + sum_pairs W_IJ.  alpha-alpha: V_BO(R) (machine #1, A27/A28).
             alpha-X contact: -eps_X, eps_X from NG's own computed nuclei (A-BB-3).
             X-Y contact (both non-alpha): nuclear 0 (A-BB-4), Coulomb at d0.
             other pairs: point Coulomb.  2p internal +0.846 MeV (A-BB-2).
  radius     r_E^2 = (1/Z) sum Q_I(|R_I-R_cm|^2 + r_I^2) + (n_free/Z)<r_n^2> (A-BB-5).

Variants: BB-0 (zero fitted, derived), BB-0r (replay-derived eps for 2n, d; sensitivity),
BB-fit (9 linear contact energies by least squares; fitted).
Splits: H = sha256("nuc-Z-N")[0] % 2 (2-fold), R = fit A<=40, test A>40.
Comparators: Geant4 liquid drop (fixed), LD-refit (5 params on the same folds),
published model tables in nuclear/cards/data/models/.

Stdlib only.  python3 -B nuclear/theory/machines/block_bond.py [--outdir DIR] [--resdir DIR]
"""
import argparse
import csv
import hashlib
import json
import math
import os
import statistics
import struct
import sys
import time
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alpha_bond as ab  # noqa: E402  (reuse V_BO, constants, measured loaders)

ROOT = ab.ROOT
UPSTREAM_REV = ab.UPSTREAM_REV
ALPHA, HBAR_C, D0 = ab.ALPHA, ab.HBAR_C, ab.D0
AHC = ALPHA * HBAR_C
U_KEV = ab.U_KEV
S = D0 / math.sqrt(2.0)          # FCC lattice unit (fm) for integer coords with even sum
SPAN = 7

# name: (Z, N, E0 MeV, charge, charge radius fm or None)
BLOCK = {
    "a":  (2, 2, -28.243, 2, 1.690),     # NG L934, L892
    "d":  (1, 1, -2.2246, 1, 2.208),     # NG L861 (calibration input), r_E L861
    "t":  (1, 2, -8.117, 1, 1.821),      # NG L862 (M03)
    "h":  (2, 1, -7.346, 2, 2.006),      # NG L862 (M03)
    "2n": (0, 2, 0.066, 0, None),        # NG L975
    "2p": (2, 0, 0.066 + 0.78, 2, 2.208),  # A-BB-2, A-BB-5
    "n":  (0, 1, 0.0, 0, None),
    "p":  (1, 0, 0.0, 1, 0.8195),        # A16
}
ORDER = ["d", "t", "h", "2n", "2p", "n", "p"]
R2_NEUTRON = -0.11699  # fm^2, A16

# alpha-X contact energies eps_X (MeV, positive = binding), prereg section 3 (A-BB-3)
EPS_NG = {
    "n": -(-97.111 - (-92.288) - 0.0) / 3,
    "2n": -(-105.218 - (-92.288) - 0.066) / 3,
    "d": -(-104.693 - (-92.288) - (-2.2246)) / 3,
    "t": -(-38.451 - (-28.243) - (-8.117)) / 1,
    "h": -(-36.693 - (-28.243) - (-7.346)) / 1,
}
EPS_NG["p"] = EPS_NG["n"]
EPS_NG["2p"] = EPS_NG["2n"]
EPS_REPLAY = dict(EPS_NG)
EPS_REPLAY["2n"] = -(-104.477 - (-89.506) - 0.066) / 3
EPS_REPLAY["d"] = -(-104.824 - (-89.506) - (-2.2246)) / 3
EXPLICIT_COUL = {"p", "2p"}  # mirror-derived: Coulomb added at contact

FEATURES = ["aa", "a-n", "a-p", "a-2n", "a-2p", "a-d", "a-t", "a-h", "xy"]
BANDS = [(2, 19), (20, 59), (60, 119), (120, 199), (200, 10**9)]
BAND_NAMES = ["2-19", "20-59", "60-119", "120-199", "200+"]
LD_G4 = {"volume": 15.67, "surface": 17.23, "asymmetry": 93.15, "coulomb": 0.6984523, "pairing": 12.0}


def band_of(a):
    for i, (lo, hi) in enumerate(BANDS):
        if lo <= a <= hi:
            return i
    return None


# ---------------------------------------------------------------- partition (A8)
def partition(z, n):
    if (z, n) == (3, 8):
        return 0, ["t", "t", "t", "2n"]
    na = min(z // 2, n // 2)
    zz, nn = z - 2 * na, n - 2 * na
    out = []
    if zz == 1 and nn == 1:
        out.append("d"); zz = nn = 0
    elif zz == 1 and nn >= 2:
        out.append("t"); zz, nn = 0, nn - 2
    elif nn == 1 and zz >= 2:
        out.append("h"); zz, nn = zz - 2, 0
    out += ["2n"] * (nn // 2) + ["n"] * (nn % 2)
    out += ["2p"] * (zz // 2) + ["p"] * (zz % 2)
    out.sort(key=ORDER.index)
    return na, out


def label(na, blocks):
    parts = ([f"{na}x" + "alpha" if na > 1 else "alpha"] if na else [])
    for k in ORDER:
        c = blocks.count(k)
        if c:
            parts.append(f"{c}x{k}" if c > 1 else k)
    return " + ".join(parts) if parts else "-"


# ---------------------------------------------------------------- lattice
SITES = sorted(p for p in ((x, y, w) for x in range(-SPAN, SPAN + 1)
                           for y in range(-SPAN, SPAN + 1) for w in range(-SPAN, SPAN + 1))
               if sum(p) % 2 == 0)
INDEX = {p: i for i, p in enumerate(SITES)}
NB_OFF = [(a, b, 0) for a in (1, -1) for b in (1, -1)] + [(a, 0, b) for a in (1, -1) for b in (1, -1)] \
    + [(0, a, b) for a in (1, -1) for b in (1, -1)]
NEIGH = [[INDEX[q] for q in ((p[0] + o[0], p[1] + o[1], p[2] + o[2]) for o in NB_OFF) if q in INDEX]
         for p in SITES]


def sq(i, j):
    a, b = SITES[i], SITES[j]
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2


def alpha_core(nmax):
    """Machine #1 central-shell growth, reproduced on integer coords."""
    seed = INDEX[(0, 0, 0)]
    occ, occset = [seed], {seed}
    cnt = {}
    for q in NEIGH[seed]:
        cnt[q] = cnt.get(q, 0) + 1
    while len(occ) < nmax:
        cx = [sum(SITES[i][k] for i in occ) / len(occ) for k in range(3)]
        best = None
        for i, p in enumerate(SITES):
            if i in occset:
                continue
            key = (sq(i, seed), -cnt.get(i, 0), sum((p[k] - cx[k]) ** 2 for k in range(3)), p)
            if best is None or key < best[0]:
                best = (key, i)
        i = best[1]
        occ.append(i); occset.add(i)
        for q in NEIGH[i]:
            cnt[q] = cnt.get(q, 0) + 1
    return occ


class Placer:
    """Greedy non-alpha placement with prefix memo."""

    def __init__(self, core):
        self.core = core
        self.memo = {}

    def place(self, na, blocks):
        key = (na, tuple(blocks))
        if key in self.memo:
            return self.memo[key]
        if not blocks:
            res = []
        else:
            prev = self.place(na, blocks[:-1])
            occ = self.core[:na] + prev
            occset = set(occ)
            if not occ:
                res = prev + [INDEX[(0, 0, 0)]]
            else:
                acnt, tcnt = {}, {}
                for j, i in enumerate(occ):
                    for q in NEIGH[i]:
                        if q in occset:
                            continue
                        tcnt[q] = tcnt.get(q, 0) + 1
                        if j < na:
                            acnt[q] = acnt.get(q, 0) + 1
                cx = [sum(SITES[i][k] for i in occ) / len(occ) for k in range(3)]
                best = None
                for q in tcnt:
                    p = SITES[q]
                    k = (-acnt.get(q, 0), -tcnt[q], sum((p[m] - cx[m]) ** 2 for m in range(3)), p)
                    if best is None or k < best[0]:
                        best = (k, q)
                res = prev + [best[1]]
        self.memo[key] = res
        return res


# ---------------------------------------------------------------- energy
class CoreCache:
    def __init__(self, core):
        self.core = core
        self.e = [0.0, 0.0]      # index = number of alphas
        self.nn = [0, 0]
        for m in range(1, len(core)):
            e, c = self.e[-1], self.nn[-1]
            for j in range(m):
                d2 = sq(core[m], core[j])
                e += ab.v_bo(math.sqrt(d2) * S)
                c += d2 == 2
            self.e.append(e); self.nn.append(c)


def decompose(z, n, na, blocks, sites, cc):
    """Return (fixed_E, feature counts dict). E_BB = fixed_E - sum feat*eps (eps>0 binds).

    fixed_E holds block internal energies, alpha-alpha V_BO on non-contact pairs (contact
    pairs are counted in feature 'aa' at eps_aa = -V_BO(d0) = 2.405), and all Coulomb terms
    except those already inside eps_X (alpha-X contacts for X not mirror-derived)."""
    feat = dict.fromkeys(FEATURES, 0)
    fixed = na * BLOCK["a"][2] + sum(BLOCK[b][2] for b in blocks)
    fixed += cc.e[na] - cc.nn[na] * ab.v_bo(D0)     # non-contact aa energy
    feat["aa"] = cc.nn[na]
    kinds = ["a"] * na + list(blocks)
    allsites = cc.core[:na] + sites
    m = len(kinds)
    for i in range(na, m):
        ki, qi = kinds[i], BLOCK[kinds[i]][3]
        for j in range(i):
            kj, qj = kinds[j], BLOCK[kinds[j]][3]
            d2 = sq(allsites[i], allsites[j])
            r = math.sqrt(d2) * S
            coul = qi * qj * AHC / r
            if d2 == 2:
                if kj == "a":
                    feat["a-" + ki] += 1
                    if ki in EXPLICIT_COUL:
                        fixed += coul
                else:
                    feat["xy"] += 1
                    fixed += coul
            else:
                fixed += coul
    return fixed, feat


def eps_vector(eps_x, eps_aa=-ab.v_bo(D0), eps_xy=0.0):
    v = {"aa": eps_aa, "xy": eps_xy}
    for k in ["n", "p", "2n", "2p", "d", "t", "h"]:
        v["a-" + k] = eps_x[k]
    return v


def b_total(rec, eps):
    return -(rec["fixed"] - sum(rec["feat"][k] * eps[k] for k in FEATURES))


def radius(z, na, blocks, sites, core):
    if z < 1:
        return None
    kinds = ["a"] * na + list(blocks)
    allsites = core[:na] + sites
    mass = [BLOCK[k][0] + BLOCK[k][1] for k in kinds]
    mt = sum(mass)
    cm = [sum(mass[i] * SITES[s][c] for i, s in enumerate(allsites)) * S / mt for c in range(3)]
    acc = 0.0
    for k, s in zip(kinds, allsites):
        q = BLOCK[k][3]
        if q:
            r2 = sum((SITES[s][c] * S - cm[c]) ** 2 for c in range(3))
            acc += q * (r2 + BLOCK[k][4] ** 2)
    nfree = sum(BLOCK[k][1] for k in kinds if k in ("2n", "n"))
    val = acc / z + nfree / z * R2_NEUTRON
    return math.sqrt(val) if val > 0 else None


# ---------------------------------------------------------------- linear algebra
def lstsq(rows, ys):
    k = len(rows[0])
    ata = [[sum(r[i] * r[j] for r in rows) for j in range(k)] for i in range(k)]
    aty = [sum(r[i] * y for r, y in zip(rows, ys)) for i in range(k)]
    m = [ata[i] + [aty[i]] for i in range(k)]
    for c in range(k):
        p = max(range(c, k), key=lambda i: abs(m[i][c]))
        if abs(m[p][c]) < 1e-12:
            raise ValueError("singular")
        m[c], m[p] = m[p], m[c]
        for i in range(k):
            if i != c:
                f = m[i][c] / m[c][c]
                for j in range(c, k + 1):
                    m[i][j] -= f * m[c][j]
    return [m[i][k] / m[i][i] for i in range(k)]


def fit_bb(recs, eps0):
    """Least squares for the 9 contact energies on recs. Features present in < 3 training
    nuclides are not fitted and keep their BB-0 value (A-BB-6)."""
    active = [f for f in FEATURES if sum(1 for r in recs if r["feat"][f]) >= 3]
    rows, ys = [], []
    for r in recs:
        fixed_part = sum(r["feat"][f] * eps0[f] for f in FEATURES if f not in active)
        rows.append([r["feat"][f] for f in active])
        ys.append(r["B_ame"] + r["fixed"] - fixed_part)
    sol = lstsq(rows, ys)
    eps = dict(eps0)
    eps.update(zip(active, sol))
    return eps, active


def ld_terms(a, z):
    n = a - z
    pairing = 1 - n % 2 - z % 2
    return [a, -a ** (2 / 3), -(a / 2 - z) ** 2 / a, -z * z * a ** (-1 / 3), pairing / math.sqrt(a)]


def ld_fit(recs):
    return lstsq([ld_terms(r["A"], r["Z"]) for r in recs], [r["B_ame"] for r in recs])


def ld_eval(c, a, z):
    return sum(x * y for x, y in zip(c, ld_terms(a, z)))


# ---------------------------------------------------------------- stats
def q(xs, p):
    return ab.quantile(xs, p)


def stats(res):
    if not res:
        return {"n": 0}
    return {"n": len(res), "rms": math.sqrt(sum(x * x for x in res) / len(res)),
            "median_abs": statistics.median(abs(x) for x in res), "mean": sum(res) / len(res)}


def fold_of(cid):
    return hashlib.sha256(cid.encode()).digest()[0] % 2


# ---------------------------------------------------------------- I/O
def load_models():
    mdir = os.path.join(ROOT, "nuclear/cards/data/models")
    out, rad = {}, {}
    if not os.path.isdir(mdir):
        return out, rad
    for fn in sorted(os.listdir(mdir)):
        if not fn.endswith(".csv") or fn in ("rms.csv", "sources.csv") or "decay" in fn:
            continue
        with open(os.path.join(mdir, fn), newline="") as fh:
            for r in csv.DictReader(fh):
                if r["property"] == "binding_energy_per_nucleon":
                    _, z, nn = r["card_id"].split("-")
                    a = int(z) + int(nn)
                    out.setdefault(r["source_id"], {})[(int(z), int(nn))] = (
                        float(r["value"]) * a / 1000.0, "exp_in_fit_base" in r["flags"])
                elif r["property"] == "charge_radius":
                    _, z, nn = r["card_id"].split("-")
                    rad.setdefault(r["source_id"], {})[(int(z), int(nn))] = float(r["value"])
    return out, rad


def load_truth():
    gs = {}
    with open(os.path.join(ROOT, "nuclear/atlas/ground-states.csv"), newline="") as fh:
        for r in csv.DictReader(fh):
            gs[(int(r["Z"]), int(r["A"]))] = r
    m_h = float(gs[(1, 1)]["atomic_mass_micro_u"])
    m_n = float(gs[(0, 1)]["atomic_mass_micro_u"])
    meas, est = {}, {}
    for (z, a), r in gs.items():
        if a < 2 or not (0 < z < a) or not r["atomic_mass_micro_u"]:
            continue
        raw = r["atomic_mass_micro_u"]
        b = (z * m_h + (a - z) * m_n - float(raw.replace("#", "."))) * 1e-6 * U_KEV / 1000.0
        if r["mass_kind"] == "evaluated_non_extrapolated" and "#" not in raw:
            meas[(z, a - z)] = b
        elif r["mass_kind"] == "estimated":
            est[(z, a - z)] = b
    rad = {}
    with open(os.path.join(ROOT, "nuclear/atlas/charge-radii/charge_radii.csv"), newline="") as fh:
        for r in csv.DictReader(fh):
            if r["radius_val"] and int(r["z"]) >= 1:
                rad[(int(r["z"]), int(r["n"]))] = float(r["radius_val"])
    return meas, est, rad


def write_png(path, grid, w, h, scale=4):
    """grid[y][x] = (r,g,b); simple RGB PNG writer."""
    raw = bytearray()
    for y in range(h * scale):
        raw.append(0)
        row = grid[y // scale]
        for x in range(w * scale):
            raw += bytes(row[x // scale])

    def chunk(t, d):
        c = struct.pack(">I", len(d)) + t + d
        return c + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w * scale, h * scale, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b"")
    with open(path, "wb") as fh:
        fh.write(png)


def colour(v, vmax):
    if v is None:
        return (235, 235, 235)
    t = max(-1.0, min(1.0, v / vmax))
    if t >= 0:   # overbinding (model B > AME) red
        return (255, int(255 * (1 - t)), int(255 * (1 - t)))
    return (int(255 * (1 + t)), int(255 * (1 + t)), 255)


def residual_png(path, panels, vmax):
    """panels: list of dict (Z,N)->residual. Stacked vertically, N right, Z up."""
    zmax, nmax = 120, 180
    h1 = zmax + 2
    grid = []
    for pi, pan in enumerate(panels):
        for zz in range(zmax + 1, -1, -1):
            grid.append([colour(pan.get((zz, nn)), vmax) if (zz, nn) in pan else (255, 255, 255)
                         for nn in range(nmax + 1)])
        grid.append([(0, 0, 0)] * (nmax + 1))
    bar = [colour(vmax * (2 * x / nmax - 1), vmax) for x in range(nmax + 1)]
    grid += [bar] * 4
    write_png(path, grid, nmax + 1, len(grid))


# ---------------------------------------------------------------- main
def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", default=os.path.join(ROOT, "nuclear/cards/data/derived"))
    ap.add_argument("--resdir", default=os.path.join(ROOT, "nuclear/theory/results"))
    a = ap.parse_args(argv)
    t0 = time.time()
    meas, est, rad_meas = load_truth()
    models, model_rad = load_models()
    beyond = set()
    for src in ("model:WS4", "model:FRDM2012"):
        for k in models.get(src, {}):
            if k not in meas and k not in est and k[0] >= 1:
                beyond.add(k)
    keys = sorted(set(meas) | set(est) | beyond)
    max_na = max(min(z // 2, n // 2) for z, n in keys)
    core = alpha_core(max_na + 1)
    # check: identical to machine #1 geometry for n = 1..25
    sites1 = ab.fcc_sites()
    for nn in (3, 4, 13, 25):
        e1 = ab.evaluate(ab.grow(nn, sites1))[0]
        cc_chk = sum(ab.v_bo(math.sqrt(sq(core[i], core[j])) * S) for i in range(nn) for j in range(i))
        assert abs(e1 - (nn * BLOCK["a"][2] + cc_chk)) < 1e-6, nn
    cc = CoreCache(core)
    for nn in (1, 3, 4, 13, 25):
        e1, c1 = ab.evaluate(ab.grow(nn, sites1))[:2]
        assert abs(e1 - (nn * BLOCK["a"][2] + cc.e[nn])) < 1e-6 and c1 == cc.nn[nn], nn
    placer = Placer(core)
    recs = {}
    for z, n in keys:
        na, blocks = partition(z, n)
        sites = placer.place(na, blocks)
        fixed, feat = decompose(z, n, na, blocks, sites, cc)
        recs[(z, n)] = {"Z": z, "N": n, "A": z + n, "na": na, "blocks": blocks, "sites": sites,
                        "fixed": fixed, "feat": feat, "B_ame": meas.get((z, n)),
                        "B_est": est.get((z, n)), "cid": f"nuc-{z}-{n}",
                        "r_bb": radius(z, na, blocks, sites, core), "r_meas": rad_meas.get((z, n))}
    print(f"geometry+energy for {len(recs)} nuclides in {time.time() - t0:.1f} s", file=sys.stderr)

    eps0 = eps_vector(EPS_NG)
    eps0r = eps_vector(EPS_REPLAY)
    M = [r for r in recs.values() if r["B_ame"] is not None]
    for r in recs.values():
        r["B_bb0"] = b_total(r, eps0)
        r["B_bb0r"] = b_total(r, eps0r)
        r["B_ldg4"] = ld_eval([LD_G4[k] for k in ("volume", "surface", "asymmetry", "coulomb", "pairing")],
                              r["A"], r["Z"])
    # split H (2-fold) and split R
    fits = {}
    for f in (0, 1):
        train = [r for r in M if fold_of(r["cid"]) != f]
        eps, active = fit_bb(train, eps0)
        ldc = ld_fit(train)
        fits[f"H{f}"] = {"eps": eps, "active": active, "ld": ldc, "n_train": len(train)}
        for r in M:
            if fold_of(r["cid"]) == f:
                r["B_fitH"] = b_total(r, eps)
                r["B_ldH"] = ld_eval(ldc, r["A"], r["Z"])
    trainR = [r for r in M if r["A"] <= 40]
    epsR, activeR = fit_bb(trainR, eps0)
    ldR = ld_fit(trainR)
    fits["R"] = {"eps": epsR, "active": activeR, "ld": ldR, "n_train": len(trainR)}
    for r in recs.values():
        r["B_fitR"] = b_total(r, epsR)
        r["B_ldR"] = ld_eval(ldR, r["A"], r["Z"])
    epsAll, activeAll = fit_bb(M, eps0)
    ldAll = ld_fit(M)
    fits["all"] = {"eps": epsAll, "active": activeAll, "ld": ldAll, "n_train": len(M)}
    for r in recs.values():
        r["B_fit"] = b_total(r, epsAll)
        r["B_ld"] = ld_eval(ldAll, r["A"], r["Z"])

    # ------------------------------------------------ metrics
    def table(sel, col, ref="B_ame"):
        out = {}
        for bi, name in [(None, "all")] + list(enumerate(BAND_NAMES)):
            res = [r[col] - r[ref] for r in sel if (bi is None or band_of(r["A"]) == bi)
                   and r.get(col) is not None and r.get(ref) is not None]
            out[name] = stats(res)
        return out

    metrics = {}
    metrics["all_measured"] = {c: table(M, c) for c in ("B_bb0", "B_bb0r", "B_ldg4", "B_fitH", "B_ldH")}
    heavy = [r for r in M if r["A"] > 40]
    metrics["splitR_test_A>40"] = {c: table(heavy, c) for c in ("B_bb0", "B_bb0r", "B_ldg4", "B_fitR", "B_ldR")}
    metrics["splitR_train_A<=40"] = {c: table(trainR, c) for c in ("B_bb0", "B_fitR", "B_ldR")}
    # model comparators on identical sets
    model_tabs = {}
    for src, tab in sorted(models.items()):
        sel = [r for r in M if (r["Z"], r["N"]) in tab]
        if not sel:
            continue
        for r in sel:
            r["_m"] = tab[(r["Z"], r["N"])][0]
        oof = [r for r in sel if not tab[(r["Z"], r["N"])][1]]
        model_tabs[src] = {"model": table(sel, "_m"), "bb0_same": table(sel, "B_bb0"),
                           "fitH_same": table(sel, "B_fitH"), "ldH_same": table(sel, "B_ldH"),
                           "n_out_of_fit": len(oof),
                           "model_oof": table(oof, "_m") if any(v[1] for v in tab.values()) else None,
                           "fitH_oof": table(oof, "B_fitH") if any(v[1] for v in tab.values()) else None}
        for r in sel:
            del r["_m"]
    metrics["models_same_sets"] = model_tabs
    metrics["fits"] = {k: {"eps": {f: round(v["eps"][f], 4) for f in FEATURES}, "active": v["active"],
                           "ld": [round(x, 4) for x in v["ld"]], "n_train": v["n_train"]}
                       for k, v in fits.items()}
    metrics["eps_bb0"] = {f: round(eps0[f], 4) for f in FEATURES}

    # uncertainties per band (MeV): q68 of |residual|
    def q68_by_band(col):
        out = []
        for bi in range(len(BANDS)):
            res = [abs(r[col] - r["B_ame"]) for r in M if band_of(r["A"]) == bi]
            out.append(q(res, 0.68))
        return out
    unc0 = q68_by_band("B_bb0")
    uncF = q68_by_band("B_fitH")
    # coverage: BB-fit, unc from fold-0 out-of-sample residuals scored on fold-1, and vice versa
    cover = {}
    for f in (0, 1):
        for bi, name in enumerate(BAND_NAMES):
            src = [abs(r["B_fitH"] - r["B_ame"]) for r in M if band_of(r["A"]) == bi and fold_of(r["cid"]) == f]
            dst = [abs(r["B_fitH"] - r["B_ame"]) for r in M if band_of(r["A"]) == bi and fold_of(r["cid"]) != f]
            qq = q(src, 0.68)
            cover.setdefault(name, []).append(sum(x <= qq for x in dst) / len(dst) if dst else None)
    metrics["unc_q68_MeV"] = {"BB-0": dict(zip(BAND_NAMES, unc0)), "BB-fit": dict(zip(BAND_NAMES, uncF))}
    metrics["fit_coverage_fold_swap"] = cover

    # estimated and beyond: agreement
    E = [r for r in recs.values() if r["B_est"] is not None]
    Bz = [recs[k] for k in sorted(beyond)]
    agree = {"vs_AME#": {c: table(E, c, "B_est") for c in ("B_bb0", "B_fit", "B_ld", "B_ldg4")}}
    for src in ("model:WS4", "model:FRDM2012", "model:HFB-24", "model:DZ28"):
        tab = models.get(src, {})
        for grp, sel in (("est", E), ("beyond", Bz)):
            ss = [r for r in sel if (r["Z"], r["N"]) in tab]
            for r in ss:
                r["_m"] = tab[(r["Z"], r["N"])][0]
            agree[f"vs_{src}_{grp}"] = {c: table(ss, c, "_m") for c in ("B_bb0", "B_fit", "B_ld")}
            if grp == "est":
                agree[f"AME#_vs_{src}"] = table(ss, "B_est", "_m")
            for r in ss:
                del r["_m"]
    # band coverage of AME# by earned band
    for col, unc in (("B_bb0", unc0), ("B_fit", uncF)):
        inside = [abs(r[col] - r["B_est"]) <= unc[band_of(r["A"])] for r in E]
        agree[f"frac_AME#_inside_q68_{col}"] = sum(inside) / len(inside)
    metrics["agreement_estimated_and_beyond"] = agree

    # radii
    RM = [r for r in recs.values() if r["r_meas"] is not None and r["r_bb"] is not None and r["A"] >= 2]
    rad = {}
    for f in (0, 1):
        tr = [r for r in RM if fold_of(r["cid"]) != f]
        r0 = sum(r["r_meas"] * r["A"] ** (1 / 3) for r in tr) / sum(r["A"] ** (2 / 3) for r in tr)
        for r in RM:
            if fold_of(r["cid"]) == f:
                r["r_a13"] = r0 * r["A"] ** (1 / 3)
    rad["bb0"] = table(RM, "r_bb", "r_meas")
    rad["r0A13_refit_H"] = table(RM, "r_a13", "r_meas")
    rad["bb0_rel_median"] = statistics.median((r["r_bb"] - r["r_meas"]) / r["r_meas"] for r in RM)
    for src, tab in sorted(model_rad.items()):
        sel = [r for r in RM if (r["Z"], r["N"]) in tab]
        for r in sel:
            r["_m"] = tab[(r["Z"], r["N"])]
        rad[src] = {"model": table(sel, "_m", "r_meas"), "bb0_same": table(sel, "r_bb", "r_meas")}
        for r in sel:
            del r["_m"]
    metrics["radius_fm"] = rad
    runc = []
    for bi in range(len(BANDS)):
        runc.append(q([abs(r["r_bb"] - r["r_meas"]) for r in RM if band_of(r["A"]) == bi], 0.68))
    metrics["radius_unc_q68_fm"] = dict(zip(BAND_NAMES, runc))

    # shell / structure diagnostics on BB-0 and BB-fit residuals
    def group_stats(col, pred):
        res = [r[col] - r["B_ame"] for r in M if pred(r)]
        return stats(res)
    magic = {2, 8, 20, 28, 50, 82, 126}
    diag = {}
    for col in ("B_bb0", "B_fitH", "B_ldH"):
        diag[col] = {
            "even-even": group_stats(col, lambda r: r["Z"] % 2 == 0 and r["N"] % 2 == 0),
            "odd-A": group_stats(col, lambda r: r["A"] % 2 == 1),
            "odd-odd": group_stats(col, lambda r: r["Z"] % 2 == 1 and r["N"] % 2 == 1),
            "N=Z": group_stats(col, lambda r: r["Z"] == r["N"]),
            "magic Z or N (A>40)": group_stats(col, lambda r: r["A"] > 40 and (r["Z"] in magic or r["N"] in magic)),
            "non-magic (A>40)": group_stats(col, lambda r: r["A"] > 40 and not (r["Z"] in magic or r["N"] in magic)),
            "N-Z>=20": group_stats(col, lambda r: r["N"] - r["Z"] >= 20),
            "has t block": group_stats(col, lambda r: "t" in r["blocks"]),
            "has h block": group_stats(col, lambda r: "h" in r["blocks"]),
            "has d block": group_stats(col, lambda r: "d" in r["blocks"]),
        }
    metrics["diagnostics"] = diag

    # ------------------------------------------------ outputs
    os.makedirs(a.resdir, exist_ok=True)
    with open(os.path.join(a.resdir, "block-bond-metrics.json"), "w") as fh:
        json.dump(metrics, fh, indent=1, default=lambda x: None)
        fh.write("\n")
    cols = ["Z", "N", "A", "partition", "status", "B_ame_MeV", "B_ame_est_MeV", "B_bb0_MeV", "dB_bb0",
            "B_bb0r_MeV", "dB_bb0r", "B_fitH_oos_MeV", "dB_fitH", "B_fitR_MeV", "dB_fitR", "B_fit_all_MeV",
            "dB_ldg4", "dB_ldH", "dB_WS4", "dB_FRDM2012", "contacts_aa", "contacts_a_x", "contacts_xy",
            "r_bb_fm", "r_meas_fm", "dr_bb"]
    with open(os.path.join(a.resdir, "block-bond-residuals.csv"), "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(cols)
        for k in keys:
            r = recs[k]
            st = "measured" if r["B_ame"] is not None else ("estimated" if r["B_est"] is not None else "beyond")

            def d(col, ref="B_ame"):
                return "" if r.get(col) is None or r.get(ref) is None else f"{r[col] - r[ref]:.3f}"

            def mres(src):
                v = models.get(src, {}).get(k)
                return "" if v is None or r["B_ame"] is None else f"{v[0] - r['B_ame']:.3f}"

            fx = lambda v, p=3: "" if v is None else f"{v:.{p}f}"
            w.writerow([r["Z"], r["N"], r["A"], label(r["na"], r["blocks"]), st, fx(r["B_ame"]), fx(r["B_est"]),
                        fx(r["B_bb0"]), d("B_bb0"), fx(r["B_bb0r"]), d("B_bb0r"), fx(r.get("B_fitH")), d("B_fitH"),
                        fx(r["B_fitR"]), d("B_fitR"), fx(r["B_fit"]), d("B_ldg4"), d("B_ldH"),
                        mres("model:WS4"), mres("model:FRDM2012"), r["feat"]["aa"],
                        sum(r["feat"][f] for f in FEATURES if f.startswith("a-")), r["feat"]["xy"],
                        fx(r["r_bb"], 4), fx(r["r_meas"], 4),
                        "" if r["r_bb"] is None or r["r_meas"] is None else f"{r['r_bb'] - r['r_meas']:.4f}"])
    pan = lambda col: {(r["Z"], r["N"]): r[col] - r["B_ame"] for r in M if r.get(col) is not None}
    residual_png(os.path.join(a.resdir, "block-bond-residuals.png"),
                 [pan("B_bb0"), pan("B_fitH"), pan("B_ldH")], vmax=20.0)

    # derived JSON
    def jdoc(stem, prop, lab, vals, audit, assumptions):
        doc = {"machine": stem, "property": prop, "upstream_rev": UPSTREAM_REV, "assumptions": assumptions,
               "label": lab, "audit": audit, "values": vals}
        os.makedirs(a.outdir, exist_ok=True)
        with open(os.path.join(a.outdir, stem + ".json"), "w", encoding="utf-8") as fh:
            if stem.endswith("geometry"):
                json.dump(doc, fh, separators=(",", ":"))
            else:
                json.dump(doc, fh, indent=1)
            fh.write("\n")
    common = ["A1", "A2", "A8", "A11", "A12", "A27", "A28", "A29",
              "A-BB-1", "A-BB-2", "A-BB-3", "A-BB-4"]
    prereg = "nuclear/theory/results/block-bond-prereg.md (commit 2d7d9fa)"
    v0, vf, vr, vg = {}, {}, {}, {}
    for k in keys:
        r = recs[k]
        bi = band_of(r["A"])
        v0[r["cid"]] = {"value": round(r["B_bb0"] / r["A"] * 1000, 1),
                        "unc": round(unc0[bi] / r["A"] * 1000, 1), "unit": "keV"}
        vf[r["cid"]] = {"value": round(r["B_fit"] / r["A"] * 1000, 1),
                        "unc": round(uncF[bi] / r["A"] * 1000, 1), "unit": "keV"}
        if r["r_bb"] is not None:
            vr[r["cid"]] = {"value": round(r["r_bb"], 4), "unc": round(runc[bi], 4) if runc[bi] else None,
                            "unit": "fm"}
        f = r["feat"]
        g = {"value": f"{label(r['na'], r['blocks'])}; fcc d0=4.20 fm; contacts aa={f['aa']} "
                      f"a-x={sum(f[x] for x in FEATURES if x.startswith('a-'))} xy={f['xy']}",
             "unc": None, "unit": ""}
        if r["B_ame"] is not None or r["B_est"] is not None:
            allsites = core[:r["na"]] + r["sites"]
            kinds = ["a"] * r["na"] + r["blocks"]
            mass = [BLOCK[x][0] + BLOCK[x][1] for x in kinds]
            cm = [sum(mm * SITES[s][c] for mm, s in zip(mass, allsites)) / sum(mass) for c in range(3)]
            g["blocks"] = [[x] + [round((SITES[s][c] - cm[c]) * S, 3) for c in range(3)]
                           for x, s in zip(kinds, allsites)]
        vg[r["cid"]] = g
    audit0 = {"prereg": prereg, "fitted_parameters": 0,
              "unc": "per A band, q68 of |B_model - B_AME| over all measured nuclides (MeV), divided by A",
              "unc_q68_MeV_by_band": dict(zip(BAND_NAMES, unc0)),
              "metrics_all_measured_MeV": metrics["all_measured"]["B_bb0"],
              "eps_MeV": metrics["eps_bb0"], "n_values": len(v0),
              "sets": {"measured": len(M), "estimated": len(E), "beyond": len(Bz)}}
    jdoc("block-bond-binding", "binding_energy_per_nucleon", "derived", v0, audit0, common)
    auditf = {"prereg": prereg, "fitted_parameters": len(fits["all"]["active"]),
              "fit": metrics["fits"],
              "unc": "per A band, q68 of |out-of-sample (split H 2-fold) residual| (MeV), divided by A",
              "unc_q68_MeV_by_band": dict(zip(BAND_NAMES, uncF)),
              "coverage_fold_swap": cover,
              "metrics_splitH_oos_MeV": metrics["all_measured"]["B_fitH"],
              "metrics_splitR_test_MeV": metrics["splitR_test_A>40"]["B_fitR"],
              "note": "label fitted for the whole file: parameters are fit to AME2020 measured masses"}
    jdoc("block-bond-fit-binding", "binding_energy_per_nucleon", "fitted", vf, auditf, common + ["A-BB-6"])
    jdoc("block-bond-radius", "charge_radius", "derived", vr,
         {"prereg": prereg, "fitted_parameters": 0, "unc_q68_fm_by_band": dict(zip(BAND_NAMES, runc)),
          "metrics_fm": rad["bb0"]}, common + ["A16", "A30", "A-BB-5"])
    jdoc("block-bond-geometry", "cluster_geometry", "derived", vg,
         {"prereg": prereg, "coords": "blocks = [kind, x, y, z] fm, centre-of-mass frame; AME nuclides only"},
         common)
    print(f"done in {time.time() - t0:.1f} s", file=sys.stderr)
    return metrics


if __name__ == "__main__":
    main()
