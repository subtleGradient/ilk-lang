#!/usr/bin/env python3
"""Apply the frozen A=3 magnetic-moment gate to the committed raw output."""
import argparse
import csv
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
CARDS = {"3H": "nuc-1-2", "3He": "nuc-2-1"}
LIVECHART = ROOT / "nuclear/cards/data/ensdf/moments.csv"
IA = {"3H": 2.569, "3He": -1.749}
GFMC_IA = {"3H": 2.556, "3He": -1.743}
TOLERANCE_MU_N = 0.050


def measured():
    with LIVECHART.open(newline="") as f:
        rows = {row["card_id"]: row for row in csv.DictReader(f)
                if row["card_id"] in CARDS.values() and row["level_idx"] == "0"
                and row["property"] == "magnetic_moment" and row["api_table"] == "levels"
                and row["unit"] == "mu_N" and row["ensdf_cutoff"] == "30-Jun-2015"}
    return {name: {"mu_N": float(rows[id_]["value"]), "unc_mu_N": float(rows[id_]["unc"]),
                   "card_id": id_, "ensdf_cutoff": rows[id_]["ensdf_cutoff"]}
            for name, id_ in CARDS.items()}


def mirror(moments):
    h, he = moments["3H"], moments["3He"]
    return {"isoscalar_mu_N": (h + he) / 2, "isovector_mu_N": (h - he) / 2}


def comparison(values, data):
    scores = {}
    for name, mu in values.items():
        delta = mu - IA[name]
        scores[name] = {"mu_mu_N": mu, "delta_IA_mu_N": delta,
                        "delta_experiment_mu_N": mu - data[name]["mu_N"],
                        "pass": abs(delta) <= TOLERANCE_MU_N}
    return {"pass": all(row["pass"] for row in scores.values()),
            "isotopes": scores, **mirror(values)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    raw = args.model.read_bytes()
    model = json.loads(raw)
    data = measured()
    results = {
        "model_sha256": hashlib.sha256(raw).hexdigest(),
        "tolerance_mu_N": TOLERANCE_MU_N,
        "IA_reference": {"source": "Pastore et al. 2013 Table III HH IA (AV18+UIX)",
                         "isotopes_mu_N": IA, **mirror(IA)},
        "secondary_IA": {"source": "Pastore et al. 2013 Table III GFMC IA (AV18+IL7)",
                         "isotopes_mu_N": GFMC_IA, "statistical_unc_each_mu_N": 0.001,
                         **mirror(GFMC_IA)},
        "measured": {"isotopes": data, **mirror({name: row["mu_N"] for name, row in data.items()})},
    }
    for source in ("M03", "M04"):
        results[source] = comparison({name: model[source]["isotopes"][name]["mu_mu_N"]
                                      for name in CARDS}, data)
    args.out.write_text(json.dumps(results, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
