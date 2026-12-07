"""Qualify a compiled M05 cell on the generated shapes, before using it in a search."""

import argparse
import ctypes
import hashlib
import json
import os
import platform
import sys
import time
from pathlib import Path

import m05final_tournament as audit
from m05final_common import ROOT, env_info, peak_rss_mib


def attach(expected=None):
    sys.path.insert(0, str(Path(ROOT) / "proto/m05core.ilk"))
    import m05core

    if expected:
        cache = Path(os.environ.get("M05CORE_CACHE") or Path.home() / ".cache/m05core")
        path = next((p for p in cache.glob("libm05core-*")
                     if p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest() == expected["library"]), None)
    else:
        path = None
    if path is None:
        path, symbol = m05core.build_library()
    else:
        symbol = expected["symbol"]
    fingerprint = dict(library=hashlib.sha256(path.read_bytes()).hexdigest(),
                       binding=hashlib.sha256(Path(m05core.__file__).read_bytes()).hexdigest(),
                       symbol=symbol, platform=platform.platform())
    if expected and fingerprint != expected:
        raise ValueError("compiled M05 library or binding changed; requalify before searching")
    m05core.install(audit._W["m05"], m05core.Kernel(ctypes.CDLL(str(path)), symbol))
    return fingerprint


def checked_attach(receipt):
    record = json.loads(receipt.read_text())
    if not record["qualified"]:
        raise ValueError("compiled backend lacks a matching free-shape fidelity receipt")
    return attach(record["fingerprint"])


def main():
    from alpha_shape_gen import EXPOSED, evaluate

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("runs", type=Path, nargs="+")
    args = parser.parse_args()
    begin = time.monotonic()
    audit._init()
    fingerprint = attach()
    cases = []
    for run in args.runs:
        for row in map(json.loads, run.read_text().splitlines()):
            if "evaluation" not in row:
                continue
            n, g = row["count"], row["grid"]
            if n not in EXPOSED:
                raise ValueError("qualification is exposed-core replay only")
            reference = row["evaluation"]
            measured = evaluate(row["points"], g)
            errors = {k: abs(measured[k] / reference[k] - 1)
                      for k in ("E_C3", "E_LOCV4", "norm", "rE")}
            match = measured["reps"] == reference["reps"] and max(errors.values()) < 1e-9
            cases.append(dict(count=n, grid=g, restart=row["restart"], reference=run.name,
                              evaluation=measured, relative_errors=errors, match=match))
    covered = {(c["count"], c["restart"]) for c in cases if c["grid"] == 6}
    qualified = (all((n, k) in covered for n in EXPOSED for k in (0, 1))
                 and any(c["count"] == 4 and c["grid"] >= 20 for c in cases)
                 and all(c["match"] for c in cases))
    with args.out.open("x") as fp:
        json.dump(dict(qualified=qualified, fingerprint=fingerprint, cases=cases,
                       environment=env_info(), wall_s=time.monotonic() - begin,
                       peak_rss_MiB=peak_rss_mib()), fp, indent=2, allow_nan=False)
        fp.write("\n")
    print(f"{sum(c['match'] for c in cases)}/{len(cases)} shapes passed; qualified={qualified}")
    raise SystemExit(0 if qualified else 1)


if __name__ == "__main__":
    main()
