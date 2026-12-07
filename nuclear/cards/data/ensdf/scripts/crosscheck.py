#!/usr/bin/env python3
"""Cross-check ENSDF (LiveChart) ground-state values against NUBASE2020 and print a summary.

Compares spin-parity text (markers stripped) and natural abundance. Writes
crosscheck_nubase.csv with every disagreement. Disagreement is expected in
places (different evaluation dates); this is an audit aid, not a filter.
"""
import csv, os, re
from decimal import Decimal

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
NUBASE = os.path.normpath(os.path.join(ROOT, "..", "..", "build", "raw", "nubase_4.mas20.txt"))


def norm_jp(s):
    s = re.sub(r"[*#]", "", s).replace("T=", " T=").split(" T=")[0]
    return s.replace(",", " ").replace(" ", "").strip()


nub = {}
for line in open(NUBASE, encoding="latin-1"):
    if line.startswith("#"):
        continue
    a, z, i = int(line[0:3]), int(line[4:7]), int(line[7])
    if i:
        continue
    br = line[119:].strip()
    m = re.search(r"IS=([\d.]+)(?:\s+(\d+))?", br)
    nub[(z, a - z)] = {"jp": line[88:102].strip(), "IS": m.group(1) if m else ""}

rows = []
stats = {"jp_compared": 0, "jp_diff": 0, "ab_compared": 0, "ab_diff": 0}
ens_jp, ens_ab = {}, {}
for r in csv.DictReader(open(os.path.join(ROOT, "properties_long.csv"))):
    if r["property"] == "spin_parity" and "-L" not in r["card_id"]:
        ens_jp[r["card_id"]] = r["value"]
    if r["property"] == "natural_abundance":
        ens_ab[r["card_id"]] = (r["value"], r["unc"])
for (z, n), v in sorted(nub.items()):
    cid = f"nuc-{z}-{n}"
    if cid in ens_jp and v["jp"]:
        stats["jp_compared"] += 1
        if norm_jp(ens_jp[cid]) != norm_jp(v["jp"]):
            stats["jp_diff"] += 1
            rows.append({"card_id": cid, "what": "spin_parity", "ensdf": ens_jp[cid], "nubase2020": v["jp"]})
    if cid in ens_ab or v["IS"]:
        stats["ab_compared"] += 1
        e = ens_ab.get(cid, ("", ""))[0]
        if not (e and v["IS"] and Decimal(e) == Decimal(v["IS"])):
            stats["ab_diff"] += 1
            rows.append({"card_id": cid, "what": "natural_abundance", "ensdf": e, "nubase2020": v["IS"]})
with open(os.path.join(ROOT, "crosscheck_nubase.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, ["card_id", "what", "ensdf", "nubase2020"], lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print(stats)
