#!/usr/bin/env python3
"""Property machine #1: hydrogenic-1s.

One-electron ion of every nuclide (Z >= 1): energy to remove the last electron
(first ionization energy of the hydrogen-like species), from the theory's
"high-Z compliance binding" law

    E_bind(Z) = P_c V_tau (1 - sqrt(1 - (Z alpha)^2)),   P_c V_tau = m_e c^2

stated in upstream `Continuum Mechanics/Cheat Sheet - Condensed.tex` L4028-4032
(eq:heavy_ion_compliance) and `Cavitation Mechanics/Cavitation Mechanics.tex`
L1140, multiplied by the reduced-mass factor mu_M = (1 + m_e/M_nuc)^-1 that the
cheat sheet applies to helium at L4064 (gap-fill A20), with
M_nuc = Z M_p + N M_n from the monograph's five constants (gap-fill A21).
No finite-size, QED or hyperfine terms: the theory states none (A22).

Zero fitted parameters. The value never reads any measured number. If a
long-format measured CSV is supplied, it is used ONLY to earn uncertainties:
cards are split by a fixed hash of Z (whole elements) into a calibration half and a held-out half;
per-Z-band 68th-percentile relative residuals from the calibration half set
`unc`; held-out coverage is reported (and stored in the JSON's "audit" block).

Stdlib only. Usage:
  python3 -B nuclear/theory/machines/hydrogenic_1s.py \
      [--ground-states nuclear/atlas/ground-states.csv] \
      [--measured nuclear/cards/data/measured/merged.csv] \
      [--out nuclear/cards/data/derived/hydrogenic-1s.json]
"""
import argparse
import csv
import hashlib
import json
import math
import os
import sys

UPSTREAM_REV = "d2bda8d83b861568d0b79c8ab5d3c7d25769c766"
MACHINE = "hydrogenic-1s"
PROPERTY = "ionization_energy[1]"
ASSUMPTIONS = ["A1", "A19", "A20", "A21", "A22", "A23"]

# Five constants, exactly as the monograph's Tier 1 (Nuclear Geometry.tex L152).
ALPHA = 1.0 / 137.035999084
M_P = 938.272088      # MeV
M_N = 939.565420      # MeV
M_E = 0.51099895      # MeV

# Z bands for the earned error model (fixed before seeing any residuals).
Z_BANDS = [(1, 10), (11, 36), (37, 118)]
MIN_CAL_POINTS = 3

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))


def card_id(z, n):
    """H-like species of nuclide (Z,N): neutral atom for Z=1, else ion q=Z-1."""
    return f"atom-1-{n}" if z == 1 else f"ion-{z}-{n}-q{z - 1}"


def e_bind_ev(z, n):
    za = z * ALPHA
    if za >= 1.0:
        return None  # law undefined; theory itself caps the atom at Z = 1/alpha
    m_nuc = z * M_P + n * M_N
    mu_m = 1.0 / (1.0 + M_E / m_nuc)
    return mu_m * M_E * 1.0e6 * (1.0 - math.sqrt(1.0 - za * za))


def is_calibration(z):
    """Leave-out unit is the element, so isotopes of one Z never straddle the split."""
    return int(hashlib.sha256(f"Z={z}".encode()).hexdigest(), 16) % 2 == 0


def band_of(z):
    for lo, hi in Z_BANDS:
        if lo <= z <= hi:
            return (lo, hi)
    return None


def quantile(xs, q):
    xs = sorted(xs)
    if not xs:
        return None
    k = (len(xs) - 1) * q
    f = math.floor(k)
    c = min(f + 1, len(xs) - 1)
    return xs[f] + (xs[c] - xs[f]) * (k - f)


def load_measured(path):
    out = {}
    with open(path, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            if row.get("property") != PROPERTY or row.get("label") != "measured":
                continue
            if row.get("unit") not in ("eV", "keV"):
                continue
            v = float(row["value"]) * (1000.0 if row["unit"] == "keV" else 1.0)
            out[row["card_id"]] = v
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--ground-states", default=os.path.join(ROOT, "nuclear/atlas/ground-states.csv"))
    ap.add_argument("--measured", default=None)
    ap.add_argument("--out", default=os.path.join(ROOT, "nuclear/cards/data/derived/hydrogenic-1s.json"))
    a = ap.parse_args(argv)

    rows = []
    with open(a.ground_states, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            z, mass_number = int(r["Z"]), int(r["A"])
            if z >= 1:
                rows.append((z, mass_number - z))

    values, zof = {}, {}
    for z, n in sorted(set(rows)):
        e = e_bind_ev(z, n)
        if e is None:
            continue
        cid = card_id(z, n)
        values[cid] = {"value": float(f"{e:.9g}"), "unc": None, "unit": "eV"}
        zof[cid] = z

    audit = {"split": "sha256('Z=<Z>') % 2 == 0 -> calibration (whole elements held out)", "bands": {}}
    if a.measured:
        meas = load_measured(a.measured)
        cal, held = {}, {}
        for cid, m in meas.items():
            if cid not in values:
                continue
            rel = abs(m - values[cid]["value"]) / m
            (cal if is_calibration(zof[cid]) else held).setdefault(band_of(zof[cid]), []).append((cid, rel))
        for band in Z_BANDS:
            c = [x[1] for x in cal.get(band, [])]
            h = [x[1] for x in held.get(band, [])]
            q68 = quantile(c, 0.68) if len(c) >= MIN_CAL_POINTS else None
            cover = (sum(1 for x in h if q68 is not None and x <= q68) / len(h)) if (h and q68 is not None) else None
            audit["bands"][f"{band[0]}-{band[1]}"] = {
                "n_calibration": len(c), "n_held_out": len(h),
                "rel_unc_q68": q68, "held_out_coverage": cover}
            if q68 is not None:
                for cid, v in values.items():
                    if band_of(zof[cid]) == band:
                        v["unc"] = float(f"{q68 * v['value']:.3g}")

    doc = {
        "machine": MACHINE,
        "property": PROPERTY,
        "upstream_rev": UPSTREAM_REV,
        "assumptions": ASSUMPTIONS,
        "label": "derived",
        "audit": audit,
        "values": values,
    }
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=1, sort_keys=False)
        fh.write("\n")
    print(f"{MACHINE}: {len(values)} cards -> {a.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
