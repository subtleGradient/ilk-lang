"""Score the committed chart-wide predictions against the pinned comparator table."""

import csv
import hashlib
import json
import math
import statistics
import subprocess
import sys
from collections import Counter

from alpha_chartwide_run import NUCLEAR, RAW_FIELDS, RESULT, roster

LOCKBOX_HASH = "60332998bfeaf87b4706a33265288cb3449c3564fcd5967cca38ea5680dbef05"


def parity(row):
    return tuple(int(row[key]) % 2 for key in ("Z", "N"))


def metrics(rows, key):
    errors = [float(row[key]) - math.log10(float(row["nominal_alpha_half_life_s"]))
              for row in rows]
    if not errors:
        return None
    return {
        "rms_dex": math.sqrt(statistics.mean(error**2 for error in errors)),
        "median_abs_dex": statistics.median(map(abs, errors)),
    }


def score(rows):
    nominal = [r for r in rows if r["nominal_alpha_half_life_s"]]
    paired = [r for r in nominal if r["status"] == "ok"]
    return {
        "forecast": len(rows), "nominal": len(nominal), "paired": len(paired),
        "forecast_statuses": dict(Counter(r["status"] for r in rows)),
        "paired_scores": {
            "m05": metrics(paired, "m05_log10_half_life_s"),
            "viola_seaborg": metrics(paired, "vs_log10_half_life_s"),
            "royer": metrics(paired, "royer_log10_half_life_s"),
        },
        "full_nominal_comparators": {
            "viola_seaborg": metrics(nominal, "vs_log10_half_life_s"),
            "royer": metrics(nominal, "royer_log10_half_life_s"),
        },
    }


def main():
    lockbox_list = subprocess.check_output(
        [sys.executable, "-B", str(NUCLEAR / "gap-loop/lockbox.py")]
    )
    lockbox_hash = hashlib.sha256(lockbox_list).hexdigest()
    if lockbox_hash != LOCKBOX_HASH:
        raise ValueError("Lockbox list differs from the preregistered list")
    lockbox = set(lockbox_list.decode().splitlines())
    with RESULT.with_name("alpha-chartwide-run.csv").open(newline="") as handle:
        forecasts = list(csv.DictReader(handle))
    rows = roster()
    for row, forecast in zip(rows, forecasts, strict=True):
        if any(row[key] != forecast[key] for key in RAW_FIELDS[:5]):
            raise ValueError(f"Forecast does not match the roster: {forecast}")
        row.update(forecast)
        if row["status"] == "ok":
            row["m05_log10_half_life_s"] = math.log10(float(row["m05_half_life_s"]))
    subsets = {
        "all": rows,
        "even_even": [r for r in rows if parity(r) == (0, 0)],
        "odd_A": [r for r in rows if int(r["A"]) % 2],
        "even_Z_odd_N": [r for r in rows if parity(r) == (0, 1)],
        "odd_Z_even_N": [r for r in rows if parity(r) == (1, 0)],
        "odd_odd": [r for r in rows if parity(r) == (1, 1)],
    }
    scores = {key: score(group) for key, group in subsets.items()}
    primary = scores["even_even"]
    paired_scores = primary["paired_scores"]
    passed = (0 < primary["paired"] == primary["nominal"] and
              paired_scores["m05"]["rms_dex"] < paired_scores["viola_seaborg"]["rms_dex"])
    nominal = [r for r in rows if r["nominal_alpha_half_life_s"]]
    paired = [r for r in nominal if r["status"] == "ok"]
    report = {
        "gate": "PASS" if passed else "FAIL",
        "scores": scores,
        "lockbox": {
            "sha256": lockbox_hash, "card_count": len(lockbox),
            **{key: sorted(r["card_id"] for r in group if r["card_id"] in lockbox)
               for key, group in (("forecast", rows), ("nominal", nominal), ("paired", paired))},
        },
    }
    RESULT.with_name("alpha-chartwide-score.json").write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
