"""Apply frozen M05 free-shape restart rule 5a8abb3; no experimental inputs."""

import argparse
import hashlib
import json
import time
from pathlib import Path

from alpha_shape_gen_replay import same_shape
from m05final_common import env_info, peak_rss_mib


RULE_COMMITS = {"v1": "5a8abb3", "v2": "5d58c8c", "v3": "97842a2", "v4": "56378ae"}
PANEL = Path(__file__).resolve().parents[1] / "results/alpha-shape-gen-panel.json"
CERTIFICATE = 0.05  # v3: exact double gradient of an accepted fit (MeV/fm), as BFGS gtol


def allowed_counts(method):
    """Exposed cores always; v3/v4 also the counts of a preregistered forecast panel."""
    from alpha_shape_gen import EXPOSED

    counts = set(EXPOSED)
    if method in ("v3", "v4") and PANEL.exists():
        counts |= set(json.loads(PANEL.read_text())["counts"])
    return counts


def matches_rule(commit, method):
    # Same rule tree on either side of the generated-papers history rewrite.
    # v3 receipts carry 97842a2; the 2026-12-08 regenerable-files rewrite renamed that commit d5ce678.
    return commit == RULE_COMMITS[method] or (method, commit) in (("v2", "b1ce2c4"), ("v3", "d5ce678"))


def collect(paths, counts, method="v1"):
    attempts = {count: {} for count in counts}
    sources = {}
    for path in paths:
        raw = path.read_bytes()
        rows = [json.loads(line) for line in raw.splitlines()]
        meta = rows[0]
        if (meta["mode"] != "search" or meta.get("method", "v1") != method
                or not rows[-1].get("complete")):
            raise ValueError(f"{path}: not a finished search")
        sources[path.name] = dict(sha256=hashlib.sha256(raw).hexdigest(),
                                  host=meta["environment"]["host"], wall_s=rows[-1]["wall_s"],
                                  peak_rss_MiB=rows[-1]["rss_MiB"], threads=meta.get("threads"))
        first = meta.get("first_restart", 0)
        for count in meta["counts"]:
            for start in range(first, first + meta["restarts"]):
                if count not in attempts or start in attempts[count] or not 0 <= start < 4 * count:
                    raise ValueError(f"unexpected or repeated count/start {count}/{start}")
                endpoint = dict(restart=start, status="local_failure", source=path.name)
                if method in ("v2", "v3", "v4"):
                    from alpha_shape_gen_v2 import family

                    endpoint["family"] = family(start)
                attempts[count][start] = endpoint
        for i, row in enumerate(rows):
            if "accepted" not in row:
                continue
            count, start = row["count"], row["restart"]
            endpoint = attempts[count][start]
            fit = rows[i-1]
            if (endpoint["source"] != path.name or endpoint["status"] != "local_failure" or
                    (fit["count"], fit["restart"], fit["grid"]) != (count, start, row["grid"]) or
                    not fit["fit"]["success"] or len(fit["points"]) != count):
                raise ValueError(f"{path}: invalid acceptance at line {i+1}")
            if method in ("v3", "v4") and not row["double_max_gradient"] <= CERTIFICATE:
                continue  # failed certificate: the start stays a local failure
            endpoint.update(status="needs_grid_check", points=fit["points"], fit_grid=fit["grid"],
                            fit=fit["evaluation"], checks=[dict(grid=row["checked_grid"], **row["accepted"])])
    for count, runs in attempts.items():
        if not runs or sorted(runs) != list(range(len(runs))):
            raise ValueError(f"{count}: missing or noncontiguous seed indices")
    return attempts, sources


def check_endpoint(endpoint, count, evaluate):
    if endpoint["status"] == "local_failure":
        return
    fit = previous = endpoint["fit"]
    current = endpoint["checks"][-1]
    minimum_order = 28 if count <= 7 else 40 if count <= 12 else 48
    while True:
        def differences(reference):
            return (abs(current["E_LOCV4"] - reference["E_LOCV4"]),
                    abs(current["rE"] - reference["rE"]))

        shift_e, shift_r = differences(fit)
        if shift_e > 0.1 or shift_r > 0.001:
            endpoint["status"] = "fine_grid_displaces_local_fit"
            return
        delta_e, delta_r = differences(previous)
        if current["grid"] >= minimum_order and delta_e <= 0.002 and delta_r <= 0.001:
            endpoint.update(status="checked", grid=current["grid"], r_ch=current["rE"],
                            E_LOCV4=current["E_LOCV4"], E_C3=current["E_C3"])
            return
        order = next((n for n in (20, 28, 40, 48, 56, 64) if n > current["grid"]), None)
        if order is None:
            endpoint["status"] = "quadrature_ceiling"
            return
        if evaluate is None:
            return
        previous = current
        try:
            current = dict(grid=order, **evaluate(endpoint["points"], order))
        except (ArithmeticError, ValueError) as error:
            endpoint.update(status="fine_grid_failure", error=str(error))
            return
        endpoint["checks"].append(current)


def summarize(count, endpoints, cost_stop=False, method="v1"):
    starts = len(endpoints)
    budget = 4 * count
    checkpoint = starts >= 8 and starts % 4 == 0
    result = dict(count=count, attempted_starts=starts, cap=budget, agreeing=[], second_basin_gap_MeV=None)
    checked = sorted((r for r in endpoints if r["status"] == "checked"),
                     key=lambda r: (r["E_LOCV4"], r["restart"]))
    result["accepted_starts"] = len(checked)
    if checked:
        best = checked[0]
        result["best"] = {k: best[k] for k in ("restart", "grid", "E_LOCV4", "E_C3", "r_ch", "points")}
        for endpoint in checked:
            gap = endpoint["E_LOCV4"] - best["E_LOCV4"]
            if (gap <= 0.01 and abs(endpoint["r_ch"] - best["r_ch"]) <= 0.01
                    and same_shape(endpoint["points"], best["points"])):
                result["agreeing"].append(endpoint["restart"])
            elif result["second_basin_gap_MeV"] is None:
                result.update(second_basin_gap_MeV=gap, second_basin_restart=endpoint["restart"])
        result["agreeing"].sort()
    diverse = True
    if method in ("v2", "v3", "v4"):
        families = sorted({r["family"] for r in checked if r["restart"] in result["agreeing"]})
        result["agreeing_families"] = families
        diverse = len(families) >= 2
    if any(r["status"] not in ("needs_grid_check", "checked") for r in endpoints):
        result.update(status="unresolved", reason="numerical failure")
    elif any(r["status"] == "needs_grid_check" for r in endpoints):
        result.update(status="pending_grid_check")
    elif checkpoint and diverse and len(result["agreeing"]) >= 3 and starts - 1 - result["agreeing"][0] >= 4:
        result.update(status="restart-confirmed")
    elif starts >= budget or cost_stop:
        result.update(status="unresolved", reason="start ceiling" if starts >= budget else "cost stop")
    else:
        result.update(status="exploratory" if starts < 8 else "needs_more_starts",
                      next_checkpoint=max(8, (starts // 4 + 1) * 4))
    return result


def pool(paths, counts, evaluate=None, cost_stop=False, method="v1"):
    attempts, sources = collect(paths, counts, method)
    cores = []
    for count, starts in attempts.items():
        endpoints = [starts[i] for i in range(len(starts))]
        for endpoint in endpoints:
            check_endpoint(endpoint, count, evaluate)
        for previous in range(8, len(endpoints), 4):
            prior = summarize(count, endpoints[:previous], method=method)
            if prior["status"] in ("unresolved", "restart-confirmed"):
                raise ValueError(f"{count}: input exceeds frozen stop at {previous} starts")
        core = summarize(count, endpoints, cost_stop, method)
        core["endpoints"] = endpoints
        cores.append(core)
    return dict(rule_commit=RULE_COMMITS[method], method=method, sources=sources, cores=cores)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("runs", type=Path, nargs="+")
    parser.add_argument("--counts", required=True, help="comma-separated alpha counts")
    parser.add_argument("--method", choices=("v1", "v2", "v3", "v4"), default="v1")
    parser.add_argument("--verify", action="store_true", help="compute any missing fine checks")
    parser.add_argument("--fast-receipt", type=Path)
    parser.add_argument("--stop-for-cost", action="store_true")
    args = parser.parse_args()
    counts = list(map(int, args.counts.split(",")))
    from alpha_shape_gen import evaluate
    if not set(counts) <= allowed_counts(args.method) or counts != sorted(set(counts)):
        parser.error("use increasing distinct exposed (or, v3, preregistered) counts")
    if args.fast_receipt and not args.verify:
        parser.error("--fast-receipt requires --verify")
    start = time.monotonic()
    backend = None
    if args.verify:
        import m05final_tournament as audit

        audit._init()
        backend = "upstream-python"
        if args.fast_receipt:
            from alpha_shape_gen_fast import checked_attach

            backend = checked_attach(args.fast_receipt)
    result = pool(args.runs, counts, evaluate if args.verify else None, args.stop_for_cost, args.method)
    result.update(environment=env_info(), backend=backend, wall_s=time.monotonic()-start,
                  peak_rss_MiB=peak_rss_mib())
    with args.out.open("x") as fp:
        json.dump(result, fp, indent=2, allow_nan=False)
        fp.write("\n")
    for core in result["cores"]:
        print(core["count"], core["status"], core["agreeing"], core["second_basin_gap_MeV"])


if __name__ == "__main__":
    main()
