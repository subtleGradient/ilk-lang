#!/usr/bin/env python3
"""Fetch helper for the post-2020 blind set: cached GETs with a manifest.

Usage (run from data/post2020/):
  python3 -I scripts/fetch.py search            # arXiv API queries -> raw/arxiv-api/*.xml
  python3 -I scripts/fetch.py pdf ID [ID ...]   # arXiv PDFs -> raw/pdf/ID.pdf, text -> raw/txt/ID.txt

Every download is appended to raw/manifest.csv (file, url, retrieved_utc, bytes, sha256).
A file already on disk is never re-fetched. Generic User-Agent, >= 3 s between requests.
"""
import csv, hashlib, os, subprocess, sys, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(HERE, "raw")
MAN = os.path.join(RAW, "manifest.csv")
UA = "nuclear-data-research-script/0.1 (generic)"
_last = [0.0]


def get(url, rel):
    path = os.path.join(RAW, rel)
    if os.path.exists(path):
        return path
    wait = 3.2 - (time.time() - _last[0])
    if wait > 0:
        time.sleep(wait)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                data = r.read()
            break
        except Exception as e:  # noqa: BLE001
            print("retry", url, e, file=sys.stderr)
            time.sleep(10 * (attempt + 1))
    else:
        raise SystemExit("failed " + url)
    _last[0] = time.time()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    new = not os.path.exists(MAN)
    with open(MAN, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["file", "url", "retrieved_utc", "bytes", "sha256"])
        w.writerow([rel, url, time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), len(data),
                    hashlib.sha256(data).hexdigest()])
    return path


QUERIES = {
    "jyfltrap": 'abs:JYFLTRAP',
    "isoltrap": 'abs:ISOLTRAP',
    "cpt": 'abs:"Canadian Penning Trap"',
    "lebit": 'abs:LEBIT',
    "titan": 'abs:TITAN AND abs:mass',
    "shiptrap": 'abs:SHIPTRAP',
    "frs-ic": 'abs:"FRS Ion Catcher"',
    "mrtof": 'abs:MRTOF AND abs:mass',
    "mr-tof": 'abs:"MR-TOF" AND abs:mass',
    "multirefl": 'abs:"multi-reflection" AND abs:mass AND cat:nucl-ex',
    "penning-mass": 'abs:"Penning trap" AND abs:"mass measurement" AND cat:nucl-ex',
    "massmeas": 'ti:"mass measurement" AND cat:nucl-ex',
    "massmeas2": 'ti:"mass measurements" AND cat:nucl-ex',
    "masses": 'ti:masses AND cat:nucl-ex',
    "storagering": 'abs:"storage ring" AND abs:mass AND cat:nucl-ex',
    "piptrap": 'abs:PI-ICR AND cat:nucl-ex',
    "ame2020": 'abs:AME2020 AND cat:nucl-ex',
    "laser-radii": 'abs:"charge radii" AND cat:nucl-ex',
    "collinear": 'abs:"collinear laser spectroscopy" AND cat:nucl-ex',
    "newisotope": 'ti:"new isotope" AND cat:nucl-ex',
    "discovery": 'ti:discovery AND ti:isotope AND cat:nucl-ex',
    "halflives": 'ti:"half-lives" AND cat:nucl-ex',
}
DATE = " AND submittedDate:[202101010000 TO 202612312359]"


def search():
    for k, q in QUERIES.items():
        for start in (0, 200):
            url = ("https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
                {"search_query": q + DATE, "start": start, "max_results": 200,
                 "sortBy": "submittedDate", "sortOrder": "descending"}))
            get(url, f"arxiv-api/{k}-{start}.xml")


def pdf(ids):
    for i in ids:
        safe = i.replace("/", "_")
        p = get(f"https://arxiv.org/pdf/{i}", f"pdf/{safe}.pdf")
        t = os.path.join(RAW, "txt", safe + ".txt")
        if not os.path.exists(t):
            os.makedirs(os.path.dirname(t), exist_ok=True)
            subprocess.run(["pdftotext", "-layout", p, t], check=False)


if __name__ == "__main__":
    if sys.argv[1] == "search":
        search()
    elif sys.argv[1] == "pdf":
        pdf(sys.argv[2:])
