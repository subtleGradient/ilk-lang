"""Gap loop lap 1, numerical-only check: is the M03 A = 3 correlated-Gaussian basis converged?

Ours; no physics change. Runs nuclear/theory/machines/trinucleon_ff.py (frozen, unmodified) with
M03 (pinned sha256, unmodified on disk) loaded as usual, then replaces the basis-grid literals
inside M03's run_a3_a4_benchmarks (M03 L911-922) by denser or wider grids and re-executes that one
function in M03's own namespace. Each literal substitution is asserted to hit exactly once.

  --basis author    the author's grids (must reproduce the scored run)
  --basis dense     same ranges, ~1.5x points per axis (S: 7x(1+4x6) -> 10x(1+6x6); D: 6x6 -> 8x9)
  --basis wide      author's point density, ranges widened down and up

Scores 3H only: 3He (nuc-2-1) is a lockbox card, so no 3He residual is formed here. The output
JSON keeps 3He energies and radii (model-only numbers), not its form-factor gaps.

Run on tosh or cake: ilk-python nuclear/gap-loop/m03_basis.py --basis dense --out FILE
"""
import argparse
import csv
import importlib.util
import inspect
import json
import os
import statistics
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NG = os.path.join(ROOT, "repos", "asymmetric-tensor", "Nuclear Geometry")
TFF = os.path.join(ROOT, "nuclear", "theory", "machines", "trinucleon_ff.py")
COLLARD = os.path.join(ROOT, "nuclear", "cards", "data", "reference", "collard1964-table2.csv")

GRIDS = {
    "author": {},
    "dense": {
        "np.geomspace(0.80, 9.50, 7)": "np.geomspace(0.80, 9.50, 10)",
        "np.geomspace(0.30, 1.25, 4)": "np.geomspace(0.30, 1.25, 6)",
        "np.geomspace(0.38, 3.20, 6)": "np.geomspace(0.38, 3.20, 8)",
        "np.geomspace(0.95, 6.00, 4)": "np.geomspace(0.95, 6.00, 6)",
        "np.geomspace(1.35, 4.00, 2)": "np.geomspace(1.35, 4.00, 3)",
    },
    "wide": {
        "np.geomspace(0.80, 9.50, 7)": "np.geomspace(0.55, 14.0, 9)",
        "np.geomspace(0.30, 1.25, 4)": "np.geomspace(0.20, 1.60, 5)",
        "np.geomspace(0.38, 3.20, 6)": "np.geomspace(0.25, 4.50, 7)",
        "np.geomspace(0.95, 6.00, 4)": "np.geomspace(0.70, 9.00, 5)",
        "np.geomspace(1.35, 4.00, 2)": "np.geomspace(1.00, 6.00, 3)",
    },
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--basis", choices=sorted(GRIDS), required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--score-raw", action="store_true",
                    help="skip the M03 run; score an existing OUT.raw.json (stdlib only)")
    a = ap.parse_args()
    raw = a.out + ".raw.json"
    if not a.score_raw:
        run_m03(a, raw)
    score(a, raw)


def run_m03(a, raw):
    spec = importlib.util.spec_from_file_location("tff", TFF)
    tff = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tff)
    orig_load = tff.load

    def load(path, name, want):
        mod = orig_load(path, name, want)
        if name == "m03" and GRIDS[a.basis]:
            src = inspect.getsource(mod.run_a3_a4_benchmarks)
            for old, new in GRIDS[a.basis].items():
                assert src.count(old) == 1, (old, src.count(old))
                src = src.replace(old, new)
            exec(compile(src, f"<m03 run_a3_a4_benchmarks basis={a.basis}>", "exec"), mod.__dict__)
        return mod

    tff.load = load
    tff.main(["--ng", NG, "--phase", "score", "--out", raw])


def score(a, raw):
    res = json.load(open(raw))
    rows = [r for r in csv.DictReader(l for l in open(COLLARD) if not l.startswith("#")) if r["prereg_row"] == "1"]
    h3 = res["isotopes"]["3H"]
    rel = []
    for r, m in zip(rows, h3["rows"]):
        assert abs(float(r["q2_fm2"]) - m["q2_fm2"]) < 1e-9
        fe = float(r["fch_h3"])
        rel.append((fe - abs(m["F_primary"])) / fe)
    out = {
        "basis": a.basis, "grids": GRIDS[a.basis], "run": res["run"],
        "3H": {"E_MeV": h3["E_m03"], "basis_size": h3["basis"], "r_point_p_fm": h3["r2_point_p_m03"] ** 0.5,
               "r_ch_slope_fm": h3["r_ch_slope"], "median_abs_rel": statistics.median(abs(x) for x in rel),
               "rel": rel},
        "3He_model_only": {"E_MeV": res["isotopes"]["3He"]["E_m03"],
                           "r_point_p_fm": res["isotopes"]["3He"]["r2_point_p_m03"] ** 0.5,
                           "note": "lockbox card: no residual formed"},
    }
    json.dump(out, open(a.out, "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "grids"}, indent=1))


if __name__ == "__main__":
    main()
