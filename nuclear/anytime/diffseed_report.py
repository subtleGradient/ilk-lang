"""Compare diffusion-seeded searches with the frozen v2 starts, same eval accounting. Provenance: OURS.

Cost per start = BFGS nfev at every optimization order + the protocol's own evaluate()
calls (one at the fit order, one at the next order when one exists) + fine checks.
'rep-evals' weight each eval by the native rotation-board size at that order (hardware-neutral
proxy for kernel cost). Diffusion starts also carry 1/keep of the grid-10 screening evals.
Basin hit = the frozen v2 same-basin test against the v2 confirmed best (0.01 MeV, 0.01 fm, same_shape).
"""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RES = HERE.parents[0] / "theory/results"
sys.path.insert(0, str(HERE.parents[0] / "theory/machines"))
from alpha_shape_gen_replay import same_shape  # noqa: E402

V2 = {4: "oxygen", 5: "neon", 6: "magnesium", 7: "silicon", 8: "sulfur"}
RUNS = HERE / "diffseed_runs"


def start_costs(rows):
    """Per (count, restart): evals, rep-evals, wall from a v1/v2-format search jsonl."""
    out, last_wall = {}, rows[0]["wall_s"]
    grids = rows[0]["grids"]
    for row in rows[1:]:
        if "count" not in row:
            continue
        key = (row["count"], row["restart"])
        c = out.setdefault(key, dict(evals=0, rep_evals=0, wall_s=0.0, by_grid={}))
        c["wall_s"] += row["wall_s"] - last_wall
        last_wall = row["wall_s"]
        if "fit" in row:
            # nfev + evaluate() at this order + evaluate() at the next order (always made if one exists)
            reps = row["evaluation"]["reps"]
            i = grids.index(row["grid"])
            k = row["fit"]["evaluations"] + 1 + (i + 1 < len(grids))
            c["evals"] += k
            c["rep_evals"] += k * reps
            c["by_grid"][row["grid"]] = c["by_grid"].get(row["grid"], 0) + k
    return out


def hit(endpoint, best):
    return (endpoint.get("status") == "checked" and endpoint["E_LOCV4"] - best["E_LOCV4"] <= 0.01
            and abs(endpoint["r_ch"] - best["r_ch"]) <= 0.01 and same_shape(endpoint["points"], best["points"]))


def v2_baseline(n):
    d = RES / f"alpha-shape-gen-v2-{V2[n]}"
    ck = json.loads((d / "checkpoint-08.json").read_text())
    core = ck["cores"][0]
    best = core["best"]
    starts = []
    for e in core["endpoints"]:
        src = d / e["source"] if (d / e["source"]).exists() else RES / e["source"]
        cost = start_costs([json.loads(s) for s in src.read_text().splitlines()])[(n, e["restart"])]
        fine = max(0, len(e.get("checks", [])) - 1)
        reps_fine = sum(c["reps"] for c in e.get("checks", [])[1:])
        starts.append(dict(restart=e["restart"], family=e["family"], evals=cost["evals"] + fine,
                           rep_evals=cost["rep_evals"] + reps_fine, search_wall_s=cost["wall_s"],
                           E=e.get("E_LOCV4"), hit=e["restart"] in core["agreeing"],
                           host=ck["sources"][e["source"]]["host"], threads=ck["sources"][e["source"]]["threads"]))
    return best, sorted(starts, key=lambda s: s["restart"])


def diff_starts(n, best, arm="diffusion"):
    pfile, sprefix = (f"propose-{n}.json", "search") if arm == "diffusion" else (f"screen-{n}.json", "ssearch")
    if not (RUNS / pfile).exists():
        return None, []
    prop = json.loads((RUNS / pfile).read_text())
    share = prop["screen_evals"] / len(prop["proposals"])
    out = []
    for i in range(len(prop["proposals"])):
        f = RUNS / f"{sprefix}-{n}-{i}.jsonl"
        fine = RUNS / f"{sprefix}-{n}-{i}.fine.json"
        if not fine.exists():
            out.append(dict(restart=i, status="missing"))
            continue
        rows = [json.loads(s) for s in f.read_text().splitlines()]
        cost = start_costs(rows)[(n, i)]
        e = json.loads(fine.read_text())
        reps_fine = sum(c["reps"] for c in e.get("checks", [])[1:])
        out.append(dict(restart=i, evals=cost["evals"] + e["fine_check_evals"] + share,
                        rep_evals=cost["rep_evals"] + reps_fine, search_wall_s=cost["wall_s"],
                        fine_check_s=e["fine_check_s"], E=e.get("E_LOCV4"), status=e["status"],
                        E10_start=prop["chosen_E10"][i], hit=hit(e, best),
                        host=rows[0]["environment"]["host"], threads=rows[0]["threads"],
                        peak_rss_MiB=rows[-1]["rss_MiB"]))
    return prop, out


def summary(starts):
    done = [s for s in starts if "evals" in s]
    hits = [s for s in done if s["hit"]]
    tot = sum(s["evals"] for s in done)
    tot_r = sum(s["rep_evals"] for s in done)
    first, acc = None, 0
    for s in done:
        acc += s["evals"]
        if s["hit"]:
            first = acc
            break
    return dict(starts=len(done), hits=len(hits), evals_total=round(tot), evals_per_start=round(tot / max(1, len(done))),
                evals_per_hit=round(tot / len(hits)) if hits else None,
                rep_evals_per_hit=round(tot_r / len(hits)) if hits else None,
                evals_to_first_hit=round(first) if first else None)


def main():
    report = {}
    for n in (4, 5, 6, 7, 8):
        best, v2 = v2_baseline(n)
        prop, ds = diff_starts(n, best)
        sprop, ss = diff_starts(n, best, "screen")
        e10 = sorted(prop["E10_samples"])
        report[n] = dict(
            v2_best_E=best["E_LOCV4"], v2_best_grid=best["grid"],
            pre_opt=dict(diff_best=e10[0], diff_median_all=e10[len(e10) // 2], diff_chosen=prop["chosen_E10"],
                         v2_best=min(prop["v2_seed_E10"]), v2_median=sorted(prop["v2_seed_E10"])[4],
                         v2_seeds=prop["v2_seed_E10"]),
            model=dict(conditioning=prop["conditioning"], ridge=prop["ridge"], train_counts=prop["train_counts"],
                       n_train=prop["n_train"], propose_wall_s=prop["wall_s"], screen_evals=prop["screen_evals"]),
            v2=summary(v2), v2_first4=summary(v2[:4]), diff=summary(ds),
            v2_starts=v2, diff_starts=ds)
        if sprop:
            report[n].update(screen_pre_opt=dict(best=min(sprop["E10_samples"]), chosen=sprop["chosen_E10"],
                                                 median_all=sorted(sprop["E10_samples"])[len(sprop["E10_samples"]) // 2]),
                             screen=summary(ss), screen_starts=ss)
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
