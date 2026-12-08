"""Compare a frozen-v2 checkpoint with the exposed audit and observed v1 endpoints."""

import argparse
import json
from collections import defaultdict
from pathlib import Path

from alpha_shape_gen import EXPOSED
from alpha_shape_gen_pool import RULE_COMMITS, matches_rule
from alpha_shape_gen_replay import REFERENCE


def comparisons(checkpoint, history):
    if not matches_rule(checkpoint["rule_commit"], "v2") or checkpoint["method"] != "v2":
        raise ValueError("expected a frozen v2 checkpoint")
    audit = json.loads(REFERENCE.read_text())["results"]
    raw, refined = defaultdict(dict), defaultdict(dict)
    for path in history:
        if path.suffix == ".jsonl":
            records = [json.loads(line) for line in path.read_text().splitlines()]
            if records[0]["mode"] != "search" or records[0].get("method", "v1") != "v1":
                raise ValueError(f"{path}: not a v1 search")
            for row in records:
                if "accepted" in row:
                    raw[row["count"]][row["restart"]] = (row["accepted"]["E_LOCV4"], "unconfirmed local endpoint", path.name)
        else:
            record = json.loads(path.read_text())
            if record.get("rule_commit") != RULE_COMMITS["v1"]:
                raise ValueError(f"{path}: not a v1 checkpoint")
            for core in record["cores"]:
                for endpoint in core["endpoints"]:
                    if endpoint["status"] == "checked":
                        status = "checked endpoint"
                        if endpoint["restart"] in core["agreeing"]:
                            status = "singleton" if len(core["agreeing"]) == 1 else core["status"]
                        refined[core["count"]][endpoint["restart"]] = (endpoint["E_LOCV4"], status, path.name)
    for core in checkpoint["cores"]:
        n = core["count"]
        if n not in EXPOSED:
            raise ValueError("validation report is exposed-only")
        reference = min((r for r in audit if r["na"] == n), key=lambda r: r["E_LOCV4"])
        # Keep search and fine-check costs separate; do not double-count a multi-seed receipt.
        files = {e["source"] for e in core["endpoints"]}
        hosts = defaultdict(float)
        for name in files:
            src = checkpoint["sources"][name]
            hosts[src["host"]] += src["wall_s"]
        row = dict(count=n, starts=core["attempted_starts"], status=core["status"],
                   families=core["agreeing_families"], agreeing=core["agreeing"],
                   second_basin_gap_MeV=core["second_basin_gap_MeV"],
                   search_wall_s_by_host=dict(hosts), search_wall_s_per_start=sum(hosts.values())/core["attempted_starts"],
                   search_peak_rss_MiB=max(checkpoint["sources"][name]["peak_rss_MiB"] for name in files),
                   audit_E=reference["E_LOCV4"], v1_status="absent")
        if len(checkpoint["cores"]) == 1:
            row.update(fine_check_wall_s=checkpoint["wall_s"], fine_check_peak_rss_MiB=checkpoint["peak_rss_MiB"])
        # A fine check supersedes its own seed's earlier coarse receipt.
        baselines = {**raw[n], **refined[n]}
        if baselines:
            value, status, name = min(baselines.values(), key=lambda b: (b[0], b[1] != "restart-confirmed"))
            row.update(v1_E=value, v1_status=status, v1_source=name)
        if "best" in core:
            energy = core["best"]["E_LOCV4"]
            row.update(best_checked_E=energy, delta_vs_audit_MeV=energy-reference["E_LOCV4"])
            if baselines:
                delta = energy-row["v1_E"]
                row.update(delta_vs_lowest_v1_MeV=delta,
                           matches_or_beats_all_observed_v1=core["status"] == "restart-confirmed" and delta <= 0.01)
        yield row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkpoints", nargs="+", type=Path)
    parser.add_argument("--v1", nargs="*", default=[], type=Path)
    args = parser.parse_args()
    for path in args.checkpoints:
        for row in comparisons(json.loads(path.read_text()), args.v1):
            print(json.dumps(row, allow_nan=False))


if __name__ == "__main__":
    main()
