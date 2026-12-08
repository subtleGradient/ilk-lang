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


def identical(left, right):
    # Wall time is not part of a kernel value.
    return left["reps"] == right["reps"] and all(
        left[key].hex() == right[key].hex() for key in ("E_C3", "E_LOCV4", "norm", "rE"))


def replay_endpoints(path, prior, evaluate):
    """Re-evaluate the saved winner of each prior-build local fit at its accepted order."""
    rows = [json.loads(line) for line in path.read_text().splitlines()]
    if rows[0].get("backend") != prior or not rows[-1].get("complete"):
        raise ValueError(f"{path}: expected a complete search using the specified prior build")
    checks = []
    for i, row in enumerate(rows):
        if "accepted" not in row:
            continue
        fit = rows[i-1]
        actual = evaluate(fit["points"], row["checked_grid"])
        checks.append(dict(count=row["count"], restart=row["restart"], grid=row["checked_grid"],
                           identical=identical(actual, row["accepted"])))
    return dict(file=str(path), sha256=hashlib.sha256(path.read_bytes()).hexdigest(), checks=checks)


def replay_fine_checks(path, prior, evaluate):
    record = json.loads(path.read_text())
    if record["backend"] != prior:
        raise ValueError(f"{path}: fine-check build differs from specified prior build")
    checks = []
    for core in record["cores"]:
        for endpoint in core["endpoints"]:
            # Index zero is the local search's final order, checked by replay_endpoints.
            for row in endpoint.get("checks", [])[1:]:
                actual = evaluate(endpoint["points"], row["grid"])
                checks.append(dict(count=core["count"], restart=endpoint["restart"], grid=row["grid"],
                                   identical=identical(actual, row)))
    return dict(file=str(path), sha256=hashlib.sha256(path.read_bytes()).hexdigest(), checks=checks)


def main():
    from alpha_shape_gen import EXPOSED, evaluate

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("runs", type=Path, nargs="+")
    parser.add_argument("--prior-receipt", type=Path)
    parser.add_argument("--validation-runs", type=Path, nargs="+", default=[])
    parser.add_argument("--fine-checks", type=Path, nargs="+", default=[])
    args = parser.parse_args()
    if (args.validation_runs or args.fine_checks) and not args.prior_receipt:
        parser.error("validation replay needs the prior compiled receipt")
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
    comparison = {}
    if args.prior_receipt:
        prior = json.loads(args.prior_receipt.read_text())
        if not prior["qualified"] or prior["fingerprint"]["platform"] != fingerprint["platform"]:
            raise ValueError("prior receipt must be qualified on the same platform")

        def fixture_key(case):
            return tuple(case[k] for k in ("reference", "count", "restart", "grid"))

        old = {fixture_key(c): c for c in prior["cases"]}
        if set(old) != {fixture_key(c) for c in cases} or len(old) != len(cases):
            raise ValueError("fixture panel differs from prior qualification")
        for case in cases:
            case["identical_to_prior"] = identical(case["evaluation"], old[fixture_key(case)]["evaluation"])
        panels = [replay_endpoints(p, prior["fingerprint"], evaluate) for p in args.validation_runs]
        panels += [replay_fine_checks(p, prior["fingerprint"], evaluate) for p in args.fine_checks]
        comparison = dict(prior_fingerprint=prior["fingerprint"], prior_receipt_sha256=hashlib.sha256(
            args.prior_receipt.read_bytes()).hexdigest(), validation_replays=panels)
        qualified = (qualified and all(c["identical_to_prior"] for c in cases)
                     and all(c["identical"] for p in panels for c in p["checks"]))
    with args.out.open("x") as fp:
        json.dump(dict(qualified=qualified, fingerprint=fingerprint, cases=cases,
                       environment=env_info(), wall_s=time.monotonic() - begin,
                       peak_rss_MiB=peak_rss_mib(), **comparison), fp, indent=2, allow_nan=False)
        fp.write("\n")
    print(f"{sum(c['match'] for c in cases)}/{len(cases)} shapes passed; qualified={qualified}")
    raise SystemExit(0 if qualified else 1)


if __name__ == "__main__":
    main()
