#!/usr/bin/env python3
"""Fetch IAEA LiveChart (relnsd v1) ENSDF-derived tables into raw/ with a sha256 manifest.

ground_states: one bulk request (nuclides=all works for this field only).
levels, gammas: one request per nuclide (nuclides=all silently returns the
ground_states table for these fields, so it cannot be used).

Idempotent: a raw file already present and valid is not re-fetched.
Usage: python3 -I fetch.py [--fields levels,gammas] [--delay 0.25] [--workers 3]
The server takes ~1-4 s per request, so a few concurrent workers are used.
"""
import argparse, threading, concurrent.futures, csv, datetime, hashlib, json, os, sys, time, urllib.request, urllib.error

BASE = "https://nds.iaea.org/relnsd/v1/data"
UA = "Mozilla/5.0 (X11; Linux x86_64) nuclear-data-tidy/0.1"
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RAW = os.path.join(ROOT, "raw")
META = os.path.join(RAW, "fetch_log.jsonl")
LOCK = threading.Lock()


def get(url, tries=5):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.status, r.read()
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            last = e
            time.sleep(2 ** i)
    raise RuntimeError(f"failed {url}: {last}")


def valid(body):
    return body[:12].lower().startswith(b"z,n,symbol")


def save(path, url, body, status):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        f.write(body)
    os.replace(tmp, path)
    rec = {"path": os.path.relpath(path, ROOT), "url": url, "status": status,
           "fetched_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
           "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}
    with LOCK, open(META, "a") as f:
        f.write(json.dumps(rec) + "\n")


def nuclide_ids(gs_path):
    out = []
    with open(gs_path, newline="") as f:
        for r in csv.DictReader(f):
            z, n = int(r["z"]), int(r["n"])
            out.append((z, n, f"{z + n}{r['symbol'].strip().lower()}"))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fields", default="levels,gammas")
    ap.add_argument("--delay", type=float, default=0.25)
    ap.add_argument("--workers", type=int, default=3)
    a = ap.parse_args()
    os.makedirs(RAW, exist_ok=True)
    gs = os.path.join(RAW, "ground_states_all.csv")
    if not os.path.exists(gs):
        url = f"{BASE}?fields=ground_states&nuclides=all"
        st, body = get(url)
        if not valid(body):
            sys.exit(f"bad ground_states response: {body[:200]!r}")
        save(gs, url, body, st)
    nucs = nuclide_ids(gs)
    bad = []

    def one(field, z, n, nid):
        path = os.path.join(RAW, field, f"{z:03d}-{n:03d}_{nid}.csv")
        if os.path.exists(path) or os.path.exists(path[:-4] + ".invalid"):
            return
        url = f"{BASE}?fields={field}&nuclides={nid}"
        st, body = get(url)
        if not valid(body):
            with LOCK:
                bad.append((field, nid, body[:80]))
            # still cache the response so the problem is reproducible
            path = path[:-4] + ".invalid"
        save(path, url, body, st)
        time.sleep(a.delay)

    for field in a.fields.split(","):
        with concurrent.futures.ThreadPoolExecutor(a.workers) as ex:
            futs = [ex.submit(one, field, z, n, nid) for z, n, nid in nucs]
            for i, f in enumerate(concurrent.futures.as_completed(futs)):
                f.result()
                if i % 200 == 0:
                    print(field, i, len(nucs), flush=True)
    for b in bad:
        print("INVALID", *b, flush=True)

if __name__ == "__main__":
    main()
