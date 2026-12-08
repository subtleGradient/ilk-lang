#!/usr/bin/env python3
"""Print text lines holding candidate mass-excess numbers (with the previous line) for review."""
import csv, os, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = list(csv.DictReader(open(os.path.join(HERE, "raw/candidates.csv"))))
P = {r["arxiv"]: r for r in csv.DictReader(open(os.path.join(HERE, "raw/papers.csv")))}
W = int(os.environ.get("W", "160"))
for a in sys.argv[1:]:
    print(f"=== {a} {P[a]['published']} {P[a]['title'][:100]} | {P[a]['journal_ref'][:40]}")
    L = open(os.path.join(HERE, "raw/txt", a + ".txt"), errors="replace").read().split("\n")
    ls = sorted({int(r["line"]) for r in C if r["arxiv"] == a})
    last = -5
    for n in ls:
        if n - 1 > last:
            print(f"{n-1:>5}: {' '.join(L[n-2].split())[:W]}")
        print(f"{n:>5}: {' '.join(L[n-1].split())[:W]}")
        last = n
