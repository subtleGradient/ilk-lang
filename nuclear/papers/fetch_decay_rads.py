#!/usr/bin/env python3
"""Fetch IAEA LiveChart `decay_rads` for every non-stable NUBASE2020 ground state.

Usage, from the repo root:  python3 -I nuclear/papers/fetch_decay_rads.py [--limit N]

Caches each response as served under nuclear/cards/data/raw/decay_rads/ (gitignored) and writes
nuclear/cards/data/decay_rads_manifest.csv (tracked). A body of `0` means "valid request, no data".
Idempotent: a request already in the log, with a matching cached file, is not repeated.
Polite: 2 workers, a pause after each request, exponential backoff. Stdlib only.
"""
import argparse, concurrent.futures, csv, datetime, hashlib, json, re, threading, time, urllib.error, urllib.request
from pathlib import Path

NUC = Path(__file__).resolve().parents[1]
DATA = NUC / "cards/data"
RAW = DATA / "raw/decay_rads"
LOG = RAW / "fetch_log.jsonl"
MANIFEST = DATA / "decay_rads_manifest.csv"
BASE = "https://nds.iaea.org/relnsd/v1/data?fields=decay_rads"
UA = "nuclear-data-fetch/0.1"
TYPES = ("bp", "bm", "a", "g", "e", "x")
WORKERS, PAUSE = 2, 0.15
LOCK = threading.Lock()


def modes(raw):
    return [m.group(1) for p in raw.split(";") if (m := re.match(r"\s*([A-Za-z0-9+\-]+)", p)) and m.group(1) != "IS"]


def rad_types(row):
    """Radiation types that apply, from NUBASE2020 modes (including `?` ones). Unknown modes: all types."""
    ms = modes(row["decay_modes_raw"])
    if not ms:
        return TYPES
    want = {"g", "e", "x"}
    for m in ms:
        if m.startswith(("B-", "2B-")):
            want.add("bm")
        if m.startswith(("B+", "2B+", "EC", "e+")):
            want.add("bp")
        if "A" in m:
            want.add("a")
    return tuple(t for t in TYPES if t in want)


def plan():
    """Every ground state not marked plain `stbl`. This keeps the observationally stable `stbl >limit` ones."""
    with open(DATA / "measured/nuclides.csv", newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if re.fullmatch(r"nuc-\d+-\d+", r["card_id"]) and r["half_life_raw"] != "stbl"]
    rows.sort(key=lambda r: (int(r["Z"]), int(r["N"])))
    return [(r["card_id"], f"{r['A']}{r['element'].lower()}", t) for r in rows for t in rad_types(r)]


def get(url, tries=6):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                body = r.read()
                # "6" is the API's "unknown error" and has been transient; retry it.
                if body.strip() != b"6":
                    return r.status, body
                last = "API code 6"
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            last = e
        time.sleep(2 ** (i + 1))
    raise RuntimeError(f"failed {url}: {last}")


def done_log():
    out = {}
    if LOG.exists():
        for line in LOG.read_text(encoding="utf-8").splitlines():
            rec = json.loads(line)
            p = RAW / rec["path"]
            if p.exists() and p.stat().st_size == rec["bytes"]:
                out[rec["path"]] = rec
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int)
    a = ap.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)
    reqs, have = plan(), done_log()
    todo = [q for q in reqs if f"{q[0]}-{q[2]}.csv" not in have][: a.limit]
    print(f"planned {len(reqs)}, cached {len(have)}, to fetch {len(todo)}", flush=True)
    failed, count, t0 = [], [0], time.time()

    def one(q):
        cid, nid, t = q
        name, url = f"{cid}-{t}.csv", f"{BASE}&nuclides={nid}&rad_types={t}"
        try:
            status, body = get(url)
        except RuntimeError as e:
            failed.append(str(e))
            return
        (RAW / name).write_bytes(body)
        rec = {"path": name, "url": url, "status": status, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest(),
               "fetched_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}
        with LOCK:
            with open(LOG, "a", encoding="utf-8") as f:
                f.write(json.dumps(rec) + "\n")
            count[0] += 1
            if count[0] % 1000 == 0:
                print(f"{count[0]}/{len(todo)} {time.time() - t0:.0f}s", flush=True)
        time.sleep(PAUSE)

    with concurrent.futures.ThreadPoolExecutor(WORKERS) as ex:
        list(ex.map(one, todo))

    have = done_log()
    with open(MANIFEST, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["path", "url", "fetched_utc", "http_status", "bytes", "sha256"])
        for name in sorted(have):
            r = have[name]
            w.writerow([f"raw/decay_rads/{name}", r["url"], r["fetched_utc"], r["status"], r["bytes"], r["sha256"]])
    print(f"fetched {count[0]}, failed {len(failed)}, manifest rows {len(have)}, {time.time() - t0:.0f}s", flush=True)
    for e in failed:
        print(e)


if __name__ == "__main__":
    main()
