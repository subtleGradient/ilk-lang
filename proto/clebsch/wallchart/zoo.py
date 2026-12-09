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

LANE = os.environ.get("ZOO_LANE", "free")          # free: every nucleon moves; blocks: rigid M02 blocks
ZOO = HERE / "data" / ("zoo" if LANE == "free" else "zoo-" + LANE)
RC = float(os.environ.get("ZOO_RC", "6.0"))   # C2 near/far split (fm, centre distance)
CHUNK = 768         # pairs per vectorised block
OBJECTIVE = ("alternation, static V decides: E_static (Module 02 V) is the only acceptance and ranking criterion. "
             "The flow stage (flow/flow.py flow_align, centres fixed) proposes new orientations; static local "
             "sweeps follow; the result is kept only if E_static drops. flow_energy (F, MeV, not a binding "
             "energy) is recorded for every shape the flow stage scored. No weighted sum is used.")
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


def groups_of(st_or_blk, A):
    blk = st_or_blk.get("blk") if isinstance(st_or_blk, dict) else st_or_blk
    return np.arange(A) if blk is None else np.asarray(blk)


def contact_scale(C, F, kind, blk=None):
    """His exact_steric_contact_scale (M02 l.90-104): rays u = group centre - mean, each group rigid (a nucleon in
    the free lane, an M02 block in the blocks lane; his eval_assembly skips intra-block pairs the same way). Returns
    the smallest xi with all inter-group station pairs clear, for positions xi u_g + (C - centre_g). Pairs are
    visited nearest first; a pair at ray distance |du| cannot need xi > DT / |du| (C5)."""
    e = eng()
    A = len(C)
    if A < 2:
        return 1.0
    g = groups_of(blk, A)
    cen = C.mean(0)
    gc = np.zeros((g.max() + 1, 3))
    np.add.at(gc, g, C)
    gc /= np.bincount(g, minlength=len(gc))[:, None]
    u = gc[g] - cen
    Xl = np.einsum("itsk,ilk->itsl", e.LOC[kind], F) + (C - gc[g])[:, None, None, :]
    i, j = np.triu_indices(A, 1)
    du = u[i] - u[j]
    a = np.sum(du * du, axis=1)
    ok = a > 1e-18
    i, j, du, a = i[ok], j[ok], du[ok], a[ok]
    order = np.argsort(a)
    xi = 0.0
    for s_ in range(0, len(order), CHUNK):
        q = order[s_:s_ + CHUNK]
        bound = (e.DT + 2 * np.max(np.linalg.norm(C - gc[g], axis=1))) / np.sqrt(a[q[0]])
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


def apply_scale(C, blk, xi):
    """Move every group along its ray to scale xi (groups stay rigid)."""
    g = groups_of(blk, len(C))
    cen = C.mean(0)
    gc = np.zeros((g.max() + 1, 3))
    np.add.at(gc, g, C)
    gc /= np.bincount(g, minlength=len(gc))[:, None]
    return cen + xi * (gc[g] - cen) + (C - gc[g])


def restore_contact(C, F, kind, blk=None):
    return apply_scale(C, blk, max(1.0, contact_scale(C, F, kind, blk)))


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


def group_centres(C, g):
    gc = np.zeros((g.max() + 1, 3))
    np.add.at(gc, g, C)
    return gc / np.bincount(g, minlength=len(gc))[:, None]


def local_sweeps(st, rng, t_end, sig_c=0.08, sig_r=0.15):
    """Greedy rigid-group moves until t_end (a group is one nucleon in the free lane, one M02 block in the blocks
    lane). Each pass moves a spread set of groups at once, scored on their rows only (pairs inside a group are
    unchanged by a rigid move), keeps each move that lowers its rows and stays in contact, then rechecks the whole."""
    C, F, kind = st["C"].copy(), st["F"].copy(), st["kind"]
    A = len(C)
    g = groups_of(st, A)
    ng = g.max() + 1
    if A < 2 or ng < 2:
        return st, 0
    members = [np.nonzero(g == q)[0] for q in range(ng)]
    ext = float(np.max(np.linalg.norm(C - group_centres(C, g)[g], axis=1)))
    acc = tries = 0
    while time.time() < t_end:
        gc = group_centres(C, g)
        S = spread_set(gc, rng, RC + 2 * eng().rmax + 2 * ext) if ng > 6 else np.array([rng.integers(ng)])
        idx = np.sort(np.concatenate([members[q] for q in S]))
        gpos = np.searchsorted(idx, idx)
        owner = g[idx]
        X, T = stations(C, F, kind)
        e0, _ = row_v(idx, C, F, kind, X, T)
        C2, F2 = C.copy(), F.copy()
        mode = rng.random()
        cen = C.mean(0)
        d = np.zeros((ng, 3))
        R = np.repeat(np.eye(3)[None], ng, 0)
        if mode < 0.55:      # jitter
            d[S] = rng.normal(scale=sig_c, size=(len(S), 3))
            R[S] = axis_angle(rng.normal(scale=sig_r, size=(len(S), 3)))
        elif mode < 0.75:    # inward drift
            v = cen - gc[S]
            d[S] = 0.12 * v / np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-9) \
                + rng.normal(scale=0.03, size=(len(S), 3))
        elif mode < 0.9:     # rotation only, larger
            R[S] = axis_angle(rng.normal(scale=0.6, size=(len(S), 3)))
        else:                # flip: half turn about a perpendicular axis (free) or a random axis (blocks)
            if ng == A:
                R[S] = axis_angle(F[S][:, :, 0] * math.pi)
            else:
                ax = rng.normal(size=(len(S), 3))
                R[S] = axis_angle(ax / np.linalg.norm(ax, axis=1, keepdims=True) * math.pi)
        Rg = R[owner]
        C2[idx] = gc[owner] + d[owner] + np.einsum("pij,pj->pi", Rg, C[idx] - gc[owner])
        F2[idx] = Rg @ F[idx]
        X2, T2 = stations(C2, F2, kind)
        e1, r1 = row_v(idx, C2, F2, kind, X2, T2)
        de = np.zeros(ng)
        np.add.at(de, owner, e1 - e0)
        rmin = np.full(ng, np.inf)
        np.minimum.at(rmin, owner, r1)
        good = [q for q in S if de[q] < -1e-9 and rmin[q] >= 1.0]
        tries += len(S)
        _ = gpos
        if good:
            keep = np.concatenate([members[q] for q in good])
            C[keep], F[keep] = C2[keep], F2[keep]
            acc += len(good)
    en, ratio = energy(C, F, kind)
    if ratio < 1.0 - 1e-9 or not contact_ok(C, F, kind):
        # moves that were each fine but conflict through far-field neighbours: restore contact by his scale rule
        C = restore_contact(C, F, kind, st.get("blk"))
        en, ratio = energy(C, F, kind)
    out = dict(st, C=C, F=F, E=en, ratio=ratio)
    return out, acc / max(tries, 1)


def surface_point(C, rng, extra=0.0):
    d = rng.normal(size=3)
    d /= np.linalg.norm(d)
    cen = C.mean(0)
    proj = (C - cen) @ d
    return cen + d * (proj.max() + 2.2 * eng().rmax + extra)


# blocks lane: his Module 02 seed blocks (build_seed_blocks, as captured in assemblies_capture.json), rigid
BLOCK_ZN = {"4He": (2, 2), "3H": (1, 2), "3He": (2, 1), "d": (1, 1), "p": (1, 0), "n": (0, 1)}
_TEMPL = {}


def block_template(key):
    """(kind (k,), local centres (k, 3) about the block centre, frames (k, 3, 3)) of one M02 seed block."""
    if key not in _TEMPL:
        eng()
        seeds = json.loads(BA.CAPTURE.read_text())["m02"]["seeds"]
        tr = seeds[key]
        C = np.array([t["centre"] for t in tr], float)
        F = np.array([M.frame_from_z_and_ref(np.asarray(t["spin"], float), np.asarray(t["ref_e2"], float),
                                             float(t["gamma"])) for t in tr])
        _TEMPL[key] = (np.array([1 if t["kind"] == "p" else 0 for t in tr]), C - C.mean(0), F)
    return _TEMPL[key]


def partition(z, n):
    """Blocks lane rule (OURS): as many 4He as possible; then one 3H or 3He if the remainder allows (3H first when
    neutrons are in excess); then d; the rest single p and n (as his 11Li and 14C star shapes keep extra neutrons
    single)."""
    na = min(z // 2, n // 2)
    z, n = z - 2 * na, n - 2 * na
    out = ["4He"] * na
    if z >= 1 and n >= 2:
        out.append("3H")
        z, n = z - 1, n - 2
    elif z >= 2 and n >= 1:
        out.append("3He")
        z, n = z - 2, n - 1
    while z >= 1 and n >= 1:
        out.append("d")
        z, n = z - 1, n - 1
    return out + ["p"] * z + ["n"] * n


def place_block(key, centre, R):
    k, c, f = block_template(key)
    return k, centre[None] + c @ R.T, R[None] @ f


def round0_blocks(z, n, seed):
    """Blocks-lane round 0: the partition's blocks on a jittered random FCC cloud (wider spacing), random rigid
    turns, compressed to contact with his scale rule (blocks rigid, rays through block centres)."""
    rng = np.random.default_rng(seed)
    parts = partition(z, n)
    rng.shuffle(parts)
    pts = fcc_cloud(len(parts), rng, spacing=3.2) if len(parts) > 1 else np.zeros((1, 3))
    Rs = rand_rot(rng, len(parts))
    K, C, F, G = [], [], [], []
    for q, (key, p_, R) in enumerate(zip(parts, pts, Rs)):
        k, c, f = place_block(key, p_, R)
        K.append(k), C.append(c), F.append(f), G.append(np.full(len(k), q))
    kind, C, F, blk = np.concatenate(K), np.concatenate(C), np.concatenate(F), np.concatenate(G)
    C = C - C.mean(0)
    if len(parts) > 1:
        C = apply_scale(C, blk, contact_scale(C, F, kind, blk))
    en, ratio = energy(C, F, kind)
    return dict(Z=z, N=n, kind=kind, C=C, F=F, E=en, ratio=ratio, round=0, how="round0", blk=blk,
                bkeys=np.array(parts))


def add_group(st, kind_new, rng, key=None):
    """Neighbour seeding: one more nucleon (free) or block (blocks lane), dropped along a random ray onto the
    surface and bisected to contact."""
    C, F, kind = st["C"], st["F"], st["kind"]
    blk = st.get("blk")
    if key is None:
        k, c, f = np.array([kind_new]), np.zeros((1, 3)), rand_rot(rng, 1)
    else:
        k, c, f = place_block(key, np.zeros(3), rand_rot(rng, 1)[0])
    ext = float(np.max(np.linalg.norm(c, axis=1))) if len(c) else 0.0
    p_out = surface_point(C, rng, 2 * ext)
    cen = C.mean(0)
    K2 = np.concatenate([kind, k])
    F2 = np.concatenate([F, f])
    new = np.arange(len(C), len(C) + len(k))
    lo, hi = 0.0, 1.0   # fraction of the way from p_out to the centre
    for _ in range(14):
        mid = 0.5 * (lo + hi)
        C2 = np.vstack([C, p_out + mid * (cen - p_out) + c])
        if contact_ok(C2, F2, K2, idx=new):
            lo = mid
        else:
            hi = mid
    C2 = np.vstack([C, p_out + lo * (cen - p_out) + c])
    en, ratio = energy(C2, F2, K2)
    out = dict(C=C2, F=F2, kind=K2, E=en, ratio=ratio)
    if blk is not None:
        out["blk"] = np.concatenate([blk, np.full(len(k), blk.max() + 1)])
        out["bkeys"] = np.append(st["bkeys"], key)
    return out


def remove_group(st, kind_rm, rng, key=None):
    """Neighbour seeding: drop the least-bound nucleon of that kind (free) or block of that type (blocks)."""
    C, F, kind = st["C"], st["F"], st["kind"]
    blk = st.get("blk")
    if key is None:
        cand = [np.array([q]) for q in np.nonzero(kind == kind_rm)[0]]
    else:
        cand = [np.nonzero(blk == q)[0] for q in range(len(st["bkeys"])) if st["bkeys"][q] == key]
    if not cand:
        return None
    X, T = stations(C, F, kind)
    allidx = np.sort(np.concatenate(cand))
    rowe, _ = row_v(allidx, C, F, kind, X, T)
    tot = [rowe[np.searchsorted(allidx, m)].sum() for m in cand]
    r = cand[int(np.argmax(tot))] if rng.random() < 0.7 else cand[rng.integers(len(cand))]
    keep = np.ones(len(C), bool)
    keep[r] = False
    en, ratio = energy(C[keep], F[keep], kind[keep])
    out = dict(C=C[keep], F=F[keep], kind=kind[keep], E=en, ratio=ratio)
    if blk is not None:
        gone = int(blk[r[0]])
        nb = blk[keep]
        out["blk"] = np.where(nb > gone, nb - 1, nb)
        out["bkeys"] = np.delete(st["bkeys"], gone)
    return out


def swap_kind(st, frm, rng):
    """Isospin swap from a same-A neighbour (free lane): turn one nucleon of kind frm into the other kind."""
    C, F, kind = st["C"], st["F"], st["kind"].copy()
    idx = np.nonzero(kind == frm)[0]
    if len(idx) == 0:
        return None
    r = rng.choice(idx)
    kind[r] = 1 - frm
    if not contact_ok(C, F, kind, idx=np.array([r])):
        C = restore_contact(C, F, kind)
    en, ratio = energy(C, F, kind)
    return dict(C=C, F=F, kind=kind, E=en, ratio=ratio)


NBR_FREE = ((-1, 0), (0, -1), (1, 0), (0, 1), (1, -1), (-1, 1))
NBR_BLOCKS = ((-1, 0), (0, -1), (1, 0), (0, 1), (-1, -1), (1, 1), (-1, -2), (1, 2), (-2, -1), (2, 1), (-2, -2), (2, 2))


def improve(st, nbrs, rng, budget):
    """One round for one nuclide: neighbour-seeded candidates, then greedy local sweeps on the best."""
    import collections
    t0 = time.time()
    z, n = st["Z"], st["N"]
    blocks = st.get("blk") is not None
    cands = []
    for (dz, dn), nb in nbrs.items():
        if nb is None or time.time() - t0 > 0.35 * budget:
            continue
        c = None
        if blocks:
            mine, theirs = collections.Counter(partition(z, n)), collections.Counter(partition(z + dz, n + dn))
            plus, minus = mine - theirs, theirs - mine
            if sum(plus.values()) == 1 and not minus:
                c = add_group(nb, None, rng, key=next(iter(plus)))
            elif sum(minus.values()) == 1 and not plus:
                c = remove_group(nb, None, rng, key=next(iter(minus)))
        elif dz + dn == -1:    # neighbour has one fewer: add one
            c = add_group(nb, 1 if dz == -1 else 0, rng)
        elif dz + dn == 1:     # one more: remove one
            c = remove_group(nb, 1 if dz == 1 else 0, rng)
        elif dz + dn == 0:     # same A, isospin swap: neighbour (z+1, n-1) has one proton too many
            c = swap_kind(nb, 1 if dz == 1 else 0, rng)
        if c is not None and c["ratio"] >= 1.0 - 1e-9:
            c["how"] = f"from ({z + dz},{n + dn})"
            cands.append(c)
    best = st
    for c in cands:
        if c["E"] < best["E"] - 1e-9:
            best = dict(st, **c)
    t_end = t0 + budget
    out, rate = local_sweeps(best, rng, t_end)
    if out["E"] < st["E"] - 1e-9 and out["ratio"] >= 1.0 - 1e-9:
        how = best.get("how", "") if best is not st else ""
        return dict(out, how=(how + " + local" if how else "local"), F_flow=float("nan")), True, rate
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
        how=np.array([states[k].get("how", "") for k in keys]),
        F_flow=np.array([states[k].get("F_flow", np.nan) for k in keys], float),
        flow_round=np.array([states[k].get("flow_round", -1) for k in keys], int),
        blk=np.concatenate([states[k]["blk"] if states[k].get("blk") is not None
                            else np.full(len(states[k]["C"]), -1) for k in keys]),
        bkey=np.concatenate([states[k]["bkeys"][states[k]["blk"]] if states[k].get("blk") is not None
                             else np.full(len(states[k]["C"]), "") for k in keys]).astype("U4"))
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
        st = out[(int(z), int(n))]
        if "F_flow" in d:
            st["F_flow"], st["flow_round"] = float(d["F_flow"][q]), int(d["flow_round"][q])
        if "blk" in d and d["blk"][a] >= 0:
            blk = d["blk"][a:b]
            st["blk"] = blk
            keys = np.empty(blk.max() + 1, dtype="U4")
            keys[blk] = d["bkey"][a:b]
            st["bkeys"] = keys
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
    return round0_one(z, n, seed) if LANE == "free" else round0_blocks(z, n, seed)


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
        nbrs = {d: states.get((z + d[0], n + d[1])) for d in (NBR_FREE if LANE == "free" else NBR_BLOCKS)}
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
    """Merge shard and stage outputs; where a nuclide appears twice the lower energy wins (ties: the first)."""
    st = {}
    for p in parts:
        for k, v in load_state(p).items():
            if k not in st or v["E"] < st[k]["E"] - 1e-9:
                st[k] = v
            elif abs(v["E"] - st[k]["E"]) <= 1e-9 and np.isfinite(v.get("F_flow", np.nan)):
                st[k]["F_flow"], st[k]["flow_round"] = v["F_flow"], v["flow_round"]   # same shape, now scored
    save_state(out, st)
    print(f"merged {len(st)} -> {out}")
    return st


# ------------------------------------------------------------------------------------------------- flow stage
def assembly_of(st):
    """A zoo state as a flow/flow.py assembly (full precision, centred)."""
    e = eng()
    cen = st["C"].mean(0)
    tr = []
    for q in range(len(st["C"])):
        k = "p" if st["kind"][q] == 1 else "n"
        tr.append({"kind": k, "centre": (st["C"][q] - cen).tolist(), "frame": st["F"][q].tolist(), "b_u": BA.B_U[k],
                   "scale_fm": float(e.lam[k]), "r_t_fm": e.scales["r_t" + k], "L_fm": e.scales["L_" + k]})
    return {"trefoils": tr}


def flow_score(flow, st):
    """F (MeV) of a shape as it stands, exactly as flow_align's F_input."""
    P = flow.Problem(assembly_of(st))
    with flow.torch.no_grad():
        return float(P.energy(P.R0[None], P.c0[None], 0.0, sign=flow.SIGN)[0])


def cmd_flowstage(inp, out, rnd, seconds, restarts, steps, base):
    """Free lane, tosh GPU: for the nuclides flowed least recently (then smallest A), flow_align the orientations
    (centres fixed), restore contact if a turn created overlap, run static local sweeps for the usual budget, and
    keep the result only if E_static drops (OBJECTIVE). Every nuclide visited gets F_flow recorded for its kept
    shape. Stops starting new nuclides after `seconds`."""
    sys.path.insert(0, str(HERE / "flow"))
    import flow
    eng()
    states = load_state(inp)
    order = sorted((k for k in states if k[0] + k[1] >= 2),
                   key=lambda k: (states[k].get("flow_round", -1), k[0] + k[1], k))
    t0 = time.time()
    res, acc, ab = {}, 0, []
    for key in order:
        if time.time() - t0 > seconds:
            break
        st = states[key]
        A = key[0] + key[1]
        rng = np.random.default_rng(hash((rnd, key, "flow")) & 0xFFFFFFFF)
        # matched control (from round 7): a random half gets the same extra local-sweep budget, no flow proposal
        if np.random.default_rng(hash((rnd, key, "arm")) & 0xFFFFFFFF).random() < 0.5:
            t1 = time.time()
            cand, _ = local_sweeps(st, rng, time.time() + budget_for(A, base))
            win = cand["E"] < st["E"] - 1e-9 and cand["ratio"] >= 1.0 - 1e-9
            res[key] = dict(cand, how="control + local", round=rnd, F_flow=float("nan")) if win else st
            ab.append({"Z": key[0], "N": key[1], "A": A, "arm": "control", "E_in": st["E"],
                       "E_out": cand["E"] if win else st["E"], "improved": bool(win), "s": round(time.time() - t1, 2)})
            continue
        t1 = time.time()
        frames, f_best, info = flow.flow_align(assembly_of(st), restarts=restarts, steps=steps, seed=rnd)
        Fn = np.array(frames)
        C = st["C"]
        if not contact_ok(C, Fn, st["kind"]):
            C = restore_contact(C, Fn, st["kind"])
        en, ratio = energy(C, Fn, st["kind"])
        cand, _ = local_sweeps(dict(st, C=C, F=Fn, E=en, ratio=ratio), rng, time.time() + budget_for(A, base))
        win = cand["E"] < st["E"] - 1e-9 and cand["ratio"] >= 1.0 - 1e-9
        if win:
            res[key] = dict(cand, how="flow + local", round=rnd, F_flow=flow_score(flow, cand), flow_round=rnd)
            acc += 1
        else:
            res[key] = dict(st, F_flow=info["F_input"], flow_round=rnd)
        ab.append({"Z": key[0], "N": key[1], "A": A, "arm": "flow", "E_in": st["E"], "E_out": res[key]["E"],
                   "improved": bool(win), "s": round(time.time() - t1, 2)})
        if len(res) % 25 == 0:
            print(f"  flow {rnd}: {len(res)} visited, {acc} accepted, {time.time() - t0:.0f} s", flush=True)
    save_state(out, res)
    write_atomic(Path(str(out) + ".ab.json"), json.dumps({"round": rnd, "rows": ab}) + "\n")
    print(f"flow {rnd}: {len(res)} visited (A up to {max((k[0] + k[1] for k in res), default=0)}), {acc} accepted, "
          f"{time.time() - t0:.0f} s -> {out}", flush=True)


# --------------------------------------------------------------------------------------------- Pauli stand-in
PAULI = ("OURS, a re-ranking stand-in only (not his, not used by the search): V_Pauli = kappa sum over like pairs "
         "(pp, nn) of (1 + s_i.s_j)/2 G_S S2_ij fac_ij, kappa = 1, near pairs (< RC) only. Two identical nucleons "
         "in spatially symmetric contact must be a spin singlet; this removes Module 02's G_S contact attraction "
         "for the spin-parallel (triplet-like) share of every like pair, so stacks of aligned like nucleons stop "
         "paying. It stands in for Module 04's antisymmetrisation, which the static V lacks (M02 l.15-19).")


def pauli_v(C, F, kind):
    e = eng()
    A = len(C)
    if A < 2:
        return 0.0
    i, j = np.triu_indices(A, 1)
    D = np.linalg.norm(C[i] - C[j], axis=1)
    m = (kind[i] == kind[j]) & (D < RC)
    i, j = i[m], j[m]
    if not len(i):
        return 0.0
    X, T = stations(C, F, kind)
    s2 = np.zeros(len(i))
    for a in range(0, len(i), CHUNK):
        q = slice(a, a + CHUNK)
        s2[q] = pair_terms(X[i[q]], X[j[q]], T[i[q]], T[j[q]], e.RT[kind[i[q]]], e.RT[kind[j[q]]])[0]
    fac = e.DS[kind[i]] * e.DS[kind[j]] / (4.0 * np.pi * e.NT)
    w = 0.5 * (1.0 + np.einsum("pk,pk->p", F[i, :, 2], F[j, :, 2]))
    return float(np.sum(w * e.k["GS"] * s2 * fac))


def cmd_pauli(specs, out_path=None):
    """Re-rank the candidates we keep per nuclide (LABEL=state.npz for each lane or kept round, plus his star shapes
    for the 25 paper nuclides) by E_static + V_Pauli. Writes data/zoo_pauli_rerank.json."""
    eng()
    cands = {}
    for sp in specs:
        lab, path = sp.split("=", 1)
        for k, st in load_state(path).items():
            cands.setdefault(k, []).append((lab, st["C"], st["F"], st["kind"], st["E"]))
    asm = json.loads(BA.OUT.read_text())
    for e_ in asm["nuclides"]:
        v = next(x for x in e_["variants"] if x["default"])
        C = np.array([t["centre"] for t in v["trefoils"]], float)
        F = np.array([t["frame"] for t in v["trefoils"]], float)
        kind = np.array([1 if t["kind"] == "p" else 0 for t in v["trefoils"]])
        en, ratio = energy(C, F, kind)
        lab = "star " + v["key"] + ("" if ratio >= 1 - 1e-6 else " (tubes cross)")
        cands.setdefault((e_["Z"], e_["N"]), []).append((lab, C, F, kind, en))
    rows = []
    for k in sorted(cands, key=lambda t: (t[0] + t[1], t[0])):
        if len(cands[k]) < 2:
            continue
        lst = []
        for lab, C, F, kind, en in cands[k]:
            vp = pauli_v(C, F, kind)
            lst.append({"candidate": lab, "E_static": round(en, 3), "V_pauli": round(vp, 3),
                        "E_static_plus_pauli": round(en + vp, 3)})
        if len(lst) < 2:
            continue
        for key, name in (("E_static", "rank_static"), ("E_static_plus_pauli", "rank_pauli")):
            for r_, x in enumerate(sorted(lst, key=lambda x: x[key])):
                x[name] = r_ + 1
        rows.append({"Z": k[0], "N": k[1], "card_id": card_id(*k), "candidates": lst,
                     "winner_static": min(lst, key=lambda x: x["E_static"])["candidate"],
                     "winner_pauli": min(lst, key=lambda x: x["E_static_plus_pauli"])["candidate"]})
    flips = [r for r in rows if r["winner_static"] != r["winner_pauli"]]
    doc = {"about": "Re-ranking of the candidates the zoo keeps, by an OURS Pauli stand-in. Ranking only; the "
                    "search still minimises E_static.", "definition": PAULI, "inputs": specs,
           "n_nuclides": len(rows), "n_winner_changes": len(flips), "rows": rows}
    p = Path(out_path) if out_path else HERE / "data" / "zoo_pauli_rerank.json"
    write_atomic(p, json.dumps(doc, indent=1) + "\n")
    print(f"pauli: {len(rows)} nuclides with >= 2 candidates, winner changes {len(flips)} -> {p}")
    for r in flips[:30]:
        print(f"  {r['card_id']}: static {r['winner_static']} -> pauli {r['winner_pauli']}")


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
        if st.get("blk") is not None:
            tr[-1]["block"] = f"{st['bkeys'][st['blk'][q]]}#{int(st['blk'][q])}"
    ff = st.get("F_flow", np.nan)
    return {"lane": LANE, "card_id": card_id(st["Z"], st["N"]), "Z": st["Z"], "N": st["N"], "A": st["Z"] + st["N"],
            "energy": round(st["E"], 4), "round": st["round"], "how": st.get("how", ""),
            "min_contact_ratio": round(st["ratio"], 4) if np.isfinite(st["ratio"]) else None,
            "flow_energy_MeV": round(float(ff), 4) if np.isfinite(ff) else None,
            "provenance": "OURS", "tier": "rough", "trefoils": tr}


def write_atomic(path, text):
    tmp = Path(str(path) + ".tmp")
    tmp.write_text(text)
    os.replace(tmp, path)


def cmd_publish(state_path, rnd, prev_path=None, r0_path=None, seconds=None, extra=None):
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
    import collections
    info["won_by"] = dict(collections.Counter(st[k].get("how", "").split(" +")[0].split(" (")[0]
                                              for k in keys if st[k]["round"] == rnd))
    info.update(extra or {})
    index, written = [], 0
    for k in keys:
        s_ = st[k]
        cid = card_id(*k)
        old = old_index.get(k)
        ff = s_.get("F_flow", np.nan)
        ffr = round(float(ff), 4) if np.isfinite(ff) else None
        if old is None or old.get("round") != s_["round"] or abs(old.get("energy", 0) - round(s_["E"], 4)) > 1e-9 \
                or old.get("flow_energy") != ffr \
                or not (ZOO / "best" / f"{cid}.json").exists():
            txt = json.dumps(nuclide_json(s_), separators=(",", ":")) + "\n"
            write_atomic(ZOO / "best" / f"{cid}.json", txt)
            h = hashlib.sha256(txt.encode()).hexdigest()[:16]
            written += 1
        else:
            h = old["sha256_16"]
        index.append({"card_id": cid, "Z": k[0], "N": k[1], "A": k[0] + k[1], "energy": round(s_["E"], 4),
                      "round": s_["round"], "how": s_.get("how", ""), "flow_energy": ffr,
                      "flow_round": s_.get("flow_round", -1), "provenance": "OURS", "tier": "rough",
                      "file": f"best/{cid}.json", "sha256_16": h})
    info["files_written"] = written
    e = eng()
    doc = {
        "about": "The trefoil zoo: one best-known arrangement of Z proton and N neutron (2,3) trefoils per nuclide, "
                 "found by our anytime search on Module 02's static energy. OURS, UNRATIFIED, every shape tier "
                 "'rough'. This index lists every nuclide; each shape is in best/<card_id>.json (sha256_16 = first "
                 "16 hex of the file's sha256).",
        "provenance": "OURS", "lane": LANE, "objective": OBJECTIVE, "round": rnd, "n_nuclides": len(keys),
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


HOSTS_DEFAULT = ("cake=lila@cake:ilk-lanes/zoo:/Users/lila/ilk-lanes/zoo/.ilk-remote/bin/ilk-python:8:1.16,"
                 "tosh=tosh:ilk-lanes/zoo:/home/tom/ilk-lanes/.venv-ref/bin/python:7:1.0")
# round 1 timing (cake 18 weight units in 640 s, tosh 8 in 370 s) puts a cake job at ~1.16 tosh jobs; tosh keeps
# 7 jobs because the blocks lane (1 core) shares it (the flow stage was dropped after round 6, README)


def cross_seed(state_path, blocks_state, rnd):
    """Seeding move (free lane, from round 7): where the blocks lane's best has a lower static energy, adopt it as an
    unconstrained free-lane start (block ids dropped; same energy function, so E carries over). Returns the count."""
    if not Path(blocks_state).exists():
        return 0
    st = load_state(state_path)
    bl = load_state(blocks_state)
    n = 0
    for k, b in bl.items():
        if k in st and b["E"] < st[k]["E"] - 1e-9 and b["ratio"] >= 1.0 - 1e-9:
            st[k] = dict(Z=k[0], N=k[1], C=b["C"], F=b["F"], kind=b["kind"], E=b["E"], ratio=b["ratio"], round=rnd,
                         how="seed: blocks lane", F_flow=float("nan"), flow_round=st[k].get("flow_round", -1))
            n += 1
    if n:
        save_state(state_path, st)
    return n


FLOW_PY = ("env FLOW_DEVICE=cuda uv run --no-project --index https://download.pytorch.org/whl/cu126 "
           "--index-strategy unsafe-best-match --with torch==2.7.1 --with numpy --with scipy python")


def cmd_drive(rounds, base, hosts_spec, flow_spec=None):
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
    rwork = f"proto/clebsch/wallchart/data/{ZOO.name}/state"
    envs = f"ZOO_LANE={LANE} ZOO_AMAX={os.environ.get('ZOO_AMAX', '999')} OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1"
    fl = None
    if flow_spec and LANE == "free":
        fh, fsec, fres, fsteps = flow_spec.split(":")
        fl = dict(h=next(h for h in hosts if h["name"] == fh), sec=float(fsec), res=int(fres), steps=int(fsteps))
    ssh = ["ssh", "-o", "BatchMode=yes", "-o", "ServerAliveInterval=30"]

    def sh(h, cmd, check=True):
        return subprocess.run(ssh + [h["tgt"], cmd], check=check, capture_output=True, text=True)

    def launch(h, i, args, tag, py=None):
        # only the redirected subshell may go to the background; '&&' before it would background the whole list
        # and keep ssh's stdout open until the job ends
        cmd = (f"cd {h['dir']} && mkdir -p {rwork} && rm -f {rwork}/{tag}.done; "
               f"(env {envs} nohup nice -n 5 {py or h['py']} proto/clebsch/wallchart/zoo.py "
               f"{args} --jobs {h['jobs']} --shard {wspec}:{i} > {rwork}/{tag}.log 2>&1; echo $? > {rwork}/{tag}.done)"
               f" < /dev/null > /dev/null 2>&1 &")
        sh(h, cmd)

    def wait_all(tag, hs=None, fatal=True):
        hs = hs or hosts
        while True:
            st = []
            for h in hs:
                r = sh(h, f"cat {h['dir']}/{rwork}/{tag}.done 2>/dev/null", check=False)
                st.append(r.stdout.strip())
            if all(st):
                if any(x != "0" for x in st):
                    logs = [sh(h, f"tail -5 {h['dir']}/{rwork}/{tag}.log", check=False).stdout for h in hs]
                    if fatal:
                        raise RuntimeError(f"{tag} failed: {st} {logs}")
                    print(f"{tag} failed (skipped): {st} {logs}", flush=True)
                    return False
                return True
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
        extra = {}
        prev0 = prev            # the published previous round; the stop rule compares against it
        if LANE == "free":
            bdir = HERE / "data" / "zoo-blocks" / "state"
            bst = sorted(bdir.glob("state-*.npz"))
            if bst:
                seeded = work / f"seeded-{rnd:03d}.npz"
                import shutil
                shutil.copy(prev, seeded)
                extra["crossseed_adopted"] = cross_seed(seeded, bst[-1], rnd)
                extra["crossseed_from"] = bst[-1].name
                if extra["crossseed_adopted"]:
                    prev = seeded
        for i, h in enumerate(hosts):
            push(h, prev)
            launch(h, i, f"step {rwork}/{prev.name} {rwork}/{tag}-{h['name']}.npz {rnd} --budget {base}", tag)
        if fl:
            launch(fl["h"], 0, f"flowstage {rwork}/{prev.name} {rwork}/{tag}-flow.npz {rnd} --seconds {fl['sec']} "
                               f"--restarts {fl['res']} --steps {fl['steps']} --budget {base}", tag + "f", py=FLOW_PY)
        wait_all(tag)
        parts = [work / f"{tag}-{h['name']}.npz" for h in hosts]
        for h in hosts:
            pull(h, f"{tag}-{h['name']}.npz")
        if fl and wait_all(tag + "f", [fl["h"]], fatal=False):
            pull(fl["h"], f"{tag}-flow.npz")
            parts.append(work / f"{tag}-flow.npz")
            try:
                pull(fl["h"], f"{tag}-flow.npz.ab.json")
                ab = json.loads((work / f"{tag}-flow.npz.ab.json").read_text())["rows"]
                (ZOO / "flow_ab").mkdir(exist_ok=True)
                os.replace(work / f"{tag}-flow.npz.ab.json", ZOO / "flow_ab" / f"round-{rnd:03d}.json")
                for arm in ("flow", "control"):
                    r_ = [x for x in ab if x["arm"] == arm]
                    extra[f"ab_{arm}"] = {"n": len(r_), "improved": sum(x["improved"] for x in r_),
                                          "dE_sum": round(sum(x["E_out"] - x["E_in"] for x in r_), 3)}
            except (subprocess.CalledProcessError, OSError, ValueError):
                pass
        for h in hosts:
            clean(h, [prev.name, f"{tag}-{h['name']}.npz", f"{tag}.done", f"{tag}-flow.npz", f"{tag}f.done",
                      f"{tag}-flow.npz.ab.json"])
        cmd_merge(cur, parts)
        for p in parts:
            p.unlink(missing_ok=True)
        info = cmd_publish(cur, rnd, prev0, r0, round(time.time() - t1, 1), extra)
        if prev.name.startswith("seeded-"):
            prev.unlink(missing_ok=True)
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
        cmd_drive(int(opt.get("rounds", 200)), float(opt.get("budget", 1.0)), opt.get("hosts", HOSTS_DEFAULT),
                  opt.get("flow"))
    elif cmd == "flowstage":
        cmd_flowstage(args[0], args[1], int(args[2]), float(opt.get("seconds", 400)), int(opt.get("restarts", 4)),
                      int(opt.get("steps", 150)), float(opt.get("budget", 1.0)))
    elif cmd == "pauli":
        cmd_pauli(args, opt.get("out"))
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
