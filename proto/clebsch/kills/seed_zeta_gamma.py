"""Seeds the graveyard with the zeta x gamma sweep (run 20261208-011151, commit 12836c6).

    python3 proto/clebsch/kills/seed_zeta_gamma.py

Existing records are never overwritten. Reads the run's own score and the `null` baseline plate
(plates/null.{csv,json}, written by plates_baselines.py); it computes no null model of its own.
A variant is recorded only if it is worse than the null: by the run's own loss, and on every
A = 2-4 cell set it predicts.
"""
import hashlib
import json
import math
import sys
from pathlib import Path

KILLS = Path(__file__).resolve().parent
sys.path.insert(0, str(KILLS.parent / "print"))
import judge        # noqa: E402
import plates_amt   # noqa: E402

COMMIT = "12836c6"
OLD_COMMIT = "3ad4a26"      # before the 2026-12-08 history rewrite
DATE = "2026-12-08"
CELLS = (2, 3, 4)
NO_STATE = "no steady state of charge A within the run budget"


def rms(d):
    return math.sqrt(sum(x * x for x in d) / len(d))


def main():
    run = plates_amt.load_run(plates_amt.SWEEP_RUN)
    run_file = plates_amt.RUNS / f"{plates_amt.SWEEP_RUN}.json"
    cells = judge.load_reference()
    ref = judge.axis_cells(cells, "A")
    null_csv = judge.ROOT / judge.CFG["plate"]["dir"] / "null.csv"
    null = judge.plate_on_axis(judge.load_plate(null_csv), cells, "A")
    null_loss = run["score"]["_null"]["loss"]

    for theory, s in run["score"].items():
        if theory == "_null":
            continue
        rid = f"{DATE}-amt-sweep-{theory}"
        path = KILLS / f"{rid}.json"
        if path.exists():
            print(f"keep {path.name}")
            continue
        pred = plates_amt.predictions(run, theory)
        have = [A for A in CELLS if A in pred]
        missing = [A for A in CELLS if A not in pred]
        assert s["loss"] > null_loss, (theory, "not worse than the run's null: not recorded")
        binding = None
        if have:
            mine = rms([pred[A] - ref[A]["value"] for A in have])
            theirs = rms([null[A]["value"] - ref[A]["value"] for A in have])
            assert mine > theirs, (theory, "not worse than the null plate: not recorded")
            binding = {"A": have, "rms_keV": mine, "null_rms_keV": theirs, "ratio": mine / theirs}
        rejected = {}
        for r in run["rows"]:
            why = plates_amt.reject(r)
            # A = 1 matters too: every prediction needs E(1)
            if r["theory"] == theory and r["A"] in [1] + missing and why:
                rejected.setdefault(str(r["A"]), []).append(f"seed {r['seed']}: {why}")

        said = []
        if binding:
            said.append(f"B/A RMS error on A = {have} is {binding['rms_keV']:.0f} keV against the null plate's "
                        f"{binding['null_rms_keV']:.0f} keV")
        if missing:
            said.append(f"A = {missing}: {NO_STATE}")
        said.append(f"the run's own loss is {s['loss']:.4f} against its null model's {null_loss:.4f}")

        record = {
            "id": rid,
            "contestant": {
                "name": f"amt-sweep-{theory}", "family": "continuum", "constants": s["theory"],
                "strokes": s["strokes"]["total"], "plate": f"proto/clebsch/print/plates/amt-sweep-{theory}.csv",
            },
            "commit": COMMIT,
            "category": "invalidated",
            "test": "worse than the null model on A = 2-4 binding",
            "evidence": {
                "summary": "; ".join(said) + ".",
                "run": f"proto/clebsch/runs/{run_file.name}",
                "run_sha256": hashlib.sha256(run_file.read_bytes()).hexdigest(),
                "commit_before_history_rewrite": OLD_COMMIT,
                "run_score": {
                    "loss": s["loss"], "null_loss": null_loss,
                    "loss_definition": "RMS of ln(pred/real) over b and charge-radius ratio on A = 2-4; "
                                       "an A with no steady state counts 5.0. Not binding alone.",
                },
                "null_plate": {
                    "path": "proto/clebsch/print/plates/null.csv",
                    "sha256": hashlib.sha256(null_csv.read_bytes()).hexdigest(),
                    "judge": judge.identity(),
                    "binding_A2_4": binding,
                },
                "no_steady_state": {"A": missing, "text": NO_STATE, "rejected_configurations": rejected}
                                   if missing else None,
            },
            "rule": "baseline ladder: a contestant must beat the rung below (direction note 2026-12-08, rule 6); "
                    "wrong destination, not cheating",
            "date": DATE,
            "signature": {
                "axis": "A", "A": list(CELLS),
                "B_per_A_keV": [float(f"{pred[A]:.3g}") if A in pred else None for A in CELLS],
            },
        }
        path.write_text(json.dumps(record, indent=1, allow_nan=False) + "\n")
        print(f"kill {path.name}: {record['evidence']['summary']}")


if __name__ == "__main__":
    main()
