"""A-axis plates from the engine's unscored runs (loop.py --no-score): the T00 runs and the linear-E(A) test.

    python3 proto/clebsch/print/plates_runs.py      writes plates/t00-*.{csv,json} and plates/linea-*.{csv,json}

Nothing is re-run or tuned, and no measured value is read: the runs were made with --no-score, and this
conversion reads only their energies. The judge scores the plates once, on the page.

Filter (the linear-E(A) preregistration, .tasks/task-continuum-linear-ea-test.md): a configuration is a steady
state of charge A when E, Q, r_rms, edge are finite, |Q - A| < 0.5 and edge <= 0.01. That is stricter than
loop.py's 35% charge tolerance (plates_amt.py), which admitted a lost unit at A = 5 in the T00 runs.

B/A(A) = (1 - E(A) / (A E(1))) * M_NUC from the lowest-energy steady state per A. Without a charge-1 knot nothing is
predicted, and the plate has a header and no rows.

E(A) exponent p: the least-squares slope of ln E on ln A over the A = 1-6 that have a steady state, defined only
if A = 1 and at least 4 of A = 1-6 have one. Pass: p >= 0.98.
"""
import csv
import json
import math

import judge

M_NUC_KEV = 938918.7        # loop.py
RUNS_DIR = judge.ROOT / "proto/clebsch/runs"
PLATES = judge.ROOT / judge.CFG["plate"]["dir"]
P_PASS, A_FIT, MIN_A = 0.98, range(1, 7), 4

# (run stamp, plate id prefix, id suffix, what the run was)
T00_RUNS = [
    ("20261208-114827", "t00-", "", "T00 main run: A = 1-6, h = 0.203, with the Lagrangian control"),
    ("20261208-115344", "t00-", "", "T00 follow-up: zeta and gamma"),
    ("20261208-115455", "t00-", "-h125", "T00 follow-up: A = 1 at h = 0.125"),
    ("20261208-115957", "t00-", "", "T00 follow-up: larger gamma"),
]
LINEA_RUNS = [      # the preregistered linear-E(A) grid, three batches
    ("20261208-121648", "linea-", "", "linear-E(A) test: L and det, tosh vulkan"),
    ("20261208-121550", "linea-", "", "linear-E(A) test: SS and AA, tosh vulkan"),
    ("20261208-124116", "linea-", "", "linear-E(A) test: t1 and t2, cake c99 (30 laps, 1747 s; ended unconverged)"),
]
FORM_LABEL = {0: "L = 1/4(U:U - 4)", 1: "T00 (paper section 4.1)", 2: "T00 + vorticity (ours, T3)",
              3: "SS = 1/4(S:S - 4)", 4: "AA = 1/4 A:A", 5: "det = (-det U - 1)/2"}
FORM_ID = {0: "L", 1: "t1", 2: "t2", 3: "SS", 4: "AA", 5: "det"}


def load_run(stamp):
    return json.loads((RUNS_DIR / f"{stamp}.json").read_text())


def reject(r):
    """Why a configuration is not a steady state of charge A; None if it is one."""
    if not all(isinstance(r[k], (int, float)) and math.isfinite(r[k]) for k in ("E", "Q", "r_rms", "edge")):
        return "nan"
    why = []
    if not abs(r["Q"] - r["A"]) < 0.5:
        why.append(f"charge lost (Q = {r['Q']:.3f})")
    if r["edge"] > 0.01:
        why.append(f"touching the box (edge = {r['edge']:.4f} > 0.01)")
    return ", ".join(why) or None


def best_states(run, theory):
    best = {}
    for r in run["rows"]:
        if r["theory"] == theory and reject(r) is None and (r["A"] not in best or r["E"] < best[r["A"]]["E"]):
            best[r["A"]] = r
    return best


def predictions(best):
    """{A: B/A keV} for A >= 2."""
    if 1 not in best:
        return {}
    return {A: (1 - best[A]["E"] / (A * best[1]["E"])) * M_NUC_KEV for A in sorted(best) if A >= 2}


def exponent(best):
    """(p, the A used), or (None, the A used) when p is not defined."""
    As = [A for A in A_FIT if A in best]
    if 1 not in best or len(As) < MIN_A:
        return None, As
    x = [math.log(A) for A in As]
    y = [math.log(best[A]["E"]) for A in As]
    mx, my = sum(x) / len(x), sum(y) / len(y)
    p = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    return p, As


def variants():
    """every (plate id, run stamp, theory, run note, kind) this builder owns."""
    out = []
    for kind, runs in (("t00", T00_RUNS), ("linea", LINEA_RUNS)):
        for stamp, prefix, suffix, note in runs:
            run = load_run(stamp)
            for theory, t in run["theories"].items():
                if kind == "t00" and t["theory"]["form"] not in (1, 2):
                    continue            # the Lagrangian control in the T00 runs is already plate amt-z0.04-g0
                out.append((f"{prefix}{theory}{suffix}", stamp, theory, note, kind))
    return out


def analyse(stamp, theory):
    run = load_run(stamp)
    best = best_states(run, theory)
    p, As = exponent(best)
    rejected = {}
    for r in run["rows"]:
        if r["theory"] == theory and reject(r):
            rejected.setdefault(str(r["A"]), []).append(f"seed {r['seed']}: {reject(r)}")
    return {"run": run, "best": best, "pred": predictions(best), "p": p, "fit_A": As, "rejected": rejected,
            "theory": run["theories"][theory]}


def write_plate(pid, stamp, theory, note, kind):
    a = analyse(stamp, theory)
    run, th = a["run"], a["theory"]
    c = th["theory"]
    with open(PLATES / f"{pid}.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(judge.CFG["plate"]["csv_columns"])
        for A, v in a["pred"].items():
            w.writerow(["", "", "", A, f"{v:.6f}", "", 0])
    s = th["strokes"]
    label = f"{FORM_LABEL[c['form']]}, zeta {c['zeta']:g}, gamma {c['gamma']:g}"
    if run["args"]["hq"] != 208:
        label += f", h {run['args']['hq'] / 1024:g}"
    meta = {
        "id": pid, "label": label, "family": "continuum",
        "strokes": s["total"], "strokes_breakdown": {k: v for k, v in s.items() if k != "total"},
        "fitted_on": "none", "axes": "A", "compute_s": run["wall_s"],
        "provenance": {
            "script": "proto/clebsch/print/plates_runs.py",
            "run": f"proto/clebsch/runs/{stamp}.json", "run_note": note, "theory": theory, "constants": c,
            "lattice": {k: run["args"].get(k) for k in ("N", "hq", "amax", "seeds", "laps", "steps", "tol", "tier",
                                                         "cap_s", "capped")},
            "value": "(1 - E(A)/(A*E(1))) * 938918.7 keV, lowest-energy steady state per A "
                     "(|Q - A| < 0.5, edge <= 0.01)",
            "E_exponent": {"p": a["p"], "A": a["fit_A"], "pass": None if a["p"] is None else a["p"] >= P_PASS,
                           "rule": "least-squares slope of ln E on ln A, A = 1-6; defined with A = 1 and >= 4 A; "
                                   "pass p >= 0.98 (preregistered)"},
            "compute_s": "wall_s of the whole batch the variant ran in",
            "selection": "No constant was fitted. The runs read no measured data (--no-score); the constants "
                         "are the preregistered grid or the T00 follow-ups' hand-picked values.",
        },
    }
    (PLATES / f"{pid}.json").write_text(json.dumps(meta, indent=1) + "\n")
    ps = "-" if a["p"] is None else f"{a['p']:.3f}"
    print(f"{pid}: strokes={s['total']} predicts A={list(a['pred'])} p={ps} on A={a['fit_A']}")


def main():
    PLATES.mkdir(exist_ok=True)
    for v in variants():
        write_plate(*v)


if __name__ == "__main__":
    main()
