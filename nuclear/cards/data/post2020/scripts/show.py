#!/usr/bin/env python3
"""Print candidates for review: python3 -I scripts/show.py ID [ID...]"""
import csv, os, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = {r["arxiv"]: r for r in csv.DictReader(open(os.path.join(HERE, "raw/papers.csv")))}
C = list(csv.DictReader(open(os.path.join(HERE, "raw/candidates.csv"))))
for a in sys.argv[1:]:
    print(f"=== {a} {P[a]['published']} {P[a]['title'][:120]} | {P[a]['journal_ref']}")
    seen = set()
    for r in C:
        if r["arxiv"] != a:
            continue
        k = (r["card"], r["value"], r["unc"])
        if k in seen:
            continue
        seen.add(k)
        flag = "AME" if r["equals_ame"] == "1" else ("#" if r["ame_est"] == "1" else " ")
        amb = "?" if r["ambiguous"] == "1" else " "
        print(f"{r['line']:>5} {flag:3}{amb} {r['nuclide']:>6} {r['value']:>12}({r['unc']}) ame={r['ame']}({r['ame_unc']}) d={r['diff']} | {r['text'][:110]}")
