#!/usr/bin/env python3
"""Property machine #1 (calibration): alpha-bond.

alpha-conjugate nuclei (Z = N = 2n, A = 4n, n = 1..25) as n sealed alpha blocks
(Nuclear Geometry.tex L1351: 16O = 4 B_alpha, 40Ca = 10 B_alpha, 56Ni = 14 B_alpha;
L1383: 3D close packing / 12-sphere kissing). Each block has the theory's internal
energy E_alpha(0) = -28.243 MeV (L934, L892). Blocks interact pairwise through the
theory's own 2-alpha Born-Oppenheimer potential V_BO(R), known at this pin only
through four stated points (L1204): +9.14 MeV at 1.50 fm, -2.405 MeV minimum at
4.20 fm, 0 at 6.0 fm, +0.486 MeV barrier crest at 10.50 fm. Beyond the crest the
pair energy is bare Coulomb 4 alpha hbar c / R.

Geometry: alpha centres on an FCC lattice with nearest-neighbour distance 4.20 fm,
filled shell by shell around one central alpha (L1383: "12-sphere kissing
coordination around one central B_alpha saturates the first shell at 1 + 12"):
each new block takes the free site in the innermost unfilled shell around the
seed, then with the most contacts, then nearest the current centroid, then
lexicographic order.

Outputs (one property per file, schema in nuclear/cards/schema.md section 7):
  alpha-bond-binding.json   binding_energy_per_nucleon  keV
  alpha-bond-radius.json    charge_radius               fm
  alpha-bond-geometry.json  cluster_geometry            text (+ coords_fm)

Zero fitted parameters: no measured value enters any value. Measured AME2020
masses (nuclear/atlas/ground-states.csv) and charge radii
(nuclear/atlas/charge-radii/charge_radii.csv) are read ONLY to earn
uncertainties: calibration set A <= 28, held-out A >= 32; unc = 68th percentile
of |relative residual| on the calibration set; held-out coverage reported.

Gap-fills: see nuclear/theory/assumptions.md (ids in ASSUMPTIONS below).
Stdlib only.  python3 -B nuclear/theory/machines/alpha_bond.py [--outdir DIR]
"""
import argparse
import csv
import itertools
import json
import math
import os
import sys

UPSTREAM_REV = "d2bda8d83b861568d0b79c8ab5d3c7d25769c766"
ALPHA = 1.0 / 137.035999084
HBAR_C = 197.3269804
E_ALPHA = -28.243            # MeV, NG L892/L934 (LOCV)
R_E_ALPHA = 1.690            # fm, NG L892 (theory 4He charge radius)
D0 = 4.20                    # fm, V_BO minimum position, NG L1204
VBO_POINTS = [(1.50, 9.14), (4.20, -2.405), (6.0, 0.0), (10.50, 0.486)]  # NG L1204
N_MAX = 25
CAL_MAX_A = 28
U_KEV = 931494.10242         # keV per u (AME2020 / CODATA 2018 value)
COMMON = ["A1", "A2", "A8", "A11", "A27", "A28", "A29"]
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))


def v_bo(r):
    if r >= VBO_POINTS[-1][0]:
        return 4.0 * ALPHA * HBAR_C / r
    if r <= VBO_POINTS[0][0]:
        return VBO_POINTS[0][1]
    for (x0, y0), (x1, y1) in zip(VBO_POINTS, VBO_POINTS[1:]):
        if x0 <= r <= x1:
            return y0 + (y1 - y0) * (r - x0) / (x1 - x0)
    raise ValueError(r)


def fcc_sites(span=4):
    s = D0 / math.sqrt(2.0)
    pts = [p for p in itertools.product(range(-span, span + 1), repeat=3) if sum(p) % 2 == 0]
    return sorted((tuple(s * c for c in p) for p in pts))


def dist(a, b):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def grow(n, sites):
    occ = [min(sites, key=lambda p: (dist(p, (0, 0, 0)), p))]
    while len(occ) < n:
        cx = [sum(c) / len(occ) for c in zip(*occ)]
        best = None
        for p in sites:
            if p in occ:
                continue
            k = sum(1 for q in occ if abs(dist(p, q) - D0) < 1e-9)
            key = (round(dist(p, occ[0]), 6), -k, round(dist(p, cx), 9), p)
            if best is None or key < best:
                best = key
        occ.append(best[-1])
    return occ


def evaluate(pos):
    n = len(pos)
    e, contacts = n * E_ALPHA, 0
    for i in range(n):
        for j in range(i + 1, n):
            r = dist(pos[i], pos[j])
            e += v_bo(r)
            contacts += abs(r - D0) < 1e-9
    cm = [sum(c) / n for c in zip(*pos)]
    r2 = sum(dist(p, cm) ** 2 for p in pos) / n
    # principal second moments of the alpha-centre distribution (shape label)
    m = [[sum((p[a] - cm[a]) * (p[b] - cm[b]) for p in pos) / n for b in range(3)] for a in range(3)]
    return e, contacts, math.sqrt(r2 + R_E_ALPHA ** 2), m, [[c - x for c, x in zip(p, cm)] for p in pos]


def eig3_sym(m):
    """Eigenvalues of a symmetric 3x3 (closed form)."""
    p1 = m[0][1] ** 2 + m[0][2] ** 2 + m[1][2] ** 2
    q = (m[0][0] + m[1][1] + m[2][2]) / 3.0
    if p1 < 1e-15:
        return sorted([m[0][0], m[1][1], m[2][2]])
    p2 = sum((m[i][i] - q) ** 2 for i in range(3)) + 2 * p1
    p = math.sqrt(p2 / 6.0)
    b = [[(m[i][j] - (q if i == j else 0.0)) / p for j in range(3)] for i in range(3)]
    detb = (b[0][0] * (b[1][1] * b[2][2] - b[1][2] * b[2][1])
            - b[0][1] * (b[1][0] * b[2][2] - b[1][2] * b[2][0])
            + b[0][2] * (b[1][0] * b[2][1] - b[1][1] * b[2][0]))
    r = max(-1.0, min(1.0, detb / 2.0))
    phi = math.acos(r) / 3.0
    e1 = q + 2 * p * math.cos(phi)
    e3 = q + 2 * p * math.cos(phi + 2 * math.pi / 3)
    return sorted([e1, 3 * q - e1 - e3, e3])


def quantile(xs, q):
    xs = sorted(xs)
    if not xs:
        return None
    k = (len(xs) - 1) * q
    f = math.floor(k)
    c = min(f + 1, len(xs) - 1)
    return xs[f] + (xs[c] - xs[f]) * (k - f)


def load_measured():
    gs = {}
    with open(os.path.join(ROOT, "nuclear/atlas/ground-states.csv"), newline="") as fh:
        for r in csv.DictReader(fh):
            gs[(int(r["Z"]), int(r["A"]))] = r
    m_h = float(gs[(1, 1)]["atomic_mass_micro_u"])
    m_n = float(gs[(0, 1)]["atomic_mass_micro_u"])
    ba = {}
    for (z, a), r in gs.items():
        raw = r["atomic_mass_micro_u"]
        if a < 2 or not raw or "#" in raw or r["mass_kind"] != "evaluated_non_extrapolated":
            continue
        ba[(z, a)] = (z * m_h + (a - z) * m_n - float(raw)) * 1e-6 * U_KEV / a
    rad = {}
    with open(os.path.join(ROOT, "nuclear/atlas/charge-radii/charge_radii.csv"), newline="") as fh:
        for r in csv.DictReader(fh):
            if r["radius_val"]:
                rad[(int(r["z"]), int(r["a"]))] = float(r["radius_val"])
    return gs, ba, rad


def earn(values, meas, key_of):
    cal, held = [], []
    for cid, v in values.items():
        za = key_of[cid]
        if za not in meas:
            continue
        rel = abs(meas[za] - v["value"]) / abs(meas[za])
        (cal if za[1] <= CAL_MAX_A else held).append((cid, rel))
    q68 = quantile([x[1] for x in cal], 0.68) if len(cal) >= 3 else None
    cover = (sum(1 for _, x in held if x <= q68) / len(held)) if (held and q68 is not None) else None
    if q68 is not None:
        for v in values.values():
            v["unc"] = float(f"{q68 * abs(v['value']):.3g}")
    return {"split": f"calibration A <= {CAL_MAX_A}, held-out A > {CAL_MAX_A}",
            "n_calibration": len(cal), "n_held_out": len(held), "rel_unc_q68": q68,
            "held_out_coverage": cover,
            "residuals": {cid: round(x, 5) for cid, x in sorted(cal + held)}}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", default=os.path.join(ROOT, "nuclear/cards/data/derived"))
    a = ap.parse_args(argv)
    gs, ba, rad = load_measured()
    sites = fcc_sites()
    be, rr, geo, key_of = {}, {}, {}, {}
    for n in range(1, N_MAX + 1):
        z = 2 * n
        if (z, 2 * z) not in gs:
            continue
        cid = f"nuc-{z}-{z}"
        key_of[cid] = (z, 2 * z)
        pos = grow(n, sites)
        e, contacts, r_e, mom, rel = evaluate(pos)
        be[cid] = {"value": float(f"{-e / (4 * n) * 1000.0:.6g}"), "unc": None, "unit": "keV"}
        rr[cid] = {"value": float(f"{r_e:.5g}"), "unc": None, "unit": "fm"}
        ev = eig3_sym(mom)
        geo[cid] = {"value": f"{n} alpha; fcc-central-shell; contacts={contacts}; "
                             f"second-moment axes fm2=({ev[0]:.3f},{ev[1]:.3f},{ev[2]:.3f})",
                    "unc": None, "unit": "",
                    "coords_fm": [[round(c, 4) for c in p] for p in rel]}
    docs = {
        "alpha-bond-binding": ("binding_energy_per_nucleon", COMMON, be, earn(be, ba, key_of)),
        "alpha-bond-radius": ("charge_radius", COMMON + ["A30"], rr, earn(rr, rad, key_of)),
        "alpha-bond-geometry": ("cluster_geometry", COMMON, geo, None),
    }
    os.makedirs(a.outdir, exist_ok=True)
    for stem, (prop, assumptions, vals, audit) in docs.items():
        doc = {"machine": stem, "property": prop, "upstream_rev": UPSTREAM_REV,
               "assumptions": assumptions, "label": "derived"}
        if audit is not None:
            doc["audit"] = audit
        doc["values"] = vals
        path = os.path.join(a.outdir, stem + ".json")
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(doc, fh, indent=1)
            fh.write("\n")
        print(f"{stem}: {len(vals)} cards -> {path}", file=sys.stderr)


if __name__ == "__main__":
    main()
