"""Assemble the preregistered v4 forecast (alpha-shape-gen-forecast.json) from each count's final checkpoint.

A count with a final (restart-confirmed or unresolved) checkpoint contributes that core unchanged. A count whose
panel was stopped by the preregistered hard wall cap before reaching such a checkpoint is entered as
unresolved, reason "cost stop", with no energy. Nothing else is accepted.
"""

import argparse
import json
from pathlib import Path

from alpha_shape_gen_pool import PANEL, RULE_COMMITS, matches_rule


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("--dir", action="append", nargs=2, metavar=("COUNT", "DIRECTORY"), required=True)
    parser.add_argument("--capped", type=int, action="append", default=[],
                        help="count stopped at the hard wall cap (no final checkpoint)")
    args = parser.parse_args()
    panel = json.loads(PANEL.read_text())["counts"]
    dirs = {int(n): Path(d) for n, d in args.dir}
    if sorted(dirs) != panel:
        raise ValueError(f"need exactly one directory per panel count {panel}")
    cores, sources = [], {}
    for n in panel:
        checkpoints = sorted(dirs[n].glob("checkpoint-*.json"))
        final = None
        if checkpoints:
            record = json.loads(checkpoints[-1].read_text())
            if not matches_rule(record["rule_commit"], "v4") or record["method"] != "v4":
                raise ValueError(f"{checkpoints[-1]}: not a v4 checkpoint")
            core, = record["cores"]
            if core["status"] in ("restart-confirmed", "unresolved"):
                final = core
                sources[str(n)] = dict(checkpoint=checkpoints[-1].name, sources=record["sources"],
                                       fine_check_wall_s=record["wall_s"], backend=record["backend"])
        if final is None:
            if n not in args.capped:
                raise ValueError(f"{n}: no final checkpoint and not declared capped")
            clock = dirs[n] / "search-clock.json"
            final = dict(count=n, status="unresolved", reason="cost stop",
                         completed_blocks_wall_s=json.loads(clock.read_text())["search_wall_s"] if clock.exists()
                         else 0.0, finished_starts=len(list(dirs[n].glob("seeds-*.jsonl"))))
        elif n in args.capped:
            raise ValueError(f"{n}: declared capped but has a final checkpoint")
        cores.append(final)
    with args.out.open("x") as fp:
        json.dump(dict(rule_commit=RULE_COMMITS["v4"], method="v4", panel=panel, cores=cores, sources=sources),
                  fp, indent=2, allow_nan=False)
        fp.write("\n")
    for core in cores:
        print(core["count"], core["status"], core.get("best", {}).get("E_LOCV4"))


if __name__ == "__main__":
    main()
