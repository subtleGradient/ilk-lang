"""Compare fastsearch runs with the frozen v2 receipts. Stdlib only.

  python3 fastsearch_report.py [--levels] RUN.jsonl...
"""
import json
import sys
from pathlib import Path

RESULTS = Path(__file__).resolve().parents[1] / "theory/results"
CORE = {6: "magnesium", 8: "sulfur", 4: "oxygen", 5: "neon"}


def starts(path):
    """{(count, seed): dict(wall, E, rE, grid, load, levels)} of one run file (ours or v2)."""
    rows = [json.loads(line) for line in Path(path).read_text().splitlines()]
    found = {}
    for row in rows:
        if "count" not in row:
            continue
        entry = found.setdefault((row["count"], row["restart"]), dict(levels=[], E=None, wall=None))
        if "fit" in row:
            entry["levels"].append((row.get("orders", [row["grid"]] * 3), row["fit"]["iterations"],
                                    row["fit"]["evaluations"], row.get("level_s"), row["fit"].get("engine")))
        if "accepted" in row:
            entry.update(E=row["accepted"]["E_LOCV4"], rE=row["accepted"]["rE"], grid=row["checked_grid"])
            entry["wall"] = row["wall_s"]                  # v2 files hold one start each
        if "start_s" in row:
            entry.update(wall=row["start_s"], load=row["load"][0])
    return found


def receipt(count, seed):
    path = RESULTS / f"alpha-shape-gen-v2-{CORE[count]}" / f"seeds-{seed:03d}.jsonl"
    rows = [json.loads(line) for line in path.read_text().splitlines()]
    return dict(starts(path)[count, seed], wall=rows[-1]["wall_s"], host=rows[0]["environment"]["host"])


def main():
    levels = "--levels" in sys.argv
    for name in (a for a in sys.argv[1:] if a != "--levels"):
        print(f"== {Path(name).name}")
        total = reference = 0.0
        for (count, seed), run in sorted(starts(name).items()):
            if run["wall"] is None:
                continue
            old = receipt(count, seed)
            if run["E"] is None:
                print(f"{count} {seed}: not accepted, {run['wall']:.0f} s")
                continue
            total += run["wall"]
            reference += old["wall"]
            print(f"{count} {seed}: {run['wall']:8.1f} s  receipt {old['wall']:7.1f} s  x{old['wall']/run['wall']:5.1f}"
                  f"  E {run['E']:.5f}  dE {run['E']-old['E']:+.5f}  dr {run['rE']-old['rE']:+.5f}"
                  f"  grid {run['grid']}/{old['grid']}")
            if levels:
                print("      ", [(tuple(o), it, ev, s and round(s, 1), e) for o, it, ev, s, e in run["levels"]])
        if total:
            print(f"total {total:.0f} s vs {reference:.0f} s: x{reference/total:.1f}")


if __name__ == "__main__":
    main()
