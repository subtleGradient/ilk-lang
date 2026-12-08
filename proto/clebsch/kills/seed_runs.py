"""Graveyard records for the T00 runs and the linear-E(A) test (plates_runs.py's variants).

    python3 proto/clebsch/kills/seed_runs.py

Existing records are never overwritten. No measured value is read: the runs were made with --no-score, and each
record rests on the run's energies alone.

- `failed-as-run`: no E(A) exponent is defined (no charge-1 knot, or fewer than 4 of A = 1-6 held). A fact about
  the run (its lattice, box and budget), not proof about the theory.
- `invalidated`: an exponent p < 0.98 on A = 1-6 (the linear-E(A) test, preregistered in
  .tasks/task-continuum-linear-ea-test.md). The T00 runs predate the test and are judged by it only through A = 1.
A variant with p >= 0.98 gets no record.
"""
import hashlib
import json
import sys
from pathlib import Path

KILLS = Path(__file__).resolve().parent
sys.path.insert(0, str(KILLS.parent / "print"))
import plates_runs as P   # noqa: E402

DATE = "2026-12-08"
COMMITS = {"t00": "19f8054", "linea": "84fceb9"}   # the commit holding each kind's runs
WHY_T00 = ("knots unwind through cavitated links: in both T00 forms a cavitated cell costs a finite 1/zeta, so the "
           "cavitation wall that holds the Lagrangian's knots is gone, and on this lattice the charge leaks through "
           "links at that finite cost")
PREREG = ".tasks/task-continuum-linear-ea-test.md#preregistration-2026-12-08-committed-before-any-candidate-run"


def main():
    for pid, stamp, theory, note, kind in P.variants():
        rid = f"{DATE}-{pid}"
        path = KILLS / f"{rid}.json"
        if path.exists():
            print(f"keep {path.name}")
            continue
        a = P.analyse(stamp, theory)
        th, c = a["theory"], a["theory"]["theory"]
        run_file = P.RUNS_DIR / f"{stamp}.json"
        if a["p"] is not None and a["p"] >= P.P_PASS:
            print(f"alive {pid}: p = {a['p']:.3f}")
            continue
        missing = [A for A in P.A_FIT if A not in a["best"] and A <= a["run"]["args"]["amax"]]
        if a["p"] is None:
            category = "failed-as-run"
            held = [A for A in P.A_FIT if A in a["best"]]
            if c["form"] in (1, 2):
                why = WHY_T00
            elif c["form"] == 4:
                why = ("A:A alone has no gradient term, so by Derrick scaling a knot lowers its energy by spreading: "
                       "every configuration lost charge (Q well below A) or reached the box (edge > 0.01)")
            elif c["zeta"] >= 0.16:
                why = ("at zeta = 0.16 on h = 0.203 the initial rule could not bring the peak load under 0.9 for "
                       "A >= 2 (seed 1) and A >= 3 (both seeds) before its widening cap (R = 3.77), so those "
                       "fields started past cavitation and were nan from the first step")
            else:
                why = "the knots did not stay steady states of charge A in this box and budget"
            summary = (f"No E(A) exponent: {'no charge-1 knot held' if 1 not in a['best'] else 'too few A held'}"
                       f" (steady states at A = {held or 'none'}). {why[0].upper() + why[1:]}.")
            test = ("linear-E(A) test: hold a knot of charge A at A = 1 and at least 4 of A = 1-6" if kind == "linea"
                    else "hold a charge-1 knot (every prediction needs E(1))")
        else:
            category = "invalidated"
            summary = (f"E(A) grows as A^{a['p']:.3f} on A = {a['fit_A']}, below the preregistered p >= 0.98: "
                       f"binding per nucleon grows with A instead of saturating.")
            test = "linear-E(A) test: p >= 0.98 on A = 1-6"
        record = {
            "id": rid,
            "contestant": {
                "name": pid, "family": "continuum", "constants": c, "form": P.FORM_LABEL[c["form"]],
                "strokes": th["strokes"]["total"], "plate": f"proto/clebsch/print/plates/{pid}.csv",
            },
            "commit": COMMITS[kind],
            "category": category,
            "test": test,
            "evidence": {
                "summary": summary,
                "run": f"proto/clebsch/runs/{run_file.name}",
                "run_sha256": hashlib.sha256(run_file.read_bytes()).hexdigest(),
                "run_note": note,
                "lattice": {k: a["run"]["args"].get(k) for k in ("N", "hq", "amax", "seeds", "laps", "steps", "tier",
                                                                  "cap_s", "capped")},
                "E_exponent": {"p": a["p"], "A": a["fit_A"],
                               "E": {str(A): a["best"][A]["E"] for A in a["fit_A"]}},
                "preregistration": PREREG if kind == "linea" else None,
                "no_steady_state": {"A": missing, "text": "no steady state of charge A within the run budget",
                                    "rejected_configurations": a["rejected"]} if missing else None,
            },
            "rule": ("an energy whose nuclei never stop binding harder cannot match the measured B/A saturation "
                     "(linear-E(A) test); wrong destination, not cheating" if category == "invalidated" else
                     "no prediction: failed as run, not a theory kill; a bigger lattice, a finer h or another initial "
                     "rule would be a new entry, judged on arrival"),
            "date": DATE,
            "signature": {
                "axis": "A", "A": [2, 3, 4, 5, 6],
                "B_per_A_keV": [float(f"{a['pred'][A]:.3g}") if A in a["pred"] else None for A in (2, 3, 4, 5, 6)],
            },
        }
        path.write_text(json.dumps(record, indent=1, allow_nan=False) + "\n")
        print(f"{category} {path.name}: {summary}")


if __name__ == "__main__":
    main()
