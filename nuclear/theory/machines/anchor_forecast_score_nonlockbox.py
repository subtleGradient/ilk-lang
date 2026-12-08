"""Lap-end score with the measured lockbox sealed; reuse the frozen panel rules."""

import argparse
import json
import math
from pathlib import Path
from zipfile import ZipFile

from anchor_forecast import dump, sha, utc, verify_freeze
from anchor_forecast_controls import LD_FIXED, LD_REFIT, MEASURED, audit_splits, controls, csv_rows
from anchor_forecast_occupations import NEUTRON_PAIRS, ROSTER
from anchor_forecast_score import (
    COVARIANCE, GAIN, LOCAL, MASS, RADII, SKINS, U_KEV, committed_prediction,
    comparator_diffs, comparator_points, datum, ordering, panel, point,
    residual, strict_split, verdict,
)

SEALED = "SEALED — pending next permitted lockbox opening"
# Public AME convention constants, not joined card measurements (nuclear/data/README.md).
DELTA_H_KEV = 7288.971064
DELTA_N_KEV = 8071.31806
DELTA_N_SIGMA_KEV = 0.00044


def ca_gain_sigma(binding):
    keys = sorted(10000 * ROSTER[name].a + 10 * ROSTER[name].z for name in ("48Ca", "40Ca"))
    light, heavy = keys
    wanted = {(light, light), (heavy, heavy), (light, heavy)}
    matrix = {}
    with ZipFile(COVARIANCE) as archive, archive.open("covariance.mas20") as file:
        for line in file:
            fields = line.split()
            if len(fields) == 3 and all(token.isdigit() for token in fields[:2]):
                pair = tuple(sorted(map(int, fields[:2])))
                if pair in wanted:
                    matrix[pair] = float(fields[2])
    if matrix.keys() == wanted:
        variance = matrix[light, light] + matrix[heavy, heavy] - 2 * matrix[light, heavy]
        endpoint_sigma = math.sqrt(variance) * U_KEV * 1e-12
        method = "AME2020 endpoint covariance; neutron cross-covariance bounded by adding published sigma"
    else:
        endpoint_sigma = binding["48Ca"]["sigma"] + binding["40Ca"]["sigma"]
        method = "upper bound; no available AME2020 Ca endpoint covariance"
    return endpoint_sigma / 8 + DELTA_N_SIGMA_KEV / 1000, method


def open_truth(box):
    by_id = {n.id: name for name, n in ROSTER.items() if n.id not in box}
    picks = {
        ("ame2020-mass", "mass_excess", "keV"): set(MASS) | {"40Ca", "206Pb"},
        ("ame2020-rct1", "s_2n", "keV"): {"208Pb"},
        ("radii-angeli-marinova-2013", "charge_radius", "fm"): set(RADII) | {"40Ca"},
    }
    found = {}
    for row in csv_rows(MEASURED):
        name = by_id.get(row["card_id"])
        if name is None:
            continue
        selector = row["source_id"], row["property"], row["unit"]
        if name not in picks.get(selector, ()) or row["label"] != "measured":
            continue
        key = name, row["property"]
        if key in found:
            raise ValueError(f"Duplicate measured reference {key}")
        found[key] = datum(float(row["value"]), float(row["unc"]), row["unit"], row["source_id"],
                           card_id=row["card_id"], raw=row["raw"])
    for (_, prop, _), names in picks.items():
        for name in names.intersection(by_id.values()):
            if (name, prop) not in found:
                raise ValueError(f"Missing non-lockbox reference: {name} {prop}")
    binding, radii = {}, {}
    for name, n in ROSTER.items():
        if (name, "mass_excess") in found:
            me = found[name, "mass_excess"]
            value = (n.z * DELTA_H_KEV + n.n * DELTA_N_KEV - me["value"]) / 1000
            binding[name] = datum(value, me["sigma"] / 1000, "MeV", me["source"], atomic_mass_excess=me,
                                  sigma_kind="AME2020 mass-excess uncertainty")
        if (name, "charge_radius") in found:
            radii[name] = found[name, "charge_radius"]
    pb = found["208Pb", "s_2n"]
    ca_sigma, ca_method = ca_gain_sigma(binding)
    neutron = {
        "208Pb S2n": datum(pb["value"] / 1000, pb["sigma"] / 1000, "MeV", pb["source"], rct1=pb),
        "Ca mean gain": datum((binding["48Ca"]["value"] - binding["40Ca"]["value"]) / 8,
                              ca_sigma, "MeV/neutron", "AME2020 mass excess differences", sigma_kind=ca_method),
    }
    return {
        "binding": binding, "radii": radii, "neutron": neutron,
        "ca_shift": datum(0.001, math.hypot(0.003, 0.010), "fm²", "arXiv:1602.07906v1",
                         sigma_stat=0.003, sigma_sys=0.010),
        "skins": {
            "48Ca": datum(0.121, math.hypot(0.026, 0.024), "fm", "CREX arXiv:2205.11593v2",
                          sigma_exp=0.026, sigma_model=0.024),
            "208Pb": datum(0.283, 0.071, "fm", "combined PREX arXiv:2102.10767v2"),
        },
    }


def score_reading(forecast, truth, models):
    endpoints, contrasts = forecast["endpoints"], forecast["contrasts"]
    order = ordering(forecast["ordering"])

    def point_rows(names, key, references):
        return {name: residual(point(endpoints[name], key), references[name], (name,),
                               comparator_points(models, name, key))
                for name in names if name in references}

    def partial(rows, registered, *, limits=None, positive=False):
        sealed = {
            name: {"status": SEALED, "endpoints": list(names), "split": "lockbox"}
            for name, names in registered.items() if name not in rows
        }
        if not sealed or any(strict_split(row["endpoints"]) != "lockbox" for row in sealed.values()):
            raise ValueError("Unexpected incomplete panel roster")
        row_limits = None if limits is None else dict.fromkeys(rows, limits)
        diagnostic = panel(rows, models, row_limits=row_limits, positive=positive)
        diagnostic.pop("verdict")
        diagnostic.pop("interval_verdict_before_convergence_gate")
        diagnostic["open_row_cuts"] = diagnostic.pop("cuts")
        return {
            "verdict": "incomplete", "status": SEALED,
            "reason": "Full preregistered denominator needs the sealed measurements. Open-row RMS is descriptive.",
            "sealed_rows": sealed, "open_diagnostics": diagnostic,
        }

    mass_rows = point_rows(MASS, "B_AME_MeV", truth["binding"])
    radius_rows = point_rows(RADII, "rE", truth["radii"])
    skin_rows = point_rows(SKINS, "skin_int", truth["skins"])
    for row in skin_rows.values():
        sigma = row["truth"]["sigma"]
        row["pull"] = row["residual"] / sigma
        row["pull_range"] = [x / sigma for x in row["residual_range"]]
    neutron_rows = {
        name: residual(contrasts[name], truth["neutron"][name], (heavy, light),
                       comparator_diffs(models, heavy, light, "B_AME_MeV", count))
        for name, (heavy, light, count) in NEUTRON_PAIRS.items() if name in truth["neutron"]
    }
    ca = residual(contrasts["Ca shift"], truth["ca_shift"], ("48Ca", "40Ca"),
                  comparator_diffs(models, "48Ca", "40Ca", "rE", square=True))
    pb_ca = residual(contrasts["Pb-Ca skin"], datum(0.162, None, "fm", "PREX minus CREX central values"),
                     ("208Pb", "48Ca"), comparator_diffs(models, "208Pb", "48Ca", "skin_int"))
    panels = {
        "absolute_binding": partial(mass_rows, {n: (n,) for n in MASS}),
        "absolute_charge_radius": partial(radius_rows, {n: (n,) for n in RADII}, limits=0.08),
        "local_neutron_addition": partial({k: neutron_rows[k] for k in LOCAL if k in neutron_rows},
                                          {k: NEUTRON_PAIRS[k][:2] for k in LOCAL}, limits=2, positive=True),
        "mean_neutron_gain": partial({k: neutron_rows[k] for k in GAIN if k in neutron_rows},
                                      {k: NEUTRON_PAIRS[k][:2] for k in GAIN}, limits=1),
        "ca_shift": panel({"Ca shift": ca}, models, row_limits={"Ca shift": 0.05}),
        "skin_compatibility": panel(skin_rows, models, row_limits={k: row["truth"]["sigma"]
                                                               for k, row in skin_rows.items()}),
    }
    for scored in panels.values():
        rows = scored.get("open_diagnostics", scored)["rows"]
        for row in rows.values():
            row["mass_ordering_credit"] = verdict([order[n]["verdict"] for n in row["endpoints"]])
    return {
        "mass_ordering": {"verdict": verdict([v["verdict"] for v in order.values()]), "rows": order},
        "panels": panels, "Pb_minus_Ca_skin": pb_ca,
        "useful_neutron_panels_with_ordering": "incomplete", "promotion_criteria": "incomplete",
    }


def score(prediction_path, output):
    if output.exists():
        raise ValueError(f"Lap-end score already exists: {output}")
    revision = committed_prediction(prediction_path)
    prediction = json.loads(prediction_path.read_text())
    if prediction["minimizations"] != 288 or prediction["prereg_manifest_sha256"] != verify_freeze(full=True):
        raise ValueError("Prediction is incomplete or belongs to another preregistration")
    box, digest = audit_splits()
    open_ids = {name for name, n in ROSTER.items() if n.id not in box}
    truth = open_truth(box)
    # Model-only controls do not open measured cards. Retain only the open subset here.
    models = {model: {n: values for n, values in table.items() if n in open_ids}
              for model, table in controls().items()}
    readings = {name: score_reading(forecast, truth, models) for name, forecast in prediction["readings"].items()}
    dump(output, {
        "scored_utc": utc(), "prediction_commit": revision, "prediction_sha256": sha(prediction_path),
        "prereg_manifest_sha256": prediction["prereg_manifest_sha256"],
        "nonlockbox_adapter_sha256": sha(Path(__file__)), "sealed_status": SEALED,
        "custody": {
            "lockbox_opened": False, "lockbox_size": len(box), "lockbox_sha256": digest,
            "lockbox_forecast_only": [name for name, n in ROSTER.items() if n.id in box],
            "holdout_measured_join": ["90Zr", "208Pb", "40Ca"],
            "holdout_forecast_only": ["78Ni"],
            "reserved_dev_measured_join": ["48Ca", "132Sn", "146Gd", "206Pb"],
        },
        "control_provenance": {
            "UNEDF0": "BMEX e13ecb2, even-even; Ca/Pb calibration overlap (arXiv:1005.5145v1)",
            "SLy4": "BMEX e13ecb2, even-even; reported alongside the frozen decision controls",
            LD_FIXED: "Geant4 v11.2.0 analytic fallback; AME binding convention",
            LD_REFIT: "Unweighted five-coefficient dev fit; no reserved IDs",
        },
        "truth": truth, "controls": models, "readings": readings,
        "chart_wide_follow_up": "no; resolved by the 40Ca bound in the frozen decision",
    })


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prediction", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    score(args.prediction, args.output)
