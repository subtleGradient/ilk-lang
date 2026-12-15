"""Score emsseed.py searches: which starts reach the confirmed basin, and at what cost. Provenance: OURS.

  python emsseed_report.py RUN_DIR [COUNT ...]      prints a table; writes RUN_DIR/report.json

A hit is the frozen same-basin test (0.01 MeV, 0.01 fm, same_shape) against the best of the v3 checkpoint. `lower`
counts checked endpoints more than 0.01 MeV *below* that best: those would be a new basin, not a hit. Cost is each
start's process wall time plus the arm's screening time; training time is reported apart, for it is paid once.
"""
import json
import sys
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "theory/machines"))
from alpha_shape_gen_replay import same_shape  # noqa: E402

CORE = {4: "oxygen", 5: "neon", 6: "magnesium", 7: "silicon", 8: "sulfur", 9: "argon"}


def one_sided(hits, n, other, m):
    """Fisher's exact test: the chance of at least `hits` of n if both arms share one hit rate."""
    total = hits + other
    return sum(comb(n, k) * comb(m, total - k) for k in range(hits, min(n, total) + 1)) / comb(n + m, total)


def main():
    runs = Path(sys.argv[1])
    counts = [int(a) for a in sys.argv[2:]] or sorted(CORE)
    report = {}
    print("count arm      hits  accepted  lower  median E10 of starts  wall/hit (s)  gradients/start  endpoints (MeV: starts)")
    for n in counts:
        core = json.loads((HERE.parent / f"theory/results/alpha-shape-gen-v3-{CORE[n]}/checkpoint-08.json").read_text())
        best = core["cores"][0]["best"]
        for arm in ("ems", "screen"):
            ends = [json.loads(p.read_text()) for p in sorted(runs.glob(f"run-{n}-{arm}-*.end.json"))]
            if not ends:
                continue
            chosen = json.loads((runs / f"starts-{n}-{arm}.json").read_text())
            done = [e for e in ends if e["status"] == "checked"]
            hit = [e["index"] for e in done if abs(e["E_LOCV4"] - best["E_LOCV4"]) <= 0.01
                   and abs(e["r_ch"] - best["r_ch"]) <= 0.01 and same_shape(e["points"], best["points"])]
            lower = [e["index"] for e in done if e["E_LOCV4"] < best["E_LOCV4"] - 0.01]
            basins = {}
            for e in sorted(done, key=lambda e: e["E_LOCV4"]):
                key = next((k for k in basins if abs(k - e["E_LOCV4"]) <= 0.02), e["E_LOCV4"])
                basins[key] = basins.get(key, 0) + 1
            wall = chosen["wall_s"] + sum(e["wall_s"] for e in ends)
            e10 = sorted(chosen["chosen_E10"])
            row = dict(starts=len(ends), hits=len(hit), hit_index=hit, accepted=len(done), lower=lower, wall_s=wall,
                       screen_s=chosen["wall_s"], wall_per_hit_s=wall / len(hit) if hit else None,
                       gradients=sum(e["gradients"] for e in ends), median_E10=e10[len(e10) // 2], reference=best["E_LOCV4"],
                       basins=[[round(k, 4), v] for k, v in basins.items()])
            report.setdefault(str(n), {})[arm] = row
            per = f"{row['wall_per_hit_s']:.0f}" if hit else "-"
            print(f"{n:<5} {arm:8} {len(hit)}/{len(ends):<4} {len(done):<9} {len(lower):<6} {row['median_E10']:<21.2f} {per:<13} "
                  f"{row['gradients'] / len(ends):<16.0f} " + ", ".join(f"{k:.3f}: {v}" for k, v in list(basins.items())[:4]))
    test = [report[k] for k in ("8", "9") if len(report.get(k, {})) == 2]
    if len(test) == 2:
        h = {arm: sum(r[arm]["hits"] for r in test) for arm in ("ems", "screen")}
        m = {arm: sum(r[arm]["starts"] for r in test) for arm in ("ems", "screen")}
        lead = [r["ems"]["hits"] - r["screen"]["hits"] for r in test]
        verdict = ("helps" if sum(lead) >= 6 and min(lead) >= 0 else
                   "hurts" if sum(lead) <= -6 and max(lead) <= 0 else "no demonstrated difference")
        report["verdict"] = dict(hits=h, starts=m, verdict=verdict,
                                 fisher_one_sided=one_sided(h["ems"], m["ems"], h["screen"], m["screen"]))
        print("test counts 8 and 9:", report["verdict"])
    (runs / "report.json").write_text(json.dumps(report, indent=1) + "\n")


if __name__ == "__main__":
    main()
