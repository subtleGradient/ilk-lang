"""Pool independent free-shape searches without reading experimental or comparator data."""

import argparse
import hashlib
import json
from pathlib import Path


def pool(paths, counts):
    attempts = {}
    sources = {}
    for path in paths:
        raw = path.read_bytes()
        rows = [json.loads(line) for line in raw.splitlines()]
        if rows[0]["mode"] != "search" or not rows[-1].get("complete"):
            raise ValueError(f"{path}: not a finished search")
        sources[path.name] = hashlib.sha256(raw).hexdigest()
        meta = rows[0]
        first = meta.get("first_restart", 0)
        for count in meta["counts"]:
            for start in range(first, first + meta["restarts"]):
                key = count, start
                if key in attempts or count not in counts or not 0 <= start < 8:
                    raise ValueError(f"unexpected or repeated start {key}")
                attempts[key] = None
        for i, row in enumerate(rows):
            if "accepted" not in row:
                continue
            key = row["count"], row["restart"]
            fit = rows[i - 1]
            if (key not in attempts or attempts[key] is not None or
                    (fit["count"], fit["restart"], fit["grid"]) != (*key, row["grid"]) or
                    not fit["fit"]["success"] or len(fit["points"]) != key[0]):
                raise ValueError(f"{path}: invalid acceptance record at line {i + 1}")
            attempts[key] = dict(restart=key[1], grid=row["checked_grid"], points=fit["points"],
                                 E_LOCV4=row["accepted"]["E_LOCV4"], E_C3=row["accepted"]["E_C3"],
                                 r_ch=row["accepted"]["rE"])

    cores = []
    for count in counts:
        if any((count, start) not in attempts for start in range(8)):
            raise ValueError(f"{count} alpha centres: need all eight restart outcomes")
        accepted = [attempts[count, start] for start in range(8) if attempts[count, start] is not None]
        core = dict(count=count, accepted_starts=len(accepted), attempted_starts=8)
        if accepted:
            best = min(accepted, key=lambda r: r["E_LOCV4"])
            agreeing = [r["restart"] for r in accepted if
                        r["E_LOCV4"] - best["E_LOCV4"] < 0.1 and abs(r["r_ch"] - best["r_ch"]) < 0.01]
            core.update(best=best, agreeing=agreeing)
        cores.append(core)
    return dict(sources=sources, cores=cores)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("runs", type=Path, nargs="+")
    parser.add_argument("--counts", required=True, help="comma-separated alpha counts")
    args = parser.parse_args()
    counts = list(map(int, args.counts.split(",")))
    if sorted(set(counts)) != counts:
        parser.error("use increasing distinct counts")
    result = pool(args.runs, counts)
    with args.out.open("x") as fp:
        json.dump(result, fp, indent=2, allow_nan=False)
        fp.write("\n")


if __name__ == "__main__":
    main()
