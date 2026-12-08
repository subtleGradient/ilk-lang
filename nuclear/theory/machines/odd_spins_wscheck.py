"""Implementation check of our Woods-Saxon code against published RMS values (ours).

Schwierz, Wiedenhoever & Volya, arXiv:0709.3525v1, Table IV, lists the RMS orbital-energy
deviation of the 'Universal' set per nuclide over their Table II orbitals. We recompute it
for the cores that are NOT in the odd-spins forecast (16O bound orbitals only, 40Ca, 48Ca,
208Pb; 56Ni is left out on purpose) under a few implementation conventions, to find
which reading of the Hamiltonian reproduces the published numbers. Unbound Table II
orbitals (positive energies) are skipped, so 16O, 40Ca-p and 48Ca-n are partial sets and
only indicative; 208Pb and 40Ca-n are complete.
Table II labels are 1-based (1d5/2); ours are 0-based (0d5/2).
"""
import itertools
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import odd_spins_ws as W  # noqa: E402

# (core Z0, N0, q, kind, [(orbital, eps)]), Table II; published Universal RMS from Table IV
SETS = {
    "16O n": (8, 8, [("n", "hole", "0p1/2", -15.66), ("n", "particle", "0d5/2", -4.14),
                     ("n", "particle", "1s1/2", -3.27)], 2.65),
    "16O p": (8, 8, [("p", "hole", "0p1/2", -12.13), ("p", "particle", "0d5/2", -0.60),
                     ("p", "particle", "1s1/2", -0.11)], 2.31),
    "40Ca n": (20, 20, [("n", "hole", "0d5/2", -22.39), ("n", "hole", "1s1/2", -18.19),
                        ("n", "hole", "0d3/2", -15.64), ("n", "particle", "0f7/2", -8.36),
                        ("n", "particle", "1p3/2", -5.84), ("n", "particle", "1p1/2", -4.20),
                        ("n", "particle", "0f5/2", -1.56)], 1.68),
    "40Ca p": (20, 20, [("p", "hole", "0d5/2", -15.07), ("p", "hole", "1s1/2", -10.92),
                        ("p", "hole", "0d3/2", -8.33), ("p", "particle", "0f7/2", -1.09)], 2.18),
    "48Ca n": (20, 28, [("n", "hole", "0d5/2", -15.61), ("n", "hole", "1s1/2", -12.55),
                        ("n", "hole", "0d3/2", -12.53), ("n", "hole", "0f7/2", -10.00),
                        ("n", "particle", "1p3/2", -4.60), ("n", "particle", "1p1/2", -2.86),
                        ("n", "particle", "0f5/2", -1.20)], 1.07),
    "48Ca p": (20, 28, [("p", "hole", "0d5/2", -21.47), ("p", "hole", "0d3/2", -16.18),
                        ("p", "hole", "1s1/2", -16.10), ("p", "particle", "0f7/2", -9.35),
                        ("p", "particle", "1p3/2", -6.44), ("p", "particle", "1p1/2", -4.64)], 1.63),
    "208Pb n": (82, 126, [("n", "hole", "0h9/2", -11.40), ("n", "hole", "1f7/2", -9.81),
                          ("n", "hole", "0i13/2", -9.24), ("n", "hole", "2p3/2", -8.26),
                          ("n", "hole", "1f5/2", -7.94), ("n", "hole", "2p1/2", -7.37),
                          ("n", "particle", "1g9/2", -3.94), ("n", "particle", "0i11/2", -3.16),
                          ("n", "particle", "0j15/2", -2.51), ("n", "particle", "2d5/2", -2.37),
                          ("n", "particle", "3s1/2", -1.90), ("n", "particle", "1g7/2", -1.44),
                          ("n", "particle", "2d3/2", -1.40)], 0.37),
    "208Pb p": (82, 126, [("p", "hole", "0g7/2", -12.00), ("p", "hole", "1d5/2", -9.82),
                          ("p", "hole", "0h11/2", -9.36), ("p", "hole", "1d3/2", -8.36),
                          ("p", "hole", "2s1/2", -8.01), ("p", "particle", "0h9/2", -3.80),
                          ("p", "particle", "1f7/2", -2.90), ("p", "particle", "0i13/2", -2.10),
                          ("p", "particle", "1f5/2", -0.97), ("p", "particle", "2p3/2", -0.68),
                          ("p", "particle", "2p1/2", -0.16)], 0.43),
}
W.LETTER = "spdfghij"


def nucleus(z0, n0, q, kind):
    if kind == "particle":
        return (z0 + 1, n0) if q == "p" else (z0, n0 + 1)
    if W.CONV["hole_nucleus"] == "A0":
        return z0, n0
    return (z0 - 1, n0) if q == "p" else (z0, n0 - 1)


def rms_all():
    out = {}
    for name, (z0, n0, rows, pub) in SETS.items():
        d = []
        for q, kind, orb, ex in rows:
            z, n = nucleus(z0, n0, q, kind)
            d.append(W.orbital_eps("universal", q, z, n, orb, rbox=30.0) - ex)
        out[name] = {"rms": float(np.sqrt(np.mean(np.square(d)))), "published": pub, "n": len(d),
                     "resid": [round(x, 3) for x in d]}
    return out


def main():
    base = dict(W.CONV)
    variants = []
    for km, sm, ra, cz, hn in itertools.product(("bare", "reduced"), ("(A-1)/A u", "nucleon"),
                                                ("A", "A-1"), ("Z-1", "Z"), ("A0", "A0-1")):
        W.CONV.update(kin_mass=km, so_mass=sm, radius_A=ra, coulomb_Z=cz, hole_nucleus=hn)
        r = rms_all()
        score = float(np.sqrt(np.mean([(v["rms"] - v["published"]) ** 2 for v in r.values()])))
        variants.append({"conv": dict(W.CONV), "rms": r, "dist_to_published": score})
    W.CONV.update(base)
    variants.sort(key=lambda v: v["dist_to_published"])
    out = sys.argv[1] if len(sys.argv) > 1 else None
    for v in variants[:6]:
        print(round(v["dist_to_published"], 3), v["conv"],
              {k: (round(x["rms"], 2), x["published"]) for k, x in v["rms"].items()})
    dv = [v for v in variants if v["conv"] == base][0]
    print("documented default:", round(dv["dist_to_published"], 3),
          {k: (round(x["rms"], 2), x["published"]) for k, x in dv["rms"].items()})
    if out:
        with open(out, "w") as fh:
            json.dump({"default": base, "variants": variants}, fh, indent=1)


if __name__ == "__main__":
    main()
