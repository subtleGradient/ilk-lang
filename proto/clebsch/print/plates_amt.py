"""AMT knot plates for judge v0, converted from the engine's committed runs. Nothing is re-run or tuned.

    python3 proto/clebsch/print/plates_amt.py      writes plates/amt-*.{csv,json}

amt-z0.04-g0       run 20261208-011343 (A = 1-6 have steady states; A = 7, 8 have none)
amt-sweep-<name>   the 16 zeta x gamma variants of run 20261208-011151 (A <= 4)

B/A(A) = (1 - E(A) / (A E(1))) * M_NUC, from the lowest-energy steady state per A, with the filter of
loop.py's score() at the runs' commits: E, Q, r_rms, edge finite, |Q - A| <= 0.35 A, edge <= 0.01.
The filter is restated here so the conversion needs no NumPy and no engine build; every value is
checked against the b in the run's own score record. A = 1 is 0 by construction, so it is not a row.
A variant with no prediction gets a plate with a header and no rows.
"""
import csv
import json
import math

import judge

M_NUC_KEV = 938918.7        # loop.py
RUNS = judge.ROOT / "proto/clebsch/runs"
PLATES = judge.ROOT / judge.CFG["plate"]["dir"]
MAIN_RUN, MAIN_THEORY = "20261208-011343", "z0.04-g0"
SWEEP_RUN = "20261208-011151"


def load_run(stamp):
    return json.loads((RUNS / f"{stamp}.json").read_text())


def reject(r):
    """Why a configuration is not a steady state of charge A; None if it is one."""
    if not all(math.isfinite(r[k]) for k in ("E", "Q", "r_rms", "edge")):
        return "nan"
    why = []
    if abs(r["Q"] - r["A"]) > 0.35 * r["A"]:
        why.append(f"charge lost (Q = {r['Q']:.3f})")
    if r["edge"] > 0.01:
        why.append(f"touching the box (edge = {r['edge']:.4f} > 0.01)")
    return ", ".join(why) or None


def predictions(run, theory):
    """{A: B/A keV} for A >= 2, checked against the run's score record."""
    best = {}
    for r in run["rows"]:
        if r["theory"] == theory and reject(r) is None and (r["A"] not in best or r["E"] < best[r["A"]]["E"]):
            best[r["A"]] = r
    out = {}
    if 1 in best:
        for A in sorted(best):
            if A >= 2:
                out[A] = (1 - best[A]["E"] / (A * best[1]["E"])) * M_NUC_KEV
    recorded = {int(A): p["b"] * M_NUC_KEV for A, p in run["score"][theory]["pred"].items() if "b" in p}
    assert out.keys() == recorded.keys(), (theory, sorted(out), sorted(recorded))
    assert all(math.isclose(out[A], recorded[A], rel_tol=1e-9) for A in out), (theory, out, recorded)
    return out


def write_plate(pid, label, stamp, theory, extra):
    run = load_run(stamp)
    values = predictions(run, theory)
    s = run["score"][theory]["strokes"]
    with open(PLATES / f"{pid}.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(judge.CFG["plate"]["csv_columns"])
        for A, v in values.items():
            w.writerow(["", "", "", A, f"{v:.6f}", "", 0])
    meta = {
        "id": pid, "label": label, "family": "continuum",
        "strokes": s["total"], "strokes_breakdown": {k: v for k, v in s.items() if k != "total"},
        "fitted_on": "none", "axes": "A", "compute_s": run["wall_s"],
        "provenance": {
            "script": "proto/clebsch/print/plates_amt.py",
            "run": f"proto/clebsch/runs/{stamp}.json", "theory": theory,
            "constants": run["score"][theory]["theory"],
            "lattice": {k: run["args"][k] for k in ("N", "hq", "seeds", "laps", "steps", "tol", "tier")},
            "value": "(1 - E(A)/(A*E(1))) * 938918.7 keV, lowest-energy steady state per A (loop.py score() filter)",
            **extra,
        },
    }
    (PLATES / f"{pid}.json").write_text(json.dumps(meta, indent=1) + "\n")
    print(f"{pid}: strokes={s['total']} A={list(values)}")


def main():
    PLATES.mkdir(exist_ok=True)
    seen = ("No constant was fitted by an optimizer. But loop.py scored the zeta x gamma sweep against "
            "A = 2-4 before judge v0 was frozen, and A = 2 and A = 4 are judge-v0 A-axis lockbox cells, "
            "so those cells are not unseen by whoever chose theory constants.")
    write_plate(f"amt-{MAIN_THEORY}", "AMT knot, zeta 0.04, gamma 0", MAIN_RUN, MAIN_THEORY,
                {"compute_s": "wall_s of the whole run, including A = 7, 8 and rejected seeds",
                 "selection": seen})
    sweep = load_run(SWEEP_RUN)
    for theory, s in sweep["score"].items():
        if theory == "_null":
            continue
        c = s["theory"]
        write_plate(f"amt-sweep-{theory}", f"AMT knot sweep, zeta {c['zeta']:g}, gamma {c['gamma']:g}",
                    SWEEP_RUN, theory,
                    {"compute_s": "wall_s of the one batch shared by all 16 sweep variants", "selection": seen})


if __name__ == "__main__":
    main()
