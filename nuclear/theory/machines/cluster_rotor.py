#!/usr/bin/env python3
"""Property machine #3: cluster-rotor.

alpha-conjugate nuclei (Z = N = 2n) as rigid arrangements of n sealed alpha
blocks, using the alpha-centre coordinates written by machine #1 (alpha-bond,
nuclear/cards/data/derived/alpha-bond-geometry.json). From those coordinates:

  intrinsic quadrupole tensor  Q_ij = sum_alpha 2e (3 x_i x_j - r^2 d_ij)     (A-CR-2)
  rigid inertia tensor         I_ij = M_alpha sum_alpha (r^2 d_ij - x_i x_j)  (A-CR-3)
  rotor Hamiltonian            H = 1/2 sum_kl (I^-1)_kl J_k J_l               (A-CR-4)
  allowed J = 2 states         body tensors T (traceless symmetric) with
                               g T g^T = T for every proper rotation g that
                               maps the alpha set onto itself (bosonic alphas,
                               A-CR-5)
  E(2+_1)                      lowest eigenvalue of H on that subspace
  B(E2; 2+ -> 0+)_bare         <T, Q>^2 / (24 pi)   (= Q0^2/16pi when axial)
  B(E2)_obs                    T_2^2 B_bare, T_2 = 5/(5 + 2 Sigma_bar)  (NG L1143-1144)
  beta2                        sqrt(5 pi) Q0 / (3 Z R0^2), R0 = 1.2 A^(1/3) fm
                               (Raman convention; conventional, A-CR-7)

NG text used: additive 12C rotor and Plebanski B(E2) (L1219-1226, Sigma_bar = 0.240),
Plebanski factor (L1140-1148, L1167), alpha geometry (L1351, L1383).

Two geometry variants (frozen in nuclear/theory/results/cluster-rotor-prereg.md):
  raw     s = 1: machine #1 coordinates as written (zero measured input)
  scaled  coordinates times s = S_RADIUS, a single global factor set from measured
          charge radii of 12C..28Si (machine #1's calibration set); E2 data never
          enter s.

Stdlib only.
  python3 -B nuclear/theory/machines/cluster_rotor.py --predict      # table, no measured E2 data
  python3 -B nuclear/theory/machines/cluster_rotor.py --score [--outdir DIR]
"""
import argparse
import csv
import gzip
import hashlib
import json
import math
import os
import sys

UPSTREAM_REV = "d2bda8d83b861568d0b79c8ab5d3c7d25769c766"
HBAR_C = 197.3269804
M_P, M_N = 938.272088, 939.565420     # Module 04 constants (L46), as machine #2
E_ALPHA = -28.243                      # NG L892/L934
M_ALPHA = 2 * M_P + 2 * M_N + E_ALPHA  # NG L934 / M04 L3183
R_E_ALPHA = 1.690                      # NG L892
SIGMA_BAR = 0.240                      # NG L1226 (12C), used for every nucleus (A-CR-6)
T2 = 5.0 / (5.0 + 2.0 * SIGMA_BAR)     # NG L1143
R0 = 1.2                               # fm, beta2 convention only
WU_E2 = 0.05940                        # e^2 fm^4 per A^(4/3): ENSDF Weisskopf unit for E2
CAL_MAX_A = 28                         # error-model calibration split, as machine #1
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
GEOM = os.path.join(ROOT, "nuclear/cards/data/derived/alpha-bond-geometry.json")
GEOM_SHA = "d8eeadfb3c49e196f010098e5913da66807ead81b0ba2f73b255680dedc22bad"
ASSUMPTIONS = ["A1", "A8", "A11", "A13", "A27", "A28", "A29",
               "A-CR-1", "A-CR-2", "A-CR-3", "A-CR-4", "A-CR-5", "A-CR-6"]
TOL = 2e-3   # coords_fm are rounded to 1e-4 fm in the geometry file


# ---------------------------------------------------------------- linear algebra
def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))]
            for i in range(len(a))]


def transpose(a):
    return [list(r) for r in zip(*a)]


def frob(a, b):
    return sum(a[i][j] * b[i][j] for i in range(3) for j in range(3))


def jacobi_eig(a):
    """Symmetric eigen-decomposition (cyclic Jacobi). Returns (values, vectors as columns)."""
    n = len(a)
    a = [row[:] for row in a]
    v = [[float(i == j) for j in range(n)] for i in range(n)]
    for _ in range(100):
        off = sum(a[i][j] ** 2 for i in range(n) for j in range(n) if i != j)
        if off < 1e-26:
            break
        for p in range(n):
            for q in range(p + 1, n):
                if abs(a[p][q]) < 1e-300:
                    continue
                th = (a[q][q] - a[p][p]) / (2 * a[p][q])
                t = (1.0 if th >= 0 else -1.0) / (abs(th) + math.sqrt(th * th + 1))
                c = 1 / math.sqrt(t * t + 1)
                s = t * c
                for k in range(n):
                    akp, akq = a[k][p], a[k][q]
                    a[k][p], a[k][q] = c * akp - s * akq, s * akp + c * akq
                for k in range(n):
                    apk, aqk = a[p][k], a[q][k]
                    a[p][k], a[q][k] = c * apk - s * aqk, s * apk + c * aqk
                for k in range(n):
                    vkp, vkq = v[k][p], v[k][q]
                    v[k][p], v[k][q] = c * vkp - s * vkq, s * vkp + c * vkq
    vals = [a[i][i] for i in range(n)]
    order = sorted(range(n), key=lambda i: vals[i])
    return [vals[i] for i in order], [[v[k][i] for i in order] for k in range(n)]


def inv3(m):
    a, b, c = m[0]
    d, e, f = m[1]
    g, h, i = m[2]
    det = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    return [[(e * i - f * h) / det, (c * h - b * i) / det, (b * f - c * e) / det],
            [(f * g - d * i) / det, (a * i - c * g) / det, (c * d - a * f) / det],
            [(d * h - e * g) / det, (b * g - a * h) / det, (a * e - b * d) / det]]


# J = 2 space: orthonormal (Frobenius) basis of real traceless symmetric 3x3 tensors
def _basis():
    r2, r6 = math.sqrt(2), math.sqrt(6)
    z = [[0.0] * 3 for _ in range(3)]
    out = []
    for (i, j) in [(0, 1), (0, 2), (1, 2)]:
        m = [r[:] for r in z]
        m[i][j] = m[j][i] = 1 / r2
        out.append(m)
    out.append([[1 / r2, 0, 0], [0, -1 / r2, 0], [0, 0, 0]])
    out.append([[-1 / r6, 0, 0], [0, -1 / r6, 0], [0, 0, 2 / r6]])
    return out


BASIS = _basis()
LGEN = [[[0, 0, 0], [0, 0, -1], [0, 1, 0]],
        [[0, 0, 1], [0, 0, 0], [-1, 0, 0]],
        [[0, -1, 0], [1, 0, 0], [0, 0, 0]]]   # (L_k)_ij = -eps_kij


def ad(k, t):
    lt, tl = matmul(LGEN[k], t), matmul(t, LGEN[k])
    return [[lt[i][j] - tl[i][j] for j in range(3)] for i in range(3)]


def superop(fn):
    """5x5 matrix of a linear map on tensors, in BASIS."""
    cols = [fn(b) for b in BASIS]
    return [[frob(BASIS[i], cols[j]) for j in range(5)] for i in range(5)]


AD = [superop(lambda t, k=k: ad(k, t)) for k in range(3)]


def rotor_h(inertia):
    """H = 1/2 sum_kl (I^-1)_kl J_k J_l with J_k = i ad_k, in MeV (inertia in MeV fm^2)."""
    ii = inv3(inertia)
    h = [[0.0] * 5 for _ in range(5)]
    for k in range(3):
        for l in range(3):
            prod = matmul(AD[k], AD[l])
            for a in range(5):
                for b in range(5):
                    h[a][b] -= 0.5 * HBAR_C ** 2 * ii[k][l] * 0.5 * (prod[a][b] + prod[b][a])
    return h


def self_test():
    cas = [[0.0] * 5 for _ in range(5)]
    for k in range(3):
        p = matmul(AD[k], AD[k])
        for a in range(5):
            for b in range(5):
                cas[a][b] -= p[a][b]
    assert all(abs(cas[a][b] - 6.0 * (a == b)) < 1e-12 for a in range(5) for b in range(5)), "J^2 != 6"
    # asymmetric top J = 2 (H = A Jx^2 + B Jy^2 + C Jz^2): 4A+B+C, A+4B+C, A+B+4C,
    # 2(A+B+C) +- 2 sqrt((A-B)^2 + (A-C)(B-C))
    a_, b_, c_ = 1.0, 0.7, 0.3
    inertia = [[HBAR_C ** 2 / (2 * x) if i == j else 0.0 for j, x in enumerate((a_, b_, c_))]
               for i in range(3)]
    vals, _ = jacobi_eig(rotor_h(inertia))
    root = 2 * math.sqrt((a_ - b_) ** 2 + (a_ - c_) * (b_ - c_))
    want = sorted([4 * a_ + b_ + c_, a_ + 4 * b_ + c_, a_ + b_ + 4 * c_,
                   2 * (a_ + b_ + c_) + root, 2 * (a_ + b_ + c_) - root])
    assert all(abs(x - y) < 1e-10 for x, y in zip(vals, want)), (vals, want)


# ---------------------------------------------------------------- geometry
def norm(v):
    return math.sqrt(sum(x * x for x in v))


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def frame(a, b):
    e1 = [x / norm(a) for x in a]
    d = sum(x * y for x, y in zip(b, e1))
    p = [x - d * y for x, y in zip(b, e1)]
    e2 = [x / norm(p) for x in p]
    return [e1, e2, cross(e1, e2)]   # rows


def rotation_group(pts):
    """Proper rotations about the origin that permute pts. None = continuous (collinear)."""
    nz = [p for p in pts if norm(p) > TOL]
    if not nz:
        return [[[float(i == j) for j in range(3)] for i in range(3)]]
    a = nz[0]
    b = next((p for p in nz if norm(cross(a, p)) > 1e-3 * norm(a) * norm(p)), None)
    if b is None:
        return None
    fa = frame(a, b)
    ab = sum(x * y for x, y in zip(a, b))
    key = sorted(tuple(round(x, 5) for x in p) for p in pts)
    group = []
    for c in pts:
        if abs(norm(c) - norm(a)) > TOL:
            continue
        for d in pts:
            if abs(norm(d) - norm(b)) > TOL or abs(sum(x * y for x, y in zip(c, d)) - ab) > 1e-2:
                continue
            if norm(cross(c, d)) < 1e-9:
                continue
            r = matmul(transpose(frame(c, d)), fa)
            ok = True
            for p in pts:
                img = [sum(r[i][k] * p[k] for k in range(3)) for i in range(3)]
                if not any(max(abs(x - y) for x, y in zip(img, w)) < TOL for w in pts):
                    ok = False
                    break
            if ok and not any(max(abs(r[i][j] - g[i][j]) for i in range(3) for j in range(3)) < 1e-3
                              for g in group):
                group.append(r)
    return group


def invariant_subspace(group):
    """Orthonormal 5-vectors spanning {T : g T g^T = T for all g}."""
    if group is None:   # collinear: C_inf about the line -> only the K = 0 tensor along it
        return "axial"
    p = [[0.0] * 5 for _ in range(5)]
    for g in group:
        d = superop(lambda t, g=g: matmul(matmul(g, t), transpose(g)))
        for i in range(5):
            for j in range(5):
                p[i][j] += d[i][j] / len(group)
    ps = [[0.5 * (p[i][j] + p[j][i]) for j in range(5)] for i in range(5)]
    vals, vecs = jacobi_eig(ps)
    return [[vecs[k][i] for k in range(5)] for i in range(5) if vals[i] > 0.5]


def analyse(coords, z, a_mass, scale):
    pts = [[scale * c for c in p] for p in coords]
    n = len(pts)
    q = [[sum(2.0 * (3 * p[i] * p[j] - (i == j) * sum(x * x for x in p)) for p in pts)
          for j in range(3)] for i in range(3)]
    inertia = [[M_ALPHA * sum((i == j) * sum(x * x for x in p) - p[i] * p[j] for p in pts)
                for j in range(3)] for i in range(3)]
    qn2 = frob(q, q)
    q0 = math.sqrt(2.0 / 3.0 * qn2)
    qv, _ = jacobi_eig(q)
    if q0 > 1e-9:
        big = max(qv, key=abs)
        sign = 1.0 if big > 0 else -1.0
        c3 = max(-1.0, min(1.0, 4 * qv[0] * qv[1] * qv[2] / q0 ** 3))
        gamma = math.degrees(math.acos(c3)) / 3.0
    else:
        sign, gamma = 0.0, None
    beta = math.sqrt(5 * math.pi) * q0 / (3 * z * (R0 * a_mass ** (1 / 3)) ** 2)
    out = {"n_alpha": n, "scale": scale, "Q0_efm2": sign * q0, "gamma_deg": gamma,
           "beta2_intr": sign * beta, "q_eig_efm2": qv}
    if n < 2:
        out.update(group_order=None, n_invariant=0, E2_keV=None, BE2_bare=None, BE2_obs=None,
                   E2s_keV=None, BE2s_bare=None, BE2s_obs=None, levels=[], note="single alpha: no rotor")
        return out
    group = rotation_group(coords)   # symmetry is scale-free; use the file's coordinates
    sub = invariant_subspace(group)
    out["group_order"] = "inf" if group is None else len(group)
    h = rotor_h(inertia) if group is not None else None
    if sub == "axial":
        # collinear: only rotations about axes perpendicular to the line; K = 0
        i_perp = max(e for e in jacobi_eig(inertia)[0])
        e2 = 6 * HBAR_C ** 2 / (2 * i_perp)
        b_bare = q0 ** 2 / (16 * math.pi)
        out.update(n_invariant=1, E2_keV=1000 * e2, BE2_bare=b_bare, BE2_obs=T2 ** 2 * b_bare,
                   degenerate=1, levels=[[round(1000 * e2, 3), round(b_bare, 4)]],
                   E2s_keV=1000 * e2, BE2s_bare=b_bare, BE2s_obs=T2 ** 2 * b_bare,
                   note="collinear (C_inf)")
        return out
    out["n_invariant"] = len(sub)
    if not sub:
        out.update(E2_keV=None, BE2_bare=None, BE2_obs=None, E2s_keV=None, BE2s_bare=None,
                   BE2s_obs=None, levels=[], note="no J=2 state allowed by the alpha-permutation symmetry")
        return out
    m = len(sub)
    hs = [[sum(sub[i][a] * h[a][b] * sub[j][b] for a in range(5) for b in range(5))
           for j in range(m)] for i in range(m)]
    vals, vecs = jacobi_eig(hs)
    levels = []
    for k in range(m):
        coef = [sum(vecs[i][k] * sub[i][a] for i in range(m)) for a in range(5)]
        t = [[sum(coef[a] * BASIS[a][i][j] for a in range(5)) for j in range(3)] for i in range(3)]
        levels.append((1000 * vals[k], frob(t, q) ** 2 / (24 * math.pi)))
    # group (near-)degenerate states: rounding of coords_fm splits exact degeneracies slightly
    e2 = levels[0][0]
    deg = [lv for lv in levels if abs(lv[0] - e2) < 1e-4 * max(1.0, abs(e2))]
    b_bare = sum(lv[1] for lv in deg)
    strong = max(levels, key=lambda lv: lv[1])
    out.update(E2_keV=e2, BE2_bare=b_bare, BE2_obs=T2 ** 2 * b_bare, degenerate=len(deg),
               levels=[[round(e, 3), round(b, 4)] for e, b in levels],
               E2s_keV=strong[0], BE2s_bare=strong[1], BE2s_obs=T2 ** 2 * strong[1],
               note="" if len(deg) == 1 else f"{len(deg)}-fold degenerate lowest 2+ (B summed)")
    return out


def load_geometry():
    raw = open(GEOM, "rb").read()
    sha = hashlib.sha256(raw).hexdigest()
    if sha != GEOM_SHA:
        print(f"WARNING: alpha-bond-geometry.json sha256 {sha} != frozen {GEOM_SHA}", file=sys.stderr)
    return json.loads(raw)["values"], sha


def zn(cid):
    _, z, n = cid.split("-")
    return int(z), int(n)


# ---------------------------------------------------------------- scale (radii only)
def scale_from_radii():
    """s = median over 12C..28Si of sqrt(r_meas^2 - r_E(alpha)^2) / rms(alpha centres, model)."""
    geo, _ = load_geometry()
    rad = {}
    with open(os.path.join(ROOT, "nuclear/atlas/charge-radii/charge_radii.csv"), newline="") as fh:
        for r in csv.DictReader(fh):
            if r["radius_val"]:
                rad[(int(r["z"]), int(r["a"]))] = float(r["radius_val"])
    ratios = {}
    for cid, v in geo.items():
        z, n = zn(cid)
        a = z + n
        pts = v["coords_fm"]
        if len(pts) < 2 or a > CAL_MAX_A or (z, a) not in rad:
            continue
        rms_model = math.sqrt(sum(sum(x * x for x in p) for p in pts) / len(pts))
        ratios[cid] = math.sqrt(rad[(z, a)] ** 2 - R_E_ALPHA ** 2) / rms_model
    xs = sorted(ratios.values())
    k = len(xs)
    med = xs[k // 2] if k % 2 else 0.5 * (xs[k // 2 - 1] + xs[k // 2])
    return med, ratios


S_RADIUS = 0.794   # frozen in the prereg; recomputed and checked at run time


def predict_all():
    geo, sha = load_geometry()
    rows = []
    for cid in sorted(geo, key=lambda c: zn(c)[0]):
        z, n = zn(cid)
        coords = geo[cid]["coords_fm"]
        for var, s in (("raw", 1.0), ("scaled", S_RADIUS)):
            r = analyse(coords, z, z + n, s)
            r.update(card_id=cid, Z=z, A=z + n, variant=var)
            rows.append(r)
    return rows, sha


def fmt(x, f):
    return "" if x is None else format(x, f)


def print_predictions(rows):
    print("card       A   var     G   ninv   Q0(efm2)  gamma  beta2   E2+(keV)  B_bare   B_obs(e2fm4) | strongest: E2(keV) B_obs  note")
    for r in rows:
        print(f"{r['card_id']:10s} {r['A']:3d} {r['variant']:7s} {str(r.get('group_order')):4s} "
              f"{r.get('n_invariant', 0):3d} {fmt(r['Q0_efm2'], '9.2f')} {fmt(r['gamma_deg'], '5.1f')} "
              f"{fmt(r['beta2_intr'], '6.3f')} {fmt(r['E2_keV'], '9.1f')} {fmt(r['BE2_bare'], '8.2f')} "
              f"{fmt(r['BE2_obs'], '8.2f')} | {fmt(r['E2s_keV'], '8.1f')} {fmt(r['BE2s_obs'], '8.2f')}  {r.get('note', '')}")


# ---------------------------------------------------------------- measured (after prereg only)
def measured_e2():
    """2+_1 energy and B(E2; 2+_1 -> 0+_gs) from ENSDF adopted levels/gammas (in-repo)."""
    d = os.path.join(ROOT, "nuclear/cards/data/ensdf")
    first = {}
    with gzip.open(os.path.join(d, "levels.csv.gz"), "rt", newline="") as fh:
        for r in csv.DictReader(fh):
            z, n = int(r["z"]), int(r["n"])
            if z != n or z % 2 or not r["energy_keV"] or r["level_idx"] == "0":
                continue
            jp = r["jp"].strip()
            if jp.replace("(", "").replace(")", "") != "2+":
                continue
            try:
                e = float(r["energy_keV"])
            except ValueError:
                continue
            gs = r["gs_card_id"]
            if gs not in first or e < first[gs]["E"]:
                first[gs] = {"E": e, "E_unc": float(r["energy_unc_keV"]) if r["energy_unc_keV"] else None,
                             "jp": jp, "level": r["card_id"], "A": int(r["a"]),
                             "flags": r["energy_flags"] + (";tentative_jp" if "(" in jp else "")}
    with gzip.open(os.path.join(d, "gammas.csv.gz"), "rt", newline="") as fh:
        for r in csv.DictReader(fh):
            gs = r["gs_card_id"]
            if gs in first and r["start_card_id"] == first[gs]["level"] and r["end_level_idx"] == "0" \
                    and r["b_e2_wu"]:
                a = first[gs]["A"]
                first[gs]["BE2_wu"] = r["b_e2_wu"]
                try:
                    first[gs]["BE2"] = float(r["b_e2_wu"]) * WU_E2 * a ** (4 / 3)
                except ValueError:
                    first[gs]["BE2_raw"] = r["b_e2_wu"]
    return first


def model_beta2():
    out = {}
    for stem, src in (("frdm2012", "FRDM2012"), ("hfb24", "HFB-24"), ("bskg3", "BSkG3")):
        path = os.path.join(ROOT, "nuclear/cards/data/models", stem + ".csv")
        if not os.path.exists(path):
            continue
        with open(path, newline="") as fh:
            for r in csv.DictReader(fh):
                if r["property"] == "deformation_beta2":
                    out.setdefault(r["card_id"], {})[src] = float(r["value"])
    return out


def be2_from_beta(beta, z, a):
    """Raman convention inverted: B(E2 down) = (1/5) (3 Z R0^2 beta / 4 pi)^2."""
    return (3 * z * (R0 * a ** (1 / 3)) ** 2 * beta / (4 * math.pi)) ** 2 / 5.0


def quantile(xs, q):
    xs = sorted(xs)
    if not xs:
        return None
    k = (len(xs) - 1) * q
    f = math.floor(k)
    c = min(f + 1, len(xs) - 1)
    return xs[f] + (xs[c] - xs[f]) * (k - f)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--predict", action="store_true")
    ap.add_argument("--score", action="store_true")
    ap.add_argument("--outdir", default=os.path.join(ROOT, "nuclear/cards/data/derived"))
    ap.add_argument("--resdir", default=os.path.join(ROOT, "nuclear/theory/results"))
    a = ap.parse_args(argv)
    self_test()
    s, ratios = scale_from_radii()
    print(f"radius scale: median {s:.4f} from {', '.join(f'{k}={v:.4f}' for k, v in ratios.items())}",
          file=sys.stderr)
    if abs(s - S_RADIUS) > 5e-4:
        sys.exit(f"S_RADIUS frozen {S_RADIUS} but radii give {s:.4f}")
    rows, sha = predict_all()
    if a.predict or not a.score:
        print_predictions(rows)
        return
    import cluster_rotor_score  # noqa: E402  (post-prereg scoring, same directory)
    cluster_rotor_score.run(rows, sha, measured_e2(), model_beta2(), a.outdir, a.resdir)


if __name__ == "__main__":
    main()
