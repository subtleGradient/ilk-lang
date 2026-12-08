"""Scores every plate with the frozen judge and writes out/scoreboard.json, out/history.jsonl.

    python3 proto/clebsch/print/score.py [--plates DIR] [--out DIR]

Every score is judge.py's (judge-v0.toml); nothing here recomputes or reweights one. This file only adds
what the page needs: per-cell residuals, the reason a plate is not on a podium, and the history line.

One scoring per set of inputs: the scoreboard carries a hash of the judge, the reference, the split
rules and every plate file. While that hash matches, nothing is scored again, so re-printing the page
is not another look at the lockbox. Each real scoring appends one line to history.jsonl.

sigma = the measured uncertainty of the reference B/A (the only error bar every cell has). It holds
no model error and no spread between measured sources, so |residual/sigma| is usually large.

Continuum best score (history): lowest description-length ratio among `continuum` plates that cover
at least one cell, ties by id. A plate with no rows predicts nothing and has no score here.
"""
import argparse
import csv
import datetime
import hashlib
import json
import math
import subprocess
import time
from pathlib import Path

import judge

HERE = Path(__file__).resolve().parent
PLATES = judge.ROOT / judge.CFG["plate"]["dir"]
OUT = HERE / "out"
POST2020 = judge.ROOT / "nuclear/cards/data/post2020/post2020_masses.csv"
SCHEMA = 1
FAVOURITE = "continuum"
# AME2020 mass excesses of 1H and the neutron, keV (nuclides.csv rows nuc-1-0, nuc-0-1)
ME_H, ME_N = 7288.971064, 8071.31806


def input_key(plate_dir):
    files = [judge.ROOT / judge.CFG["reference"]["file"],
             judge.ROOT / judge.CFG["splits"]["lockbox_module"],
             judge.ROOT / judge.CFG["splits"]["holdout_module"],
             judge.ROOT / "nuclear/cards/data/measured/ame-nubase-radii.csv",
             POST2020, POST2020.with_name("post2020_other.csv"),
             *sorted(plate_dir.glob("*.csv")), *sorted(plate_dir.glob("*.json"))]
    h = hashlib.sha256(f"{SCHEMA} {judge.identity()}".encode())
    for p in files:
        data = p.read_bytes()
        h.update(f"\0{p.name}\0{len(data)}\0".encode())
        h.update(data)
    return h.hexdigest()[:16]


def chart(cells):
    """The measured print (ink N2), the masked ground states, and the post-2020 masses."""
    measured = {(c["Z"], c["N"]) for c in cells}
    r = judge.CFG["reference"]
    masked = []
    with open(judge.ROOT / r["file"], newline="") as f:
        for row in csv.DictReader(f):
            key = (int(row["Z"]), int(row["N"]))
            if row["kind"] == r["kind"] and int(row["A"]) >= r["min_A"] and key not in measured:
                masked.append(list(key))
    post = []
    with open(POST2020, newline="") as f:
        for row in csv.DictReader(f):
            if row["property"] != "mass_excess" or row["scoring_pick"] != "1" or int(row["A"]) < r["min_A"]:
                continue
            Z, N, A = int(row["Z"]), int(row["N"]), int(row["A"])
            value = (Z * ME_H + N * ME_N - float(row["value"])) / A
            post.append([Z, N, round(value, 3), int((Z, N) not in measured)])
    return {"measured": [[c["Z"], c["N"], c["value"], c["unc"] if math.isfinite(c["unc"]) else None, c["split"]]
                         for c in cells],
            "masked": masked, "post2020": post}


def why_not(plate, cells, axis, rec):
    """Plain-words reason a plate is not on this axis's podium; None if it is on it."""
    pc = judge.CFG["podium"]
    if rec and rec["on_podium"]:
        return None
    if plate["meta"]["axes"] == "A" and axis == "ZN":
        return "A-axis plates never enter the ZN podium"
    if not plate["rows"]:
        return "predicts nothing (no rows)"
    rows = judge.plate_on_axis(plate, cells, axis)
    box = [k for k, c in judge.axis_cells(cells, axis).items() if c["split"] == pc["split"]]
    unseen = sum(1 for k in box if k in rows and not rows[k]["in_fit"])
    if not rec or not rec["eligible"]:
        in_fit = sum(1 for k in box if k in rows and rows[k]["in_fit"])
        missing = sum(1 for k in box if k not in rows)
        return (f"not eligible: scores {unseen} of {len(box)} {pc['split']} cells "
                f"({unseen / len(box):.0%}, needs {pc['min_coverage']:.0%}); "
                f"{in_fit} were in its fit, {missing} not covered")
    return (f"off the podium: P(MSE <= best '{rec['best']}') = {rec['p_le_best']:.4f}, "
            f"needs {pc['min_probability']}")


def detail(plate, cells):
    """Per-cell residuals on the plate's own axis, and its reading on the A axis."""
    axis = plate["meta"]["axes"]
    ref = judge.axis_cells(cells, axis)
    out = []
    for key, d in judge.residuals(plate["rows"], ref).items():
        c = ref[key]
        z = d / c["unc"] if c["unc"] > 0 else None      # False for nan too
        out.append([c["Z"], c["N"], round(d, 3), None if z is None else float(f"{z:.5g}"),
                    int(plate["rows"][key]["in_fit"])])
    on_a = judge.plate_on_axis(plate, cells, "A")
    curve = [[A, round(r["value"], 3), int(r["in_fit"])] for A, r in sorted(on_a.items())]
    return out, curve


def continuum_best(board):
    have = [b for b in board if b["family"] == FAVOURITE and b["description_length"]["n"]]
    return min(have, key=lambda b: (b["description_length"]["ratio"], b["id"]), default=None)


def append_history(path, result):
    best = continuum_best(result["board"])
    last = path.read_text().splitlines()[-1:] if path.exists() else []
    if last and json.loads(last[0])["inputs"] == result["inputs"]:
        return
    try:
        commit = subprocess.run(["git", "-C", str(HERE), "rev-parse", "--short", "HEAD"],
                                capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        commit = None
    entry = {"time": result["scored_at"], "judge": result["judge"], "inputs": result["inputs"], "commit": commit,
             "plates": len(result["board"]),
             "continuum_plates": sum(1 for b in result["board"] if b["family"] == FAVOURITE),
             "best": None}
    if best:
        dl = best["description_length"]
        entry["best"] = {"id": best["id"], "axis": best["axes"], "dl_ratio": dl["ratio"], "dl_bits": dl["bits"],
                         "cells": dl["n"], "uncovered": dl["uncovered"],
                         "rms_keV": {s: v["rms_keV"] for s, v in best["splits"].items()}}
    with open(path, "a") as f:
        f.write(json.dumps(entry) + "\n")


def run(plate_dir=PLATES, out=OUT):
    """The scoreboard for plate_dir, scoring only if its inputs changed. Returns (result, scored_now)."""
    plate_dir, out = Path(plate_dir), Path(out)
    key = input_key(plate_dir)
    path = out / "scoreboard.json"
    if path.exists():
        old = json.loads(path.read_text())
        if old.get("inputs") == key:
            return old, False
    t0 = time.perf_counter()
    cells = judge.load_reference()
    plates = judge.load_plates(plate_dir)
    result = judge.score(plates, cells)         # the one scoring
    for plate, entry in zip(plates, result["board"]):
        assert plate["meta"]["id"] == entry["id"]
        entry["meta"] = plate["meta"]
        entry["why_not"] = {ax: why_not(plate, cells, ax, entry["podium"].get(ax)) for ax in judge.CFG["plate"]["axes"]}
        entry["cells"], entry["curve"] = detail(plate, cells)
    result.update({
        "inputs": key,
        "scored_at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "counts": judge.counts(cells),
        "chart": chart(cells),
        "a_curve": [[A, c["value"], c["split"], c["Z"], c["N"]] for A, c in sorted(judge.project_a(cells).items())],
        "score_wall_s": round(time.perf_counter() - t0, 2),
    })
    out.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, separators=(",", ":"), allow_nan=False) + "\n")
    append_history(out / "history.jsonl", result)
    return result, True


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--plates", default=PLATES, type=Path)
    ap.add_argument("--out", default=OUT, type=Path)
    a = ap.parse_args()
    result, scored = run(a.plates, a.out)
    print(f"{result['judge']} inputs {result['inputs']}: "
          + (f"scored {len(result['board'])} plates in {result['score_wall_s']} s" if scored
             else f"unchanged since {result['scored_at']}, not scored again"))


if __name__ == "__main__":
    main()
