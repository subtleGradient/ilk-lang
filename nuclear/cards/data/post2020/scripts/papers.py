#!/usr/bin/env python3
"""Parse cached arXiv API feeds into raw/papers.csv (id, published, title, primary cat, doi, journal_ref, abstract)."""
import csv, glob, os, re, xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NS = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom"}
rows = {}
for f in sorted(glob.glob(os.path.join(HERE, "raw/arxiv-api/*.xml"))):
    q = os.path.basename(f).rsplit("-", 1)[0]
    root = ET.parse(f).getroot()
    for e in root.findall("a:entry", NS):
        aid = re.sub(r"v\d+$", "", e.find("a:id", NS).text.split("/abs/")[1])
        d = rows.setdefault(aid, {
            "arxiv": aid,
            "published": e.find("a:published", NS).text[:10],
            "title": " ".join(e.find("a:title", NS).text.split()),
            "primary": e.find("x:primary_category", NS).get("term"),
            "doi": (e.find("x:doi", NS).text if e.find("x:doi", NS) is not None else ""),
            "journal_ref": (" ".join(e.find("x:journal_ref", NS).text.split()) if e.find("x:journal_ref", NS) is not None else ""),
            "abstract": " ".join(e.find("a:summary", NS).text.split()),
            "queries": "",
        })
        d["queries"] = ";".join(sorted(set(filter(None, d["queries"].split(";") + [q]))))
with open(os.path.join(HERE, "raw/papers.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(next(iter(rows.values())).keys()))
    w.writeheader()
    for k in sorted(rows):
        w.writerow(rows[k])
print(len(rows))
