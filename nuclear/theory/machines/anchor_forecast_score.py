"""Open and score a committed heavy-anchor forecast against the frozen references."""

import argparse
import json
import math
from pathlib import Path
import subprocess
from zipfile import ZipFile

from alpha_bond import U_KEV
from anchor_forecast import ROOT, dump, sha, utc, verify_freeze
from anchor_forecast_controls import LD_FIXED, LD_REFIT, MEASURED, POST, audit_splits, controls, csv_rows
from anchor_forecast_occupations import NEUTRON_PAIRS, ROSTER

MASS = ("48Ca", "68Ni", "90Zr", "100Sn", "132Sn", "146Gd", "208Pb")
RADII = ("48Ca", "68Ni", "90Zr", "132Sn", "146Gd", "208Pb")
LOCAL = ("68Ni S2n", "208Pb S2n")
GAIN = ("Ca mean gain", "Sn mean gain")
SKINS = ("48Ca", "208Pb")
SPLIT_RANK = ("dev", "holdout", "lockbox")
COVARIANCE = ROOT / "nuclear/cards/build/raw/covariance.mas20.zip"


def datum(value, sigma, unit, source, **extra):
    return {"value": value, "sigma": sigma, "unit": unit, "source": source, **extra}


def gain_covariances():
    weights_by_gain = {}
    for name in GAIN:
        heavy, light, count = NEUTRON_PAIRS[name]
        nuclide_keys = [10000 * ROSTER[n].a + 10 * ROSTER[n].z for n in (heavy, light)]
        weights_by_gain[name] = dict(zip([*nuclide_keys, 10000], [-1 / count, 1 / count, 1]))
    wanted = {tuple(sorted((i, j))) for weights in weights_by_gain.values() for i in weights for j in weights}
    matrix = {}
    with ZipFile(COVARIANCE) as archive, archive.open("covariance.mas20") as file:
        for line in file:
            fields = line.split()
            if len(fields) != 3 or not all(token.isdigit() for token in fields[:2]):
                continue
            key = tuple(sorted(map(int, fields[:2])))
            if key in wanted:
                matrix[key] = float(fields[2])
    out = {}
    for name, weights in weights_by_gain.items():
        pairs = [(tuple(sorted((i, j))), a * b) for i, a in weights.items() for j, b in weights.items()]
        if all(key in matrix for key, _ in pairs):
            variance = math.fsum(matrix[key] * weight for key, weight in pairs)
            out[name] = {
                "sigma_MeV_per_neutron": math.sqrt(variance) * U_KEV * 1e-12,
                "covariance_nano_u_squared": {f"{i},{j}": matrix[i, j] for i, j in sorted({k for k, _ in pairs})},
            }
    return out


def measured_truth():
    by_id = {nuc.id: name for name, nuc in ROSTER.items()}
    by_id.update({"nuc-0-1": "n", "nuc-1-0": "1H"})
    picks = {
        ("ame2020-mass", "mass_excess", "keV"): set(MASS) | {"40Ca", "66Ni", "206Pb", "n", "1H"},
        ("ame2020-rct1", "s_2n", "keV"): {"68Ni", "208Pb"},
        ("radii-angeli-marinova-2013", "charge_radius", "fm"): set(RADII) - {"68Ni"} | {"40Ca"},
        ("post2020:arXiv:2112.03382", "charge_radius", "fm"): {"68Ni"},
    }
    found = {}
    for file in (MEASURED, POST):
        for row in csv_rows(file):
            name = by_id.get(row["card_id"])
            selector = (row["source_id"], row["property"], row["unit"])
            if name not in picks.get(selector, ()) or row["label"] != "measured":
                continue
            key = name, row["property"]
            if key in found:
                raise ValueError(f"Duplicate measured reference {key}")
            found[key] = datum(float(row["value"]), float(row["unc"]), row["unit"], row["source_id"],
                               card_id=row["card_id"], raw=row["raw"])
    for (source, prop, _), names in picks.items():
        for name in names:
            if (name, prop) not in found:
                raise ValueError(f"Missing measured reference: {name} {source} {prop}")
    neutron = found["n", "mass_excess"]
    hydrogen = found["1H", "mass_excess"]
    binding, radii = {}, {}
    for name, nuclide in ROSTER.items():
        if (name, "mass_excess") in found:
            me = found[name, "mass_excess"]
            value = (nuclide.z * hydrogen["value"] + nuclide.n * neutron["value"] - me["value"]) / 1000
            binding[name] = datum(value, me["sigma"] / 1000, "MeV", me["source"], atomic_mass_excess=me,
                                  sigma_kind="AME mass-excess sigma; no reference-mass covariance")
        if (name, "charge_radius") in found:
            radii[name] = found[name, "charge_radius"]
    neutron_truth = {}
    covariance = gain_covariances()
    for label, (heavy, light, divisor) in NEUTRON_PAIRS.items():
        bh, bl = binding[heavy], binding[light]
        if label in LOCAL:
            ref = found[heavy, "s_2n"]
            neutron_truth[label] = datum(ref["value"] / 1000, ref["sigma"] / 1000, "MeV", ref["source"], rct1=ref)
        else:
            cov = covariance.get(label)
            bound = (bh["sigma"] + bl["sigma"]) / divisor + neutron["sigma"] / 1000
            sigma = cov["sigma_MeV_per_neutron"] if cov else bound
            neutron_truth[label] = datum((bh["value"] - bl["value"]) / divisor, sigma, "MeV/neutron",
                                        "AME2020 mass excess differences",
                                        sigma_kind=("AME2020 primary-nuclide covariance" if cov
                                                    else "upper bound; endpoint covariance unavailable"),
                                        covariance=cov)
    return {
        "binding": binding, "radii": radii, "neutron": neutron_truth,
        "hydrogen_mass_excess": hydrogen, "neutron_mass_excess": neutron,
        "ca_shift": datum(0.001, math.hypot(0.003, 0.010), "fm²", "arXiv:1602.07906v1",
                         sigma_stat=0.003, sigma_sys=0.010),
        "skins": {
            "48Ca": datum(0.121, math.hypot(0.026, 0.024), "fm", "CREX arXiv:2205.11593v2",
                          sigma_exp=0.026, sigma_model=0.024),
            "208Pb": datum(0.283, 0.071, "fm", "combined PREX arXiv:2102.10767v2"),
        },
    }


def cut(bounds, limit, *, positive=False):
    lo, hi = bounds
    if positive:
        return "pass" if lo > limit else "fail" if hi <= limit else "unresolved"
    return "pass" if hi <= limit else "fail" if lo > limit else "unresolved"


def verdict(statuses):
    if "fail" in statuses:
        return "fail"
    if any(status != "pass" for status in statuses):
        return "unresolved"
    return "pass"


def strict_split(endpoints):
    return max((ROSTER[name].split for name in endpoints), key=SPLIT_RANK.index)


def residual(pred, truth, endpoints, control):
    lo, hi = (v - truth["value"] for v in pred["range"])
    return {
        "endpoints": list(endpoints), "split": strict_split(endpoints), "truth": truth,
        "prediction": pred["value"], "prediction_range": pred["range"],
        "numerically_converged": pred["endpoints_converged"] and pred.get("spread_ok", True),
        "residual": pred["value"] - truth["value"], "residual_range": [lo, hi],
        "controls": {key: {"prediction": value, "residual": value - truth["value"]}
                     for key, value in control.items()},
    }


def point(endpoint, key):
    return {"value": endpoint["fine"][key], "range": endpoint["ranges"][key],
            "endpoints_converged": endpoint["converged"]}


def absolute_range(bounds):
    lo, hi = bounds
    return [0.0 if lo <= 0 <= hi else min(abs(lo), abs(hi)), max(abs(lo), abs(hi))]


def rms(numbers):
    return math.sqrt(math.fsum(x * x for x in numbers) / len(numbers))


def rms_stats(rows, names):
    lows, highs = zip(*(absolute_range(rows[name]["residual_range"]) for name in names))
    return {
        "row_ids": list(names), "rms": rms([rows[name]["residual"] for name in names]),
        "rms_range": [rms(lows), rms(highs)],
        "max_abs_error": max(abs(rows[name]["residual"]) for name in names),
        "max_abs_error_range": [max(lows), max(highs)],
    }


def summary(rows, names, comparators):
    out = rms_stats(rows, names)
    out["controls"] = {}
    for comp in comparators:
        subset = [name for name in names if comp in rows[name]["controls"]]
        if subset:
            out["controls"][comp] = {
                **rms_stats(rows, subset),
                "control_rms": rms([rows[name]["controls"][comp]["residual"] for name in subset]),
                "same_full_roster": len(subset) == len(names),
            }
    return out


def panel(rows, comparators, *, rms_limit=None, row_limits=None, positive=False, required=()):
    all_rows = list(rows)
    overall = summary(rows, all_rows, comparators)
    rules = {}
    if rms_limit is not None:
        rules["RMS threshold"] = cut(overall["rms_range"], rms_limit)
    if row_limits is not None:
        for name, limit in row_limits.items():
            rules[f"{name}: absolute error"] = cut(absolute_range(rows[name]["residual_range"]), limit)
    if positive:
        for name, row in rows.items():
            rules[f"{name}: positive"] = cut(row["prediction_range"], 0, positive=True)
    for model in required:
        stats = overall["controls"].get(model)
        rules[f"RMS ≤ {model}"] = (cut(overall["rms_range"], stats["control_rms"])
                                 if stats and stats["same_full_roster"] else "unresolved")
    all_converged = all(row["numerically_converged"] for row in rows.values())
    return {
        "verdict": verdict(list(rules.values())) if all_converged else "unresolved",
        "interval_verdict_before_convergence_gate": verdict(list(rules.values())),
        "numerically_converged": all_converged, "cuts": rules, "rows": rows, **overall,
        "split_scores": {
            split: summary(rows, subset, comparators)
            for split in SPLIT_RANK if (subset := [name for name in all_rows if rows[name]["split"] == split])
        },
    }


def comparator_points(models, name, key):
    return {model: obs[name][key] for model, obs in models.items() if key in obs.get(name, {})}


def comparator_diffs(models, heavy, light, key, divisor=1, *, square=False):
    v_h = comparator_points(models, heavy, key)
    v_l = comparator_points(models, light, key)
    power = 2 if square else 1
    return {model: (value**power - v_l[model]**power) / divisor for model, value in v_h.items() if model in v_l}


def ordering(forecast):
    out = {}
    for name, margins in forecast.items():
        tests = {}
        for opponent, margin in margins.items():
            cut_status = cut(margin["range"], 0, positive=True)
            tests[opponent] = {
                **margin, "interval_cut": cut_status,
                "verdict": cut_status if margin["endpoints_converged"] and margin.get("spread_ok", True) else "unresolved",
            }
        out[name] = {"margins": tests, "verdict": verdict([test["verdict"] for test in tests.values()])}
    return out


def score_reading(forecast, truth, models):
    endpoints, contrasts = forecast["endpoints"], forecast["contrasts"]
    order = ordering(forecast["ordering"])

    def point_rows(names, key, references):
        return {name: residual(point(endpoints[name], key), references[name], (name,),
                               comparator_points(models, name, key)) for name in names}

    mass_rows = point_rows(MASS, "B_AME_MeV", truth["binding"])
    radius_rows = point_rows(RADII, "rE", truth["radii"])
    skin_rows = point_rows(SKINS, "skin_int", truth["skins"])
    for row in skin_rows.values():
        sigma = row["truth"]["sigma"]
        row["pull"] = row["residual"] / sigma
        row["pull_range"] = [x / sigma for x in row["residual_range"]]
    neutron_rows = {}
    for name, (heavy, light, divisor) in NEUTRON_PAIRS.items():
        neutron_rows[name] = residual(contrasts[name], truth["neutron"][name], (heavy, light),
                                      comparator_diffs(models, heavy, light, "B_AME_MeV", divisor))
    ca_row = residual(contrasts["Ca shift"], truth["ca_shift"], ("48Ca", "40Ca"),
                      comparator_diffs(models, "48Ca", "40Ca", "rE", square=True))
    skin_contrast = residual(contrasts["Pb-Ca skin"], datum(0.162, None, "fm", "PREX minus CREX central values"),
                             ("208Pb", "48Ca"), comparator_diffs(models, "208Pb", "48Ca", "skin_int"))
    panels = {
        "absolute_binding": panel(mass_rows, models, rms_limit=5, required=(LD_FIXED, LD_REFIT)),
        "absolute_charge_radius": panel(radius_rows, models, rms_limit=0.04,
                                        row_limits=dict.fromkeys(RADII, 0.08)),
        "local_neutron_addition": panel({k: neutron_rows[k] for k in LOCAL}, models,
                                        row_limits=dict.fromkeys(LOCAL, 2), positive=True,
                                        required=(LD_FIXED, LD_REFIT, "UNEDF0")),
        "mean_neutron_gain": panel({k: neutron_rows[k] for k in GAIN}, models,
                                    row_limits=dict.fromkeys(GAIN, 1), required=(LD_FIXED, LD_REFIT, "UNEDF0")),
        "ca_shift": panel({"Ca shift": ca_row}, models, row_limits={"Ca shift": 0.05}),
        "skin_compatibility": panel(skin_rows, models, row_limits={k: row["truth"]["sigma"]
                                                               for k, row in skin_rows.items()}),
    }
    for pnl in panels.values():
        for row in pnl["rows"].values():
            row["mass_ordering_credit"] = verdict([order[n]["verdict"] for n in row["endpoints"]])
    order_status = verdict([v["verdict"] for v in order.values()])
    neutron_endpoints = {name for pair in NEUTRON_PAIRS.values() for name in pair[:2]}
    neutron_useful = verdict([panels[k]["verdict"] for k in ("local_neutron_addition", "mean_neutron_gain")]
                             + [order[name]["verdict"] for name in neutron_endpoints])
    promotion_extra = {}
    for name in ("absolute_binding", "absolute_charge_radius"):
        pnl = panels[name]
        cmp = pnl["controls"].get("UNEDF0")
        promotion_extra[name] = (cut(pnl["rms_range"], cmp["control_rms"])
                                 if cmp and cmp["same_full_roster"] and pnl["numerically_converged"] else "unresolved")
    return {
        "mass_ordering": {"verdict": order_status, "rows": order},
        "panels": panels, "Pb_minus_Ca_skin": skin_contrast,
        "useful_neutron_panels_with_ordering": neutron_useful,
        "promotion_UNEDF0_cuts": promotion_extra,
        "promotion_criteria": verdict([order_status] + list(promotion_extra.values())
                                      + [p["verdict"] for p in panels.values()]),
    }


def committed_prediction(path):
    relative = path.resolve().relative_to(ROOT)
    revision = subprocess.check_output(["git", "log", "-1", "--format=%H", "--", str(relative)],
                                       cwd=ROOT, text=True).strip()
    if not revision:
        raise ValueError("Commit the truth-free predictions before scoring")
    committed = subprocess.check_output(["git", "show", f"{revision}:{relative}"], cwd=ROOT)
    if committed != path.read_bytes():
        raise ValueError("Working prediction does not match its committed bytes")
    return revision


def score(prediction_path, output, opening):
    if output.exists():
        raise ValueError(f"Score already exists: {output}")
    revision = committed_prediction(prediction_path)
    prediction = json.loads(prediction_path.read_text())
    if prediction["minimizations"] != 288 or prediction["prereg_manifest_sha256"] != verify_freeze(full=True):
        raise ValueError("Prediction is incomplete or belongs to another preregistration")
    box, digest = audit_splits()
    truth = measured_truth()
    models = controls()
    results = {reading: score_reading(data, truth, models) for reading, data in prediction["readings"].items()}
    dump(output, {
        "scored_utc": utc(), "prediction_commit": revision, "prediction_sha256": sha(prediction_path),
        "prereg_manifest_sha256": prediction["prereg_manifest_sha256"],
        "custody": {
            "authorized_opening": opening, "lockbox_size": len(box), "lockbox_sha256": digest,
            "lockbox_measured_join": ["68Ni", "66Ni", "100Sn"],
            "lockbox_ordering_only": ["56Ni"],
            "holdout_measured_join": ["90Zr", "208Pb", "40Ca"],
            "holdout_forecast_only": ["78Ni"],
            "reserved_dev_measured_join": ["48Ca", "132Sn", "146Gd", "206Pb"],
            "nonblind": "All are evaluated public measurements; 40Ca and 56Ni are exposed calculator cores.",
        },
        "control_provenance": {
            "UNEDF0": "BMEX e13ecb2, even-even; Ca/Pb calibration overlap (arXiv:1005.5145v1)",
            "SLy4": "BMEX e13ecb2, even-even; reported alongside, not a frozen decision control",
            LD_FIXED: "Geant4 v11.2.0 analytic fallback; AME binding convention",
            LD_REFIT: "Unweighted five-coefficient fit with all reserved IDs and both test splits excluded",
        },
        "truth": truth, "controls": models, "readings": results,
        "chart_wide_follow_up": "no; primary only, no variant promotion",
    })


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prediction", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--open-lockbox", required=True, metavar="AUTHORIZATION")
    args = parser.parse_args()
    score(args.prediction, args.output, args.open_lockbox)
