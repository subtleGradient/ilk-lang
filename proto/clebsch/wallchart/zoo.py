"""The trefoil zoo: a shape for every nuclide on the poster, refined breadth-first, anytime. UNRATIFIED, OURS.

    python3 zoo.py fidelity                        # our fast energy against Module 02's eval_assembly (25 paper nuclides)
    python3 zoo.py round0 OUT.npz [--jobs J] [--shard I/M]   # random valid arrangement for every nuclide
    python3 zoo.py step IN.npz OUT.npz R [--jobs J] [--shard I/M] [--budget S]   # one improvement round
    python3 zoo.py merge OUT.npz A.npz B.npz ...   # shard results -> one state
    python3 zoo.py publish STATE.npz R [--prev PREV.npz]     # data/zoo/round-RRR.json + best.json (atomic) + progress
    python3 zoo.py drive [--rounds N] [--budget S] [--hosts NAME=SSH:DIR:PY:JOBS:W,...]  # the loop (on gold; light)

Energy (Module 02, eval_assembly l.258-306, re-implemented and vectorised; constants, tubes and frames from his module):
for every nucleon pair i<j, with stations x (18 per nucleon at equal arc length) turned synchronously through
tau in {0, 2pi/3, 4pi/3}/3 about each spin axis,
    d2 = |x_i - x_j|^2 + rt_i^2 + rt_j^2,  g = R_E^2/(d2 + R_E^2)
    S2 = fac sum g e^(-d/R_2PI)/d,  M1 = fac sum (t_i.t_j) g e^(-d/R_PI)/d,  B4 = fac sum 1/d2^2,
    fac = ds_i ds_j / (4 pi N_TAU)
    V_ij = (-G_S + C_FB max(0, -s_i.s_j)) S2 - G_M M1 + G_B B4 + [pp] alpha hbar c / sqrt(|c_i - c_j|^2 + r_Ep^2)
Contact (his rule): no station pair closer than rt_i + rt_j, at any tau.

OURS-changes (each a deviation from his code, with why):
  C1  Every nucleon is free (its own block); his assemblies move whole blocks along rays. Why: a zoo of 3,340
      nuclides cannot be hand-built per architecture.
  C2  Far pairs (centre distance > RC = 4.5 fm) use the point limit: S2 and B4 with all 972 station pairs collapsed
      to the centres (d2 = D^2 + rt_i^2 + rt_j^2), M1 = 0 (a closed loop's tangents sum to zero). Coulomb is exact for
      every pair. Why: O(A^2 x 972) is too slow for A ~ 300. Error: see `fidelity`.
  C3  Contact is checked only for pairs with centre distance < DT (2 x the largest station radius + rt sum); farther
      pairs cannot touch. Same rule, fewer pairs.
  C4  Search: greedy local moves of single nucleons (energy differences from the moved row only), neighbour seeding
      and isospin swaps, then the exact total is recomputed. His code uses Nelder-Mead on a few block parameters.
  C5  Round 0 compresses a jittered random FCC cloud to contact with his own uniform-scale rule
      (exact_steric_contact_scale, each nucleon its own block), re-implemented with a pair bound that skips pairs
      that cannot set the scale.
"""
import json
import math
import os
import sys
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
           "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_assemblies as BA  # noqa: E402

ZOO = HERE / "data" / "zoo"
RC = float(os.environ.get("ZOO_RC", "6.0"))   # C2 near/far split (fm, centre distance)
CHUNK = 768         # pairs per vectorised block
STOP_RULE = ("stop when a round lowers the zoo's total energy by less than 0.5 % of the previous total, "
             "three rounds in a row")

M = None
E = None


class Engine:
    """Station templates and constants, from Module 02."""

    def __init__(self):
        global M
        M = BA.load(BA.M02)
        self.M = M
        rp0, tp0 = M.build_arclength_tube(M.B_U_P, M.L_P, M.N_S)
        rn0, tn0 = M.build_arclength_tube(M.B_U_N, M.L_N, M.N_S)
        taus = np.linspace(0.0, 2.0 * np.pi / 3.0, M.N_TAU, endpoint=False)
        rz = [M.rot_z(t) for t in taus]
        # kind 0 = neutron, 1 = proton; LOC[k] (NT, NS, 3) = r0 @ rot_z(tau).T
        self.LOC = np.stack([np.stack([r @ q.T for q in rz]) for r in (rn0, rp0)])
        self.TAN = np.stack([np.stack([t @ q.T for q in rz]) for t in (tn0, tp0)])
        self.RT = np.array([M.R_TN, M.R_TP])
        self.DS = np.array([M.L_N / M.N_S, M.L_P / M.N_S])
        self.NT, self.NS = M.N_TAU, M.N_S
        self.rmax = float(max(np.linalg.norm(rn0, axis=1).max(), np.linalg.norm(rp0, axis=1).max()))
        self.DT = 2 * self.rmax + 2 * self.RT.max() + 1e-6
        self.MS = np.array([np.mean(np.sum(r * r, axis=1)) for r in (rn0, rp0)])   # mean square station radius
        self.k = dict(GS=M.G_S, GM=M.G_M, GB=M.G_B, CFB=M.C_FB, RE2=M.R_E ** 2, RPI=M.R_PI, R2PI=M.R_2PI,
                      AHC=M.ALPHA * M.HBAR_C, REP2=M.R2_EP_V32)
        self.scales = {"L_p": float(M.L_P), "L_n": float(M.L_N), "r_tp": float(M.R_TP), "r_tn": float(M.R_TN)}
        self.lam = {"p": M.L_P / BA.ell_u(BA.B_U["p"]), "n": M.L_N / BA.ell_u(BA.B_U["n"])}


def eng():
    global E
    if E is None:
        E = Engine()
    return E


# ------------------------------------------------------------------------------------------------- energy core
def stations(C, F, kind):
    e = eng()
    X = C[:, None, None, :] + np.einsum("itsk,ilk->itsl", e.LOC[kind], F)
    T = np.einsum("itsk,ilk->itsl", e.TAN[kind], F)
    return X, T


def pair_terms(Xi, Xj, Ti, Tj, rti, rtj):
    """Per pair: S2, M1, B4 sums (without fac) and the minimum raw station distance. Shapes (P, NT, NS, 3)."""
    k = eng().k
    df = Xi[:, :, :, None, :] - Xj[:, :, None, :, :]
    raw = np.einsum("ptabk,ptabk->ptab", df, df)
    d2 = raw + (rti ** 2 + rtj ** 2)[:, None, None, None]
    d = np.sqrt(d2)
    g = k["RE2"] / (d2 + k["RE2"])
    gd = g / d
    s2 = np.sum(gd * np.exp(-d / k["R2PI"]), axis=(1, 2, 3))
    tdot = np.einsum("ptak,ptbk->ptab", Ti, Tj)
    m1 = np.sum(tdot * gd * np.exp(-d / k["RPI"]), axis=(1, 2, 3))
    b4 = np.sum(1.0 / (d2 * d2), axis=(1, 2, 3))
    return s2, m1, b4, np.sqrt(raw.min(axis=(1, 2, 3)))


def pair_v(i, j, C, F, kind, X, T, exact):
    """V_ij for index arrays i, j. exact: bool array (near pairs get the full station sum)."""
    e = eng()
    k = e.k
    rti, rtj = e.RT[kind[i]], e.RT[kind[j]]
    fac = e.DS[kind[i]] * e.DS[kind[j]] / (4.0 * np.pi * e.NT)
    s2 = np.zeros(len(i))
    m1 = np.zeros(len(i))
    b4 = np.zeros(len(i))
    mind = np.full(len(i), np.inf)
    ne = np.nonzero(exact)[0]
    for a in range(0, len(ne), CHUNK):
        q = ne[a:a + CHUNK]
        s2[q], m1[q], b4[q], mind[q] = pair_terms(X[i[q]], X[j[q]], T[i[q]], T[j[q]], rti[q], rtj[q])
    fa = np.nonzero(~exact)[0]
    if len(fa):
        dc = C[i[fa]] - C[j[fa]]
        D2 = np.sum(dc * dc, axis=1) + rti[fa] ** 2 + rtj[fa] ** 2
        D = np.sqrt(D2)
        nn = e.NT * e.NS * e.NS
        s2[fa] = nn * (k["RE2"] / (D2 + k["RE2"])) * np.exp(-D / k["R2PI"]) / D
        b4[fa] = nn / (D2 * D2)
    sdot = np.einsum("pk,pk->p", F[i, :, 2], F[j, :, 2])
    dcm = np.linalg.norm(C[i] - C[j], axis=1)
    vcp = np.where((kind[i] == 1) & (kind[j] == 1), k["AHC"] / np.sqrt(dcm ** 2 + k["REP2"]), 0.0)
    vp = ((-k["GS"] + k["CFB"] * np.maximum(0.0, -sdot)) * s2 - k["GM"] * m1 + k["GB"] * b4) * fac + vcp
    return vp, mind / (rti + rtj)


def energy(C, F, kind, rc=RC, X=None, T=None):
    """Total V_static and the minimum contact ratio over touching-range pairs."""
    A = len(C)
    if A < 2:
        return 0.0, np.inf
    if X is None:
        X, T = stations(C, F, kind)
    i, j = np.triu_indices(A, 1)
    D = np.linalg.norm(C[i] - C[j], axis=1)
    exact = D < rc if rc is not None else np.ones(len(i), bool)
    vp, ratio = pair_v(i, j, C, F, kind, X, T, exact)
    touch = D < eng().DT
    return float(vp.sum()), float(ratio[touch & exact].min()) if np.any(touch & exact) else np.inf


def contact_ok(C, F, kind, idx=None, X=None, T=None, tol=1e-9):
    """His station contact rule for pairs within touching range (all, or those involving idx)."""
    A = len(C)
    if A < 2:
        return True
    if X is None:
        X, T = stations(C, F, kind)
    if idx is None:
        i, j = np.triu_indices(A, 1)
    else:
        i = np.repeat(idx, A)
        j = np.tile(np.arange(A), len(idx))
        m = i != j
        i, j = i[m], j[m]
    D = np.linalg.norm(C[i] - C[j], axis=1)
    m = D < eng().DT
    i, j = i[m], j[m]
    e = eng()
    for a in range(0, len(i), CHUNK):
        q = slice(a, a + CHUNK)
        df = X[i[q]][:, :, :, None, :] - X[j[q]][:, :, None, :, :]
        raw = np.einsum("ptabk,ptabk->ptab", df, df).min(axis=(1, 2, 3))
        if np.any(raw < (e.RT[kind[i[q]]] + e.RT[kind[j[q]]]) ** 2 * (1 - tol)):
            return False
    return True


def contact_scale(C, F, kind):
    """His exact_steric_contact_scale (M02 l.90-104) with every nucleon its own block and rays u = C - mean:
    the smallest xi with all station pairs clear. Pairs are visited nearest first; a pair at ray distance |du|
    cannot need xi > DT / |du|, so the loop stops once that bound is below the running maximum (C5)."""
    e = eng()
    u = C - C.mean(0)
    A = len(C)
    if A < 2:
        return 1.0
    Xl = np.einsum("itsk,ilk->itsl", e.LOC[kind], F)       # stations relative to centres
    i, j = np.triu_indices(A, 1)
    du = u[i] - u[j]
    a = np.sum(du * du, axis=1)
    order = np.argsort(a)
    xi = 0.0
    for s in range(0, len(order), CHUNK):
        q = order[s:s + CHUNK]
        bound = e.DT / np.sqrt(a[q[0]])
        if bound <= xi:
            break
        w = Xl[i[q]][:, :, :, None, :] - Xl[j[q]][:, :, None, :, :]
        b = np.einsum("pk,ptabk->ptab", du[q], w)
        c = np.einsum("ptabk,ptabk->ptab", w, w) - ((e.RT[kind[i[q]]] + e.RT[kind[j[q]]]) ** 2)[:, None, None, None]
        aa = a[q][:, None, None, None]
        disc = b * b - aa * c
        msk = disc > 0
        if np.any(msk):
            xp = (-b + np.sqrt(np.maximum(disc, 0))) / aa
            xi = max(xi, float(np.max(np.where(msk, np.maximum(0.0, xp), 0.0))))
    return xi * (1 + 1e-9)


# --------------------------------------------------------------------------------------------- random geometry
def rand_rot(rng, n):
    q = rng.normal(size=(n, 4))
    q /= np.linalg.norm(q, axis=1, keepdims=True)
    return quat2mat(q)


def quat2mat(q):
    w, x, y, z = q[:, 0], q[:, 1], q[:, 2], q[:, 3]
    return np.stack([
        np.stack([1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], -1),
        np.stack([2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], -1),
        np.stack([2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)], -1)], 1)


def axis_angle(v):
    """Rotation matrices for rotation vectors v (n, 3)."""
    th = np.linalg.norm(v, axis=1)
    k = v / np.maximum(th, 1e-12)[:, None]
    K = np.zeros((len(v), 3, 3))
    K[:, 0, 1], K[:, 0, 2], K[:, 1, 2] = -k[:, 2], k[:, 1], -k[:, 0]
    K[:, 1, 0], K[:, 2, 0], K[:, 2, 1] = k[:, 2], -k[:, 1], k[:, 0]
    s, c = np.sin(th)[:, None, None], np.cos(th)[:, None, None]
    return np.eye(3)[None] + s * K + (1 - c) * (K @ K)


def fcc_cloud(A, rng, spacing=2.0):
    n = int(math.ceil((A * 4) ** (1 / 3))) + 2
    g = np.arange(-n, n + 1)
    pts = np.array([(x, y, z) for x in g for y in g for z in g if (x + y + z) % 2 == 0], float)
    pts += rng.uniform(-0.5, 0.5, 3)
    pts = pts[np.argsort(np.linalg.norm(pts, axis=1))][:A]
    pts += rng.normal(scale=0.12, size=pts.shape)
    return pts * spacing / math.sqrt(2)


def round0_one(z, n, seed):
    """Random valid arrangement: jittered FCC cloud, random kinds and orientations, compressed to contact."""
    rng = np.random.default_rng(seed)
    A = z + n
    kind = np.array([1] * z + [0] * n)
    rng.shuffle(kind)
    F = rand_rot(rng, A)
    C = fcc_cloud(A, rng) if A > 1 else np.zeros((1, 3))
    if A > 1:
        C = C - C.mean(0)
        C = C * contact_scale(C, F, kind)
    en, ratio = energy(C, F, kind)
    return dict(Z=z, N=n, kind=kind, C=C, F=F, E=en, ratio=ratio, round=0, how="round0")


# --------------------------------------------------------------------------------------------- improvement
def row_v(idx, C, F, kind, X, T):
    """For each nucleon in idx: its V row sum against every other nucleon. Returns (rowE, minratio) arrays."""
    A = len(C)
    i = np.repeat(idx, A)
    j = np.tile(np.arange(A), len(idx))
    m = i != j
    i, j = i[m], j[m]
    D = np.linalg.norm(C[i] - C[j], axis=1)
    vp, ratio = pair_v(i, j, C, F, kind, X, T, D < RC)
    touch = D < eng().DT
    rowe = np.zeros(len(idx))
    rmin = np.full(len(idx), np.inf)
    pos = np.searchsorted(idx, i) if np.all(np.diff(idx) > 0) else np.array([list(idx).index(v) for v in i])
    np.add.at(rowe, pos, vp)
    np.minimum.at(rmin, pos, np.where(touch, ratio, np.inf))
    return rowe, rmin


def spread_set(C, rng, mind):
    """A random set of nucleons pairwise farther apart than mind (centre distance)."""
    order = rng.permutation(len(C))
    chosen = []
    for a in order:
        if all(np.linalg.norm(C[a] - C[b]) > mind for b in chosen):
            chosen.append(a)
    return np.array(sorted(chosen))


def local_sweeps(st, rng, t_end, sig_c=0.08, sig_r=0.15):
    """Greedy single-nucleon moves until t_end. Each pass moves a spread set at once (row energies only), keeps
    each move that lowers its row and stays in contact, then rechecks the whole."""
    C, F, kind = st["C"].copy(), st["F"].copy(), st["kind"]
    A = len(C)
    if A < 2:
        return st, 0
    acc = 0
    tries = 0
    while time.time() < t_end:
        S = spread_set(C, rng, RC + 2 * eng().rmax) if A > 6 else np.array([rng.integers(A)])
        X, T = stations(C, F, kind)
        e0, _ = row_v(S, C, F, kind, X, T)
        C2, F2 = C.copy(), F.copy()
        mode = rng.random()
        cen = C.mean(0)
        if mode < 0.55:      # jitter
            C2[S] += rng.normal(scale=sig_c, size=(len(S), 3))
            F2[S] = axis_angle(rng.normal(scale=sig_r, size=(len(S), 3))) @ F[S]
        elif mode < 0.75:    # inward drift
            v = cen - C[S]
            C2[S] += 0.12 * v / np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-9) \
                + rng.normal(scale=0.03, size=(len(S), 3))
        elif mode < 0.9:     # rotation only, larger
            F2[S] = axis_angle(rng.normal(scale=0.6, size=(len(S), 3))) @ F[S]
        else:                # spin flip about a perpendicular axis
            ax = F[S][:, :, 0] * math.pi
            F2[S] = axis_angle(ax) @ F[S]
        X2, T2 = stations(C2, F2, kind)
        e1, r1 = row_v(S, C2, F2, kind, X2, T2)
        good = (e1 < e0 - 1e-9) & (r1 >= 1.0)
        tries += len(S)
        if np.any(good):
            keep = S[good]
            C[keep], F[keep] = C2[keep], F2[keep]
            acc += len(keep)
    en, ratio = energy(C, F, kind)
    if ratio < 1.0 - 1e-9 or not contact_ok(C, F, kind):
        # moves that were each fine but conflict through far-field neighbours: restore contact by his scale rule
        C = (C - C.mean(0)) * max(1.0, contact_scale(C, F, kind)) + C.mean(0)
        en, ratio = energy(C, F, kind)
    out = dict(st, C=C, F=F, E=en, ratio=ratio)
    return out, acc / max(tries, 1)


def surface_point(C, rng):
    d = rng.normal(size=3)
    d /= np.linalg.norm(d)
    cen = C.mean(0)
    proj = (C - cen) @ d
    return cen + d * (proj.max() + 2.2 * eng().rmax)


def add_nucleon(st, kind_new, rng):
    """Neighbour seeding: one more nucleon, dropped along a random ray onto the surface (bisect to contact)."""
    C, F, kind = st["C"], st["F"], st["kind"]
    p_out = surface_point(C, rng)
    cen = C.mean(0)
    Fn = rand_rot(rng, 1)
    lo, hi = 0.0, 1.0   # fraction of the way from p_out to the centre
    K2 = np.append(kind, kind_new)
    for _ in range(14):
        mid = 0.5 * (lo + hi)
        C2 = np.vstack([C, p_out + mid * (cen - p_out)])
        if contact_ok(C2, np.concatenate([F, Fn]), K2, idx=np.array([len(C)])):
            lo = mid
        else:
            hi = mid
    C2 = np.vstack([C, p_out + lo * (cen - p_out)])
    F2 = np.concatenate([F, Fn])
    en, ratio = energy(C2, F2, K2)
    return dict(C=C2, F=F2, kind=K2, E=en, ratio=ratio)


def remove_nucleon(st, kind_rm, rng):
    """Neighbour seeding: drop the least-bound nucleon of that kind."""
    C, F, kind = st["C"], st["F"], st["kind"]
    idx = np.nonzero(kind == kind_rm)[0]
    if len(idx) == 0:
        return None
    X, T = stations(C, F, kind)
    rowe, _ = row_v(idx, C, F, kind, X, T)
    r = idx[int(np.argmax(rowe))] if rng.random() < 0.7 else rng.choice(idx)
    keep = np.arange(len(C)) != r
    en, ratio = energy(C[keep], F[keep], kind[keep])
    return dict(C=C[keep], F=F[keep], kind=kind[keep], E=en, ratio=ratio)


def swap_kind(st, frm, rng):
    """Isospin swap from a same-A neighbour: turn one nucleon of kind frm into the other kind, in place."""
    C, F, kind = st["C"], st["F"], st["kind"].copy()
    idx = np.nonzero(kind == frm)[0]
    if len(idx) == 0:
        return None
    r = rng.choice(idx)
    kind[r] = 1 - frm
    if not contact_ok(C, F, kind, idx=np.array([r])):
        C = (C - C.mean(0)) * max(1.0, contact_scale(C, F, kind)) + C.mean(0)
    en, ratio = energy(C, F, kind)
    return dict(C=C, F=F, kind=kind, E=en, ratio=ratio)


def improve(st, nbrs, rng, budget):
    """One round for one nuclide: neighbour-seeded candidates, then greedy local sweeps on the best."""
    t0 = time.time()
    z, n = st["Z"], st["N"]
    cands = []
    for (dz, dn), nb in nbrs.items():
        if nb is None or time.time() - t0 > 0.35 * budget:
            continue
        if dz + dn == -1:      # neighbour has one fewer: add one
            c = add_nucleon(nb, 1 if dz == -1 else 0, rng)
        elif dz + dn == 1:     # one more: remove one
            c = remove_nucleon(nb, 1 if dz == 1 else 0, rng)
        else:                  # same A, isospin swap: neighbour (z+1, n-1) has one proton too many
            c = swap_kind(nb, 1 if dz == 1 else 0, rng)
        if c is not None and c["ratio"] >= 1.0 - 1e-9:
            c["how"] = f"from ({z + dz},{n + dn})"
            cands.append(c)
    best = st
    for c in cands:
        if c["E"] < best["E"] - 1e-9:
            best = dict(st, **c)
    # local sweeps on the best start (and on the incumbent if a neighbour start won, to keep both moving)
    t_end = t0 + budget
    out, rate = local_sweeps(best, rng, t_end)
    if out["E"] < st["E"] - 1e-9 and out["ratio"] >= 1.0 - 1e-9:
        how = best.get("how", "") if best is not st else ""
        return dict(out, how=(how + " + local" if how else "local")), True, rate
    return st, False, rate


# ------------------------------------------------------------------------------------------------ state I/O
def nuclide_list():
    import csv
    p = BA.ROOT / "nuclear" / "cards" / "data" / "measured" / "nuclides.csv"
    out = []
    with open(p) as f:
        for r in csv.DictReader(f):
            if r["kind"] == "ground" and r["existence"] == "observed":
                out.append((int(r["Z"]), int(r["N"])))
    amax = int(os.environ.get("ZOO_AMAX", "999"))
    return sorted({k for k in out if k[0] + k[1] <= amax}, key=lambda t: (t[0] + t[1], t[0]))


def save_state(path, states):
    keys = sorted(states)
    off = np.cumsum([0] + [len(states[k]["C"]) for k in keys])
    np.savez_compressed(
        str(path) + ".tmp.npz", ZN=np.array(keys, int), off=off,
        C=np.concatenate([states[k]["C"] for k in keys]), F=np.concatenate([states[k]["F"] for k in keys]),
        kind=np.concatenate([states[k]["kind"] for k in keys]),
        E=np.array([states[k]["E"] for k in keys]), ratio=np.array([states[k]["ratio"] for k in keys]),
        round=np.array([states[k]["round"] for k in keys]),
        how=np.array([states[k].get("how", "") for k in keys]))
    os.replace(str(path) + ".tmp.npz", path)


def load_state(path):
    with np.load(path, allow_pickle=False) as z:
        d = {k: z[k] for k in z.files}      # decompress each array once (indexing an NpzFile re-reads it)
    out = {}
    for q, (z, n) in enumerate(d["ZN"]):
        a, b = d["off"][q], d["off"][q + 1]
        out[(int(z), int(n))] = dict(Z=int(z), N=int(n), C=d["C"][a:b], F=d["F"][a:b], kind=d["kind"][a:b],
                                     E=float(d["E"][q]), ratio=float(d["ratio"][q]), round=int(d["round"][q]),
                                     how=str(d["how"][q]))
    return out


def shard_of(keys, shard):
    """Weighted split by A^2 cost: shard 'i/m' or 'w0,w1,...:i' (capacity weights)."""
    if ":" in shard:
        ws, i = shard.split(":")
        w = [float(x) for x in ws.split(",")]
        i = int(i)
    else:
        i, m = map(int, shard.split("/"))
        w = [1.0] * m
    load = [0.0] * len(w)
    out = [[] for _ in w]
    for k in sorted(keys, key=lambda t: -(t[0] + t[1])):
        h = min(range(len(w)), key=lambda q: (load[q] + (k[0] + k[1]) ** 2) / w[q])
        out[h].append(k)
        load[h] += (k[0] + k[1]) ** 2
    return set(out[i])


def _r0(args):
    z, n, seed = args
    eng()
    return round0_one(z, n, seed)


def cmd_round0(out, jobs, shard):
    from multiprocessing import Pool
    keys = nuclide_list()
    mine = shard_of(keys, shard)
    work = sorted([(z, n, 1000003 * z + n) for (z, n) in mine], key=lambda w: -(w[0] + w[1]))
    t0 = time.time()
    states = {}
    with Pool(jobs, initializer=eng) as pool:
        for q, st in enumerate(pool.imap_unordered(_r0, work, chunksize=1)):
            states[(st["Z"], st["N"])] = st
            if q % 200 == 0:
                print(f"  round0 {q}/{len(work)}  {time.time() - t0:.0f} s", flush=True)
    save_state(out, states)
    print(f"round0: {len(states)} nuclides in {time.time() - t0:.0f} s -> {out}", flush=True)


def _step(args):
    key, st, nbrs, seed, budget, rnd = args
    eng()
    rng = np.random.default_rng(seed)
    new, improved, rate = improve(st, nbrs, rng, budget)
    if improved:
        new["round"] = rnd
    return key, new, improved


def budget_for(A, base):
    return base * (0.4 + (A / 100.0) ** 1.5)


def cmd_step(inp, out, rnd, jobs, shard, base):
    from multiprocessing import Pool
    states = load_state(inp)
    mine = shard_of(list(states), shard)
    work = []
    for key in sorted(mine, key=lambda t: -(t[0] + t[1])):
        z, n = key
        nbrs = {d: states.get((z + d[0], n + d[1])) for d in ((-1, 0), (0, -1), (1, 0), (0, 1), (1, -1), (-1, 1))}
        work.append((key, states[key], nbrs, hash((rnd, z, n)) & 0xFFFFFFFF, budget_for(z + n, base), rnd))
    t0 = time.time()
    res = {}
    nimp = 0
    with Pool(jobs, initializer=eng, maxtasksperchild=50) as pool:
        for q, (key, st, imp) in enumerate(pool.imap_unordered(_step, work, chunksize=1)):
            res[key] = st
            nimp += imp
            if q % 250 == 0:
                print(f"  step {rnd}: {q}/{len(work)} ({nimp} improved) {time.time() - t0:.0f} s", flush=True)
    save_state(out, res)
    print(f"step {rnd}: {len(res)} nuclides, {nimp} improved, {time.time() - t0:.0f} s -> {out}", flush=True)


def cmd_merge(out, parts):
    st = {}
    for p in parts:
        st.update(load_state(p))
    save_state(out, st)
    print(f"merged {len(st)} -> {out}")


# ---------------------------------------------------------------------------------------------------- publish
def card_id(z, n):
    return f"nuc-{z}-{n}"


def nuclide_json(st):
    """One nuclide's file, data/zoo/best/nuc-Z-N.json. Per trefoil the assemblies.json fields and units; centres
    rounded to 1e-3 fm (re-centred on the mean), frames to 1e-4."""
    e = eng()
    tr = []
    cen = st["C"].mean(0)
    for q in range(len(st["C"])):
        k = "p" if st["kind"][q] == 1 else "n"
        tr.append({"kind": k, "centre": [round(float(v), 3) for v in st["C"][q] - cen],
                   "frame": [[round(float(v), 4) for v in row] for row in st["F"][q]],
                   "b_u": round(BA.B_U[k], 6), "scale_fm": round(float(e.lam[k]), 5),
                   "r_t_fm": round(e.scales["r_t" + k], 5), "L_fm": round(e.scales["L_" + k], 5)})
    return {"card_id": card_id(st["Z"], st["N"]), "Z": st["Z"], "N": st["N"], "A": st["Z"] + st["N"],
            "energy": round(st["E"], 4), "round": st["round"], "how": st.get("how", ""),
            "min_contact_ratio": round(st["ratio"], 4) if np.isfinite(st["ratio"]) else None,
            "provenance": "OURS", "tier": "rough", "trefoils": tr}


def write_atomic(path, text):
    tmp = Path(str(path) + ".tmp")
    tmp.write_text(text)
    os.replace(tmp, path)


def cmd_publish(state_path, rnd, prev_path=None, r0_path=None, seconds=None):
    """Write data/zoo/best/nuc-Z-N.json for every nuclide whose best changed (all at round 0), then the small index
    data/zoo/best.json (energy, round, content hash per nuclide) and its copy round-RRR.json, each atomically, and
    append one line to progress.jsonl."""
    import hashlib
    (ZOO / "best").mkdir(parents=True, exist_ok=True)
    st = load_state(state_path)
    keys = sorted(st, key=lambda t: (t[0] + t[1], t[0]))
    tot = sum(st[k]["E"] for k in keys)
    info = {"round": rnd, "n_nuclides": len(keys), "E_total_MeV": tot}
    old_index = {}
    if (ZOO / "best.json").exists():
        try:
            old_index = {(r["Z"], r["N"]): r for r in json.loads((ZOO / "best.json").read_text())["nuclides"]}
        except (ValueError, KeyError):
            old_index = {}
    for tag, p in (("prev", prev_path), ("round0", r0_path)):
        if p and Path(p).exists():
            o = load_state(p)
            to = sum(o[k]["E"] for k in keys if k in o)
            info[f"E_total_{tag}_MeV"] = to
            info[f"improved_vs_{tag}"] = int(sum(st[k]["E"] < o[k]["E"] - 1e-9 for k in keys if k in o))
            info[f"pct_vs_{tag}"] = 100.0 * (to - tot) / abs(to) if to else 0.0
            per = [100.0 * (o[k]["E"] - st[k]["E"]) / abs(o[k]["E"]) for k in keys if k in o and o[k]["E"] < 0]
            info[f"median_pct_vs_{tag}"] = float(np.median(per)) if per else 0.0
    info["seconds"] = seconds
    index, written = [], 0
    for k in keys:
        s_ = st[k]
        cid = card_id(*k)
        old = old_index.get(k)
        if old is None or old.get("round") != s_["round"] or abs(old.get("energy", 0) - round(s_["E"], 4)) > 1e-9 \
                or not (ZOO / "best" / f"{cid}.json").exists():
            txt = json.dumps(nuclide_json(s_), separators=(",", ":")) + "\n"
            write_atomic(ZOO / "best" / f"{cid}.json", txt)
            h = hashlib.sha256(txt.encode()).hexdigest()[:16]
            written += 1
        else:
            h = old["sha256_16"]
        index.append({"card_id": cid, "Z": k[0], "N": k[1], "A": k[0] + k[1], "energy": round(s_["E"], 4),
                      "round": s_["round"], "how": s_.get("how", ""), "provenance": "OURS", "tier": "rough",
                      "file": f"best/{cid}.json", "sha256_16": h})
    info["files_written"] = written
    e = eng()
    doc = {
        "about": "The trefoil zoo: one best-known arrangement of Z proton and N neutron (2,3) trefoils per nuclide, "
                 "found by our anytime search on Module 02's static energy. OURS, UNRATIFIED, every shape tier "
                 "'rough'. This index lists every nuclide; each shape is in best/<card_id>.json (sha256_16 = first "
                 "16 hex of the file's sha256).",
        "provenance": "OURS", "round": rnd, "n_nuclides": len(keys),
        "improved_this_round": info.get("improved_vs_prev", len(keys) if rnd == 0 else 0),
        "energy_change": {
            "definition": "E_total = sum over all nuclides of the best energy (MeV, Module 02 static V; all <= 0). "
                          "pct_vs_prev = 100 (E_total(previous round) - E_total(this round)) / |E_total(previous "
                          "round)|; pct_vs_round0 likewise against round 0. Positive = more bound. The total is "
                          "dominated by heavy nuclides; median_pct_* is the median of the same per-nuclide ratio.",
            "E_total_MeV": tot,
            "pct_vs_prev": info.get("pct_vs_prev"), "pct_vs_round0": info.get("pct_vs_round0"),
            "median_pct_vs_prev": info.get("median_pct_vs_prev"),
            "median_pct_vs_round0": info.get("median_pct_vs_round0")},
        "stop_rule": STOP_RULE,
        "energy": "Module 02 eval_assembly static V, re-implemented (zoo.py docstring lists OURS-changes C1-C5)",
        "kinds": {k: {"b_u": BA.B_U[k], "scale_fm": float(e.lam[k]), "r_t_fm": e.scales["r_t" + k],
                      "L_fm": e.scales["L_" + k]} for k in "pn"},
        "curve": {"R0_u": BA.R0_U, "a_u": BA.A_U, "b_u": BA.B_U,
                  "local": "scale_fm * [rho sin2phi, -rho cos2phi, b_u sin3phi]",
                  "world": "centre + frame @ local (frame columns e1, e2, e3; e3 = spin axis)", "tex": "l.179-191"},
        "nuclides": index,
    }
    txt = json.dumps(doc, separators=(",", ":")) + "\n"
    write_atomic(ZOO / f"round-{rnd:03d}.json", txt)
    write_atomic(ZOO / "best.json", txt)
    with open(ZOO / "progress.jsonl", "a") as f:
        f.write(json.dumps(info) + "\n")
    print(json.dumps(info), flush=True)
    return info


# ---------------------------------------------------------------------------------------------------- fidelity
def frames_of(trefs):
    return np.array([M.frame_from_z_and_ref(np.asarray(t["spin"], float), np.asarray(t["ref_e2"], float),
                                            float(t["gamma"])) for t in trefs])


def his_v_fixed(C, F, kind):
    """His eval_assembly on a fixed placement: every nucleon its own tag, all rays zero (so xi = 0, centres =
    ploc). Frames enter as (spin = e3, ref = e2, gamma = 0)."""
    e = eng()
    rp0, tp0 = M.build_arclength_tube(M.B_U_P, M.L_P, M.N_S)
    rn0, tn0 = M.build_arclength_tube(M.B_U_N, M.L_N, M.N_S)
    nucs = [(f"x{q}", bool(kind[q]), f"x{q}", np.zeros(3), C[q], F[q][:, 1], F[q][:, 2], 0.0) for q in range(len(C))]
    _ = e
    return M.eval_assembly(nucs, 0.0, rp0, tp0, rn0, tn0, False)


def cmd_fidelity(out_path=None, full_his=True):
    eng()
    cap = json.loads(BA.CAPTURE.read_text())
    rows = []

    def check(name, module, trefs, his_rec):
        F = frames_of(trefs)
        C = np.array([t["centre"] for t in trefs], float)
        kind = np.array([1 if t["kind"] == "p" else 0 for t in trefs])
        t0 = time.time()
        ex, rat = energy(C, F, kind, rc=None)
        t_ex = time.time() - t0
        t0 = time.time()
        fa, _ = energy(C, F, kind, rc=RC)
        t_fa = time.time() - t0
        hv = None
        t_h = None
        if full_his:
            t0 = time.time()
            hv = his_v_fixed(C, F, kind) if len(C) > 1 else 0.0
            t_h = time.time() - t0
        rows.append({"nuclide": name, "module": module, "A": len(C), "his_recorded_V": his_rec,
                     "his_eval_assembly_V": hv, "ours_exact_V": ex, "ours_fast_V": fa,
                     "err_exact_vs_his": None if hv is None else ex - hv,
                     "err_fast_vs_his": None if hv is None else fa - hv,
                     "err_fast_rel": None if not hv else (fa - hv) / abs(hv),
                     "err_vs_recorded": None if his_rec is None else ex - his_rec,
                     "min_contact_ratio": rat, "t_his_s": t_h, "t_ours_exact_s": t_ex, "t_ours_fast_s": t_fa})
        r = rows[-1]
        print(f"  {name:28s} A={len(C):3d} his={hv if hv is None else round(hv, 4)} rec={his_rec if his_rec is None else round(his_rec, 4)} "
              f"exact={ex:.4f} fast={fa:.4f} rel={r['err_fast_rel']}", flush=True)

    m02 = cap["m02"]
    for k in ("p", "d", "3H", "3He", "4He"):
        check(f"seed {k}", "M02", m02["seeds"][k], m02["seed_meta"].get("V_" + k))
    for r in m02["rows"]:
        check(r["arch"], "M02", r["trefoils"], r["V_static_MeV"])
    for r in cap["m01"]["sec9"]:
        check("M01 " + r["arch"], "M01 (other evaluator)", r["trefoils"], None)
    asm = json.loads(BA.OUT.read_text())
    for e_ in asm["nuclides"]:
        for v in e_["variants"]:
            if v["key"].startswith("m05-"):
                trefs = []
                for t in v["trefoils"]:
                    f = np.asarray(t["frame"])
                    trefs.append({"kind": t["kind"], "centre": t["centre"], "spin": f[:, 2], "ref_e2": f[:, 1],
                                  "gamma": 0.0})
                check(v["key"], "M05 core drawn with M02 4He blocks", trefs, None)
    # random zoo-sized arrangements
    for z, n in ((20, 20), (26, 30), (50, 70)):
        st = round0_one(z, n, 7)
        trefs = [{"kind": "p" if st["kind"][q] else "n", "centre": st["C"][q], "spin": st["F"][q][:, 2],
                  "ref_e2": st["F"][q][:, 1], "gamma": 0.0} for q in range(len(st["C"]))]
        check(f"round0 random ({z},{n})", "OURS random", trefs, None)
    errs = [abs(r["err_fast_rel"]) for r in rows if r["err_fast_rel"] is not None]
    exs = [abs(r["err_exact_vs_his"]) for r in rows if r["err_exact_vs_his"] is not None]
    summ = {"n": len(rows), "max_abs_exact_vs_his_MeV": max(exs), "max_rel_fast_vs_his": max(errs),
            "RC_fm": RC, "rows": rows}
    p = Path(out_path) if out_path else ZOO / "fidelity.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(summ, indent=1, default=float) + "\n")
    print(f"fidelity: exact vs his max |dV| = {max(exs):.3g} MeV; fast (RC={RC}) max rel = {max(errs):.3g} -> {p}")


# ---------------------------------------------------------------------------------------------------- driver
def cmd_star(state_path, out_path):
    """His 25 default (star) placements from assemblies.json, scored with our exact energy and his contact rule,
    against the zoo's current best. Writes a small JSON (committed) for the poster and the report."""
    eng()
    asm = json.loads(BA.OUT.read_text())
    st = load_state(state_path) if state_path and Path(state_path).exists() else {}
    rows = []
    for e_ in asm["nuclides"]:
        v = next(x for x in e_["variants"] if x["default"])
        C = np.array([t["centre"] for t in v["trefoils"]], float)
        F = np.array([t["frame"] for t in v["trefoils"]], float)
        kind = np.array([1 if t["kind"] == "p" else 0 for t in v["trefoils"]])
        ex, ratio = energy(C, F, kind, rc=None)
        key = (e_["Z"], e_["N"])
        z = st.get(key)
        row = {"label": e_["label"], "Z": e_["Z"], "N": e_["N"], "star_key": v["key"], "star_label": v["label"],
               "star_module": v["source"]["module"][:10], "star_V_recorded": v.get("energy", {}).get("V_static_MeV"),
               "star_V_ours_exact": round(ex, 4),
               "star_min_contact_ratio": round(ratio, 4) if np.isfinite(ratio) else None,
               "star_valid_contact": bool(ratio >= 1 - 1e-9) if np.isfinite(ratio) else True}
        if z is not None:
            zx, zr = energy(z["C"], z["F"], z["kind"], rc=None)
            d = zx - ex
            row.update(zoo_V_exact=round(zx, 4), zoo_round=z["round"], zoo_how=z["how"], zoo_minus_star=round(d, 4),
                       verdict=("lower" if d < -1e-6 * max(1, abs(ex)) else
                                "higher" if d > 1e-6 * max(1, abs(ex)) else "equal"))
        rows.append(row)
    doc = {"about": "His default (star) shapes, kept as a separate reference, against the zoo's best. Energy: "
                    "Module 02 static V, our exact evaluation (matches his eval_assembly to 1e-11 MeV). "
                    "'lower' means the zoo found a more bound static arrangement than his star shape. Module 05 "
                    "cores are drawn with M02 4He blocks whose tubes cross (contact ratio < 1), so their energies "
                    "are not those of a valid arrangement.",
           "zoo_state": str(state_path), "rows": rows,
           "counts": {k: sum(r.get("verdict") == k for r in rows) for k in ("lower", "equal", "higher")}}
    Path(out_path).write_text(json.dumps(doc, indent=1) + "\n")
    for r in rows:
        print(f"  {r['label']:5s} star {r['star_V_ours_exact']:+10.2f} (contact {r['star_min_contact_ratio']}) "
              f"zoo {r.get('zoo_V_exact')} r{r.get('zoo_round')} -> {r.get('verdict')}")
    print(doc["counts"])


HOSTS_DEFAULT = ("cake=lila@cake:ilk-lanes/zoo:/Users/lila/ilk-lanes/zoo/.ilk-remote/bin/ilk-python:9:2.0,"
                 "tosh=tosh:ilk-lanes/zoo:/home/tom/ilk-lanes/.venv-ref/bin/python:8:1.0")


def cmd_drive(rounds, base, hosts_spec):
    """The loop, run on gold (light: ssh, scp, merge, publish). Each round is split over the hosts by A^2 cost and
    capacity weight; each host runs `zoo.py step` detached (nohup) in its ilk-remote lane dir, which must hold this
    code (tools/ilk-remote HOST --lane zoo -- true). Stops by STOP_RULE or at the round cap."""
    import subprocess
    hosts = []
    for h in hosts_spec.split(","):
        name, rest = h.split("=")
        tgt, rdir, py, jobs, w = rest.split(":")
        hosts.append(dict(name=name, tgt=tgt, dir=rdir, py=py, jobs=int(jobs), w=float(w) * int(jobs)))
    wspec = ",".join(str(h["w"]) for h in hosts)
    work = ZOO / "state"
    work.mkdir(parents=True, exist_ok=True)
    rwork = "proto/clebsch/wallchart/data/zoo/state"
    ssh = ["ssh", "-o", "BatchMode=yes", "-o", "ServerAliveInterval=30"]

    def sh(h, cmd, check=True):
        return subprocess.run(ssh + [h["tgt"], cmd], check=check, capture_output=True, text=True)

    def launch(h, i, args, tag):
        cmd = (f"cd {h['dir']} && mkdir -p {rwork} && rm -f {rwork}/{tag}.done && "
               f"(OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nohup nice -n 5 {h['py']} proto/clebsch/wallchart/zoo.py "
               f"{args} --jobs {h['jobs']} --shard {wspec}:{i} > {rwork}/{tag}.log 2>&1; echo $? > {rwork}/{tag}.done)"
               f" < /dev/null > /dev/null 2>&1 &")
        sh(h, cmd)

    def wait_all(tag):
        while True:
            st = []
            for h in hosts:
                r = sh(h, f"cat {h['dir']}/{rwork}/{tag}.done 2>/dev/null", check=False)
                st.append(r.stdout.strip())
            if all(st):
                if any(x != "0" for x in st):
                    logs = [sh(h, f"tail -5 {h['dir']}/{rwork}/{tag}.log", check=False).stdout for h in hosts]
                    raise RuntimeError(f"{tag} failed: {st} {logs}")
                return
            time.sleep(15)

    def push(h, p):
        subprocess.run(["scp", "-q", str(p), f"{h['tgt']}:{h['dir']}/{rwork}/{p.name}"], check=True)

    def pull(h, name):
        subprocess.run(["scp", "-q", f"{h['tgt']}:{h['dir']}/{rwork}/{name}", str(work / name)], check=True)

    def clean(h, names):
        sh(h, "cd {}/{} && rm -f {}".format(h["dir"], rwork, " ".join(names)), check=False)

    r0 = work / "state-000.npz"
    t0 = time.time()
    if not r0.exists():
        for i, h in enumerate(hosts):
            launch(h, i, f"round0 {rwork}/r0-{h['name']}.npz", "r0")
        wait_all("r0")
        for h in hosts:
            pull(h, f"r0-{h['name']}.npz")
        cmd_merge(r0, [work / f"r0-{h['name']}.npz" for h in hosts])
        for h in hosts:
            (work / f"r0-{h['name']}.npz").unlink()
        cmd_publish(r0, 0, None, None, round(time.time() - t0, 1))
    hist = [json.loads(x) for x in (ZOO / "progress.jsonl").read_text().splitlines()]
    rnd = max(h["round"] for h in hist)
    small = 0
    for hh in hist:
        if hh["round"] > 0:
            small = small + 1 if (hh.get("pct_vs_prev") or 0) < 0.5 else 0
    while rnd < rounds and small < 3:
        rnd += 1
        t1 = time.time()
        prev = work / f"state-{rnd - 1:03d}.npz"
        cur = work / f"state-{rnd:03d}.npz"
        tag = f"s{rnd:03d}"
        for i, h in enumerate(hosts):
            push(h, prev)
            launch(h, i, f"step {rwork}/{prev.name} {rwork}/{tag}-{h['name']}.npz {rnd} --budget {base}", tag)
        wait_all(tag)
        for h in hosts:
            pull(h, f"{tag}-{h['name']}.npz")
            clean(h, [prev.name, f"{tag}-{h['name']}.npz", f"{tag}.done"])
        cmd_merge(cur, [work / f"{tag}-{h['name']}.npz" for h in hosts])
        for h in hosts:
            (work / f"{tag}-{h['name']}.npz").unlink()
        info = cmd_publish(cur, rnd, prev, r0, round(time.time() - t1, 1))
        if rnd > 2 and (rnd - 2) % 10:
            (work / f"state-{rnd - 2:03d}.npz").unlink(missing_ok=True)
        small = small + 1 if (info.get("pct_vs_prev") or 0) < 0.5 else 0
    print(f"drive: stopped at round {rnd} ({'stop rule' if small >= 3 else 'round cap'})", flush=True)


def main(argv):
    if not argv:
        print(__doc__)
        return
    cmd, opt, args = argv[0], {}, []
    it = iter(argv[1:])
    for a in it:
        if a.startswith("--"):
            opt[a[2:]] = next(it)
        else:
            args.append(a)
    jobs = int(opt.get("jobs", 4))
    if cmd == "fidelity":
        cmd_fidelity(args[0] if args else None)
    elif cmd == "round0":
        cmd_round0(args[0], jobs, opt.get("shard", "0/1"))
    elif cmd == "step":
        cmd_step(args[0], args[1], int(args[2]), jobs, opt.get("shard", "0/1"), float(opt.get("budget", 1.0)))
    elif cmd == "merge":
        cmd_merge(args[0], args[1:])
    elif cmd == "publish":
        cmd_publish(args[0], int(args[1]), opt.get("prev"), opt.get("r0"))
    elif cmd == "drive":
        cmd_drive(int(opt.get("rounds", 200)), float(opt.get("budget", 1.0)), opt.get("hosts", HOSTS_DEFAULT))
    elif cmd == "star":
        cmd_star(args[0] if args else None, args[1] if len(args) > 1 else HERE / "data" / "zoo_star.json")
    elif cmd == "compare":       # compare two states
        import collections
        a, b = load_state(args[0]), load_state(args[1])
        print(collections.Counter(v["how"].split(" +")[0][:12] for v in b.values()))
        ta, tb = sum(v["E"] for v in a.values()), sum(b[k]["E"] for k in a if k in b)
        print(f"total {ta:.1f} -> {tb:.1f} ({100 * (ta - tb) / abs(ta):.2f} %), "
              f"improved {sum(b[k]['E'] < a[k]['E'] - 1e-9 for k in a if k in b)}/{len(a)}, "
              f"min ratio {min(v['ratio'] for v in b.values()):.6f}")
        for k in [(2, 2), (3, 3), (6, 6), (8, 8), (12, 12), (6, 8), (26, 30), (82, 126)]:
            if k in a and k in b:
                print(k, round(a[k]["E"], 1), round(b[k]["E"], 1), b[k]["how"], round(b[k]["ratio"], 6))
    elif cmd == "bench":
        eng()
        for A in (4, 16, 56, 120, 208, 295):
            z = A * 2 // 5
            t0 = time.time()
            st = round0_one(z, A - z, 1)
            t1 = time.time()
            energy(st["C"], st["F"], st["kind"])
            t2 = time.time()
            rng = np.random.default_rng(0)
            s2, imp, rate = improve(st, {}, rng, 2.0)
            print(f"A={A}: round0 {t1 - t0:.2f} s, energy {t2 - t1:.3f} s, E0 {st['E']:.1f} -> {s2['E']:.1f} "
                  f"(2 s local, rate {rate:.2f}), ratio {st['ratio']:.3f}", flush=True)
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
