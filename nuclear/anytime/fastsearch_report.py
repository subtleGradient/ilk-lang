"""Compare fastsearch runs with the frozen v2 receipts. Stdlib only.

  python3 fastsearch_report.py [--levels | --summary] RUN.jsonl...
"""
import json
import math
import statistics
import sys
from pathlib import Path

RESULTS = Path(__file__).resolve().parents[1] / "theory/results"
CORE = {4: "oxygen", 5: "neon", 6: "magnesium", 7: "silicon", 8: "sulfur"}


def starts(path):
    """{(count, seed): dict(wall, E, rE, grid, load, levels)} of one run file (ours or v2)."""
    rows = [json.loads(line) for line in Path(path).read_text().splitlines()]
    found = {}
    for row in rows:
        if "count" not in row:
            continue
        entry = found.setdefault((row["count"], row["restart"]),
                                 dict(levels=[], E=None, wall=None, begun=row["wall_s"]))
        if "fit" in row:
            entry["levels"].append((row.get("orders", [row["grid"]] * 3), row["fit"]["iterations"],
                                    row["fit"]["evaluations"], row.get("level_s"), row["fit"].get("engine")))
        if "accepted" in row:
            entry.update(E=row["accepted"]["E_LOCV4"], rE=row["accepted"]["rE"], grid=row["checked_grid"],
                         certificate=row.get("double_max_gradient"),
                         points=next(r["points"] for r in reversed(rows[:rows.index(row)]) if "fit" in r))
            entry["wall"] = row["wall_s"]                  # v2 files hold one start each
        if "start_s" in row:
            entry.update(wall=row["start_s"], load=row["load"][0])
    return found


def receipt(count, seed):
    path = RESULTS / f"alpha-shape-gen-v2-{CORE[count]}" / f"seeds-{seed:03d}.jsonl"
    shared = not path.exists()
    if shared:                                   # 28Si starts 0-3 share one file (tosh)
        path = RESULTS / f"alpha-shape-gen-v2-{CORE[count]}-seeds0-3.jsonl"
    rows = [json.loads(line) for line in path.read_text().splitlines()]
    found = starts(path)[count, seed]
    # one start per file: the whole process; shared file: from this start's first row to its acceptance
    wall = found["wall"] - found["begun"] if shared else rows[-1]["wall_s"]
    return dict(found, wall=wall, host=rows[0]["environment"]["host"])


def spectrum(points):
    """Sorted centre-centre distances (fm): equal for congruent shapes under any relabelling."""
    return sorted(math.dist(a, b) for i, a in enumerate(points) for b in points[:i])


def summary(files):
    """One line over several run files: basin agreement and summed wall time."""
    found = {}
    for name in files:
        found.update({k: v for k, v in starts(name).items() if v["wall"] is not None})
    pairs = [(v, receipt(*k)) for k, v in sorted(found.items())]
    ok = [(v, o) for v, o in pairs if v["E"] is not None]
    total, reference = sum(v["wall"] for v, _ in pairs), sum(o["wall"] for _, o in pairs)
    distance = max(max(abs(a - b) for a, b in zip(spectrum(v["points"]), spectrum(o["points"]))) for v, o in ok)
    certificates = [v["certificate"] for v, _ in ok if v["certificate"] is not None]
    print(f"starts {len(pairs)}, accepted {len(ok)}, within 0.01 MeV {sum(abs(v['E']-o['E']) < .01 for v, o in ok)}, "
          f"max |dE| {max(abs(v['E']-o['E']) for v, o in ok):.5f} MeV, max |dr| "
          f"{max(abs(v['rE']-o['rE']) for v, o in ok):.5f} fm, max sorted-distance difference {distance:.3f} fm, "
          f"max double gradient {max(certificates) if certificates else float('nan'):.3f}, "
          f"summed start wall {total:.0f} s vs {reference:.0f} s: x{reference/total:.1f}, median per start "
          f"x{statistics.median(o['wall']/v['wall'] for v, o in pairs):.1f}")


def main():
    if "--summary" in sys.argv:
        summary([a for a in sys.argv[1:] if a != "--summary"])
        return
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
