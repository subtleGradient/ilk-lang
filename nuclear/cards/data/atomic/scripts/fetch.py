#!/usr/bin/env python3
"""Fetch raw atomic data into ../raw/ and record each request in raw/manifest.csv.

Usage: python3 -I scripts/fetch.py [ie|comp|ciaaw|levels|all]
Polite: one request at a time, >=1.5 s apart, generic User-Agent.
"""
import csv, datetime, gzip, hashlib, os, sys, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "raw")
MANIFEST = os.path.join(RAW, "manifest.csv")
UA = "Mozilla/5.0 (compatible; data-fetch/1.0)"

IE_Q = ("spectra=H-Ds&submit=Retrieve+Data&order=0&at_num_out=on&sp_name_out=on"
        "&ion_charge_out=on&el_name_out=on&seq_out=on&shells_out=on&conf_out=on"
        "&level_out=on&ion_conf_out=on&e_out=0&unc_out=on&biblio=on&format=2")
FETCHES = {
    "ie": [
        ("ie_H-Ds.csv", "https://physics.nist.gov/cgi-bin/ASD/ie.pl?" + IE_Q + "&units=1"),
        ("ie_H-Ds_cm-1.csv", "https://physics.nist.gov/cgi-bin/ASD/ie.pl?" + IE_Q + "&units=0"),
        ("ie_help.html", "https://physics.nist.gov/PhysRefData/ASD/Html/iehelp.html"),
        ("ie_Fe_sample.html", "https://physics.nist.gov/cgi-bin/ASD/ie.pl?" + IE_Q.replace("H-Ds", "Fe").replace("format=2", "format=0") + "&units=1"),
    ],
    "comp": [
        ("nist_compositions_all.html", "https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=&ascii=ascii2&isotype=all"),
        ("nist_compositions_notes.html", "https://physics.nist.gov/PhysRefData/Compositions/notes.html"),
    ],
    "ciaaw": [
        ("ciaaw_atomic_weights.html", "https://www.ciaaw.org/atomic-weights.htm"),
        ("ciaaw_abridged.html", "https://www.ciaaw.org/abridged-atomic-weights.htm"),
    ],
}
LEVELS_URL = ("https://physics.nist.gov/cgi-bin/ASD/energy1.pl?de=0&spectrum={sp}&units=0&format=2"
              "&output=0&page_size=15&multiplet_ordered=0&conf_out=on&term_out=on&level_out=on"
              "&unc_out=1&j_out=on&g_out=on&lande_out=on&perc_out=on&biblio=on&temp=&submit=Retrieve+Data")


def load_manifest():
    rows = {}
    if os.path.exists(MANIFEST):
        with open(MANIFEST, newline="") as f:
            for r in csv.DictReader(f):
                rows[r["file"]] = r
    return rows


def save_manifest(rows):
    with open(MANIFEST, "w", newline="") as f:
        w = csv.DictWriter(f, ["file", "url", "retrieved_utc", "bytes", "sha256", "gzipped"], lineterminator="\n")
        w.writeheader()
        for k in sorted(rows):
            w.writerow(rows[k])


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def fetch(name, url, rows, gz=False):
    body = get(url)
    path = os.path.join(RAW, name + (".gz" if gz else ""))
    if gz:
        with gzip.GzipFile(path, "wb", mtime=0) as f:
            f.write(body)
    else:
        with open(path, "wb") as f:
            f.write(body)
    # sha256 is of the uncompressed response body
    rel = os.path.relpath(path, RAW)
    rows[rel] = dict(
        file=rel, url=url,
        retrieved_utc=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        bytes=len(body), sha256=hashlib.sha256(body).hexdigest(), gzipped="yes" if gz else "no")
    time.sleep(1.5)
    return body


def neutral_symbols():
    """(Z, symbol) for every element present in the cached IE table."""
    out = {}
    with open(os.path.join(RAW, "ie_H-Ds.csv"), newline="") as f:
        for r in csv.reader(f):
            if len(r) > 2 and r[0].startswith("="):
                z = int(r[0].strip('="'))
                sp = r[1].strip('="')
                if sp.endswith(" I"):
                    out[z] = sp[:-2]
    return sorted(out.items())


def main(what):
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(os.path.join(RAW, "levels"), exist_ok=True)
    rows = load_manifest()
    for key, items in FETCHES.items():
        if what in (key, "all"):
            for name, url in items:
                fetch(name, url, rows)
                save_manifest(rows)
    if what in ("levels", "all"):
        for z, sym in neutral_symbols():
            name = f"levels/levels_{z:03d}_{sym}_I.csv"
            if name + ".gz" in rows:
                continue
            url = LEVELS_URL.format(sp=urllib.parse.quote_plus(sym + " I"))
            try:
                fetch(name, url, rows, gz=True)
            except Exception as e:  # keep going; record failure
                print("FAIL", z, sym, e, file=sys.stderr)
            save_manifest(rows)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "all")
