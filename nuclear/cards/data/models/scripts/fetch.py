"""Download the published model tables into ../raw/ and write raw/manifest.csv.

Usage: python3 -I scripts/fetch.py            (from nuclear/cards/data/models/)

Each file is stored as fetched; text files are stored gzip-compressed (gzip -n, so the
.gz is reproducible) and the manifest's sha256 is of the bytes as served (before gzip).
"""
import csv
import gzip
import hashlib
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
RAW = HERE / "raw"
UA = "Mozilla/5.0 (X11; Linux x86_64) data-fetch"
BMEX_REV = "e13ecb27bdd707d4787a08e9cbca8adcc576a1b0"  # massexplorer/bmex-db HEAD on 2026-12-07
BMEX = f"https://raw.githubusercontent.com/massexplorer/bmex-db/{BMEX_REV}/model_csvs/"
ELS = "https://ars.els-cdn.com/content/image/"

FILES = [
    # (local name, url, gzip?)
    ("frdm2012-supplement-mmc1.zip", ELS + "1-s2.0-S0092640X1600005X-mmc1.zip", False),
    ("frdm2012-decay-mmc1-spins.zip", ELS + "1-s2.0-S0092640X18300263-mmc1.zip", False),
    ("frdm2012-decay-mmc2-pairing.zip", ELS + "1-s2.0-S0092640X18300263-mmc2.zip", False),
    ("frdm2012-decay-mmc3-pn.zip", ELS + "1-s2.0-S0092640X18300263-mmc3.zip", False),
    ("frdm2012-decay-mmc4-tec.zip", ELS + "1-s2.0-S0092640X18300263-mmc4.zip", False),
    ("frdm2012-decay-mmc5-tbminus.zip", ELS + "1-s2.0-S0092640X18300263-mmc5.zip", False),
    ("frdm2012-decay-mmc6-alpha.zip", ELS + "1-s2.0-S0092640X18300263-mmc6.zip", False),
    ("bruslib-bskg03-dat", "https://www.astro.ulb.ac.be/bruslib/nucdata/bskg03-dat", True),
    ("bruslib-hfb24-dat", "https://www.astro.ulb.ac.be/bruslib/nucdata/hfb24-dat", True),
    ("imqmd-WS4.txt", "http://www.imqmd.com/mass/WS4.txt", True),
    ("imqmd-WS4_RBF.txt", "http://www.imqmd.com/mass/WS4_RBF.txt", True),
    ("imqmd-WS_rch.txt", "http://www.imqmd.com/mass/WS_rch.txt", True),
    ("imqmd-DZ28_RBF.txt", "http://www.imqmd.com/mass/DZ28_RBF.txt", True),
] + [
    (f"bmex-{m}.csv", BMEX + f"{m}.csv", True)
    for m in ["SKMS", "SKP", "SLY4", "SV", "UNEDF0", "UNEDF1", "UNEDF2",
              "D1M", "BCPM", "NL3S", "ME2", "MEdelta", "PC1"]
]


def main():
    RAW.mkdir(exist_ok=True)
    rows = []
    for name, url, gz in FILES:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=120) as r:
            data = r.read()
        when = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        sha = hashlib.sha256(data).hexdigest()
        out = RAW / (name + (".gz" if gz else ""))
        out.write_bytes(gzip.compress(data, mtime=0) if gz else data)
        rows.append(dict(file=out.name, url=url, retrieved_utc=when, bytes=len(data),
                         sha256=sha, gzipped="yes" if gz else "no"))
        print(name, len(data), sha[:12], file=sys.stderr)
    with open(RAW / "manifest.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
