#!/usr/bin/env python3
"""Propose one value per (paper, nuclide) from raw/candidates.csv for manual review.

Pick order: a non-AME number on a line that also carries the AME2020 value of the same
nuclide ("table row") > first non-AME number in the paper. Writes raw/autopick.csv.
"""
import csv, os, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = list(csv.DictReader(open(os.path.join(HERE, "raw/candidates.csv"))))
amelines = {(r["arxiv"], r["line"], r["card"]) for r in C if r["equals_ame"] == "1"}
groups = {}
for r in C:
    groups.setdefault((r["arxiv"], r["card"]), []).append(r)
out = []
for (a, card), rs in groups.items():
    non = [r for r in rs if r["equals_ame"] == "0"]
    if not non:
        continue
    strong = [r for r in non if (a, r["line"], card) in amelines]
    pick = (strong or non)[0]
    alts = sorted({f"{r['value']}({r['unc']})@{r['line']}" for r in non if r is not pick})
    out.append(dict(pick, how="row_with_ame" if strong else "first", alts=" ".join(alts)[:150]))
with open(os.path.join(HERE, "raw/autopick.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
    w.writeheader()
    w.writerows(out)
if len(sys.argv) > 1:
    for r in out:
        if r["arxiv"] in sys.argv[1:]:
            print(f"{r['arxiv']} L{r['line']:>4} {r['how'][:5]} {'#' if r['ame_est']=='1' else ' '}{'?' if r['ambiguous']=='1' else ' '} {r['nuclide']:>6} {r['value']:>12}({r['unc']:>5}) ame={r['ame']:>10}({r['ame_unc']}) d={r['diff']:>7} | {r['text'][:90]} || {r['alts'][:60]}")
