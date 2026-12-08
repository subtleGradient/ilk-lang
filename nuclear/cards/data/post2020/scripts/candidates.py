#!/usr/bin/env python3
"""Find candidate mass-excess numbers in raw/txt/*.txt and match them to AME2020 nuclides.

A number like "−79 736.1(18)" is matched to a ground state (Z,N) when
  * the element symbol of Z appears on the same line or within 2 lines above, and
  * |value - ME_AME2020| <= max(1500 keV, 6 * unc_AME2020)
and the match is unique among the symbols nearby. The output is only a candidate list
(raw/candidates.csv) for manual review; post2020_masses.csv is curated from it by hand
(scripts/curated.py).
"""
import csv, glob, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NUC = os.path.join(HERE, "..", "measured", "nuclides.csv")

ame = {}
sym2z = {}
for r in csv.DictReader(open(NUC)):
    if r["kind"] != "ground" or not r["mass_excess_keV"]:
        continue
    Z, N = int(r["Z"]), int(r["N"])
    sym2z[r["element"]] = Z
    ame[(Z, N)] = (float(r["mass_excess_keV"]), float(r["mass_excess_unc_keV"] or 0),
                   r["mass_excess_label"] != "measured", r["element"])
byz = {}
for (Z, N), v in ame.items():
    byz.setdefault(Z, []).append((N, v))

MINUS = "[-−–]"
NUM = re.compile(r"(?<![\w.])(" + MINUS + r"?\s?\d{1,3}(?:[   ]?\d{3})?(?:\.\d+)?)\s?\((\d+(?:\.\d+)?)\)(#?)")
SYM = re.compile(r"(?<![A-Za-z])([A-Z][a-z]?)(?![a-z])")


def parse(num, par):
    s = num.replace("−", "-").replace("–", "-")
    s = re.sub(r"[\s  ]", "", s)
    v = float(s)
    if "." in par:
        u = float(par)
    else:
        dec = len(s.split(".")[1]) if "." in s else 0
        u = int(par) * 10 ** (-dec)
    return v, u, s


out = []
for f in sorted(glob.glob(os.path.join(HERE, "raw/txt/*.txt"))):
    aid = os.path.basename(f)[:-4]
    lines = open(f, errors="replace").read().split("\n")
    for i, line in enumerate(lines):
        for m in NUM.finditer(line):
            if re.fullmatch(r"(19|20)\d\d", m.group(2)) or (len(m.group(2)) >= 4 and "." not in m.group(2)):
                continue  # citation years / page numbers, not uncertainties
            v, u, s = parse(m.group(1), m.group(2))
            if abs(v) < 500 or u <= 0 or u > 3000:
                continue
            ctx = " ".join(lines[max(0, i - 2): i + 1])
            syms = {x for x in SYM.findall(ctx) if x in sym2z}
            hits = []
            for sy in syms:
                Z = sym2z[sy]
                for N, (me, mu, est, _) in byz.get(Z, []):
                    if abs(v - me) <= max(1500, 6 * mu):
                        hits.append((abs(v - me), Z, N))
            if not hits:
                continue
            hits.sort()
            # ambiguity: second hit within 3x of best distance and < 1500 keV
            amb = len(hits) > 1 and hits[1][0] < max(3 * hits[0][0], 300)
            _, Z, N = hits[0]
            me, mu, est, el = ame[(Z, N)]
            same = abs(v - me) < 1e-6 and abs(u - mu) < 0.051 * max(mu, 1)
            out.append(dict(arxiv=aid, line=i + 1, card=f"nuc-{Z}-{N}", nuclide=f"{Z+N}{el}", value=s, unc=f"{u:g}",
                            hash=m.group(3), ame=me, ame_unc=mu, ame_est=int(est), diff=round(v - me, 1),
                            equals_ame=int(same), ambiguous=int(amb),
                            alt=";".join(f"nuc-{z}-{n}" for _, z, n in hits[1:3]), text=line.strip()[:200]))
with open(os.path.join(HERE, "raw/candidates.csv"), "w", newline="") as fo:
    w = csv.DictWriter(fo, fieldnames=list(out[0].keys()))
    w.writeheader()
    w.writerows(out)
print(len(out), "candidates;", len({(o['arxiv'], o['card']) for o in out if not o['equals_ame']}), "paper-nuclide pairs not equal to AME")
