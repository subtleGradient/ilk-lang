"""Build the dev-only liquid-drop fit, and load the frozen conventional controls."""

import argparse
import csv
from hashlib import sha256
import json
from pathlib import Path
import sys

import numpy as np

from anchor_forecast_occupations import ROSTER
from block_bond import LD_G4, ld_eval, ld_terms

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "nuclear/cards/data"
MEASURED = DATA / "measured/ame-nubase-radii.csv"
POST = DATA / "post2020/properties_long.csv"
MODELS = {
    "UNEDF0": DATA / "models/massexplorer-unedf0.csv",
    "SLy4": DATA / "models/massexplorer-sly4.csv",
}
FIT = ROOT / "nuclear/theory/results/anchor-forecast-ld-fit.json"
LD_FIXED = "LD_G4"
LD_REFIT = "LD_refit"
COEFFICIENTS = ("volume", "surface", "asymmetry", "coulomb", "pairing")
LOCKBOX_DIGEST = "60332998bfeaf87b"

sys.path.insert(0, str(ROOT / "nuclear/gap-loop"))
from holdout import side
from lockbox import lockbox


def csv_rows(path):
    with path.open(newline="") as file:
        yield from csv.DictReader(file)


def electron_correction(z):
    """Add to nuclear binding for comparison with atomic AME binding (MeV)."""
    return (14.4381 * z**2.39 + 1.55468e-6 * z**5.35 - z * 13.6057) / 1e6


def audit_splits():
    box = lockbox()  # IDs only; this split code does not use the measured values.
    digest = sha256(("\n".join(sorted(box)) + "\n").encode()).hexdigest()
    if len(box) != 726 or not digest.startswith(LOCKBOX_DIGEST):
        raise ValueError(f"Lockbox list changed: {len(box)} IDs, {digest}")
    for name, nucleus in ROSTER.items():
        split = "lockbox" if nucleus.id in box else side(nucleus.id)
        if split != nucleus.split:
            raise ValueError(f"{name}: expected {nucleus.split}, found {split}")
    return box, digest


def fit_liquid_drop():
    box, digest = audit_splits()
    excluded = {nucleus.id for nucleus in ROSTER.values()}
    fit_rows = {}
    for row in csv_rows(MEASURED):
        cid = row["card_id"]
        if cid in excluded or cid in box or side(cid) != "dev":
            continue
        if (row["property"], row["source_id"], row["label"], row["unit"]) != (
            "binding_energy_per_nucleon", "ame2020-mass", "measured", "keV"
        ):
            continue
        _, z, n = cid.split("-")
        z, n = int(z), int(n)
        if min(z, n) >= 8:
            if cid in fit_rows:
                raise ValueError(f"Duplicate AME fit row {cid}")
            fit_rows[cid] = (ld_terms(z + n, z), float(row["value"]) * (z + n) / 1000)
    ids = sorted(fit_rows)
    x, y = map(np.array, zip(*(fit_rows[cid] for cid in ids)))
    coefficients, _, rank, _ = np.linalg.lstsq(x, y, rcond=None)
    if rank != len(COEFFICIENTS):
        raise ValueError(f"Liquid-drop design has rank {rank}")
    return {
        "fixed_source": "Geant4 v11.2.0 G4NucleiProperties::BindingEnergy analytic fallback",
        "fit_source": "AME2020 non-lockbox dev, measured ground state, Z,N >= 8, all twelve IDs excluded",
        "fit_ids": ids,
        "excluded_forecast_ids": sorted(excluded),
        "lockbox_sha256": digest,
        "fit_rms_MeV": float(np.sqrt(np.mean((x @ coefficients - y)**2))),
        "coefficients_MeV": {
            LD_FIXED: LD_G4,
            LD_REFIT: dict(zip(COEFFICIENTS, coefficients.tolist())),
        },
    }


def published_models():
    names = {nucleus.id: name for name, nucleus in ROSTER.items()}
    properties = {
        ("nuclear_binding_energy", "keV"): "B_nuc_MeV",
        ("charge_radius", "fm"): "rE",
        ("neutron_skin", "fm"): "skin_int",
        ("rms_point_proton_radius", "fm"): "r_p_int",
        ("rms_point_neutron_radius", "fm"): "r_n_int",
    }
    out = {}
    for model, path in MODELS.items():
        out[model] = {}
        for row in csv_rows(path):
            name = names.get(row["card_id"])
            prop = properties.get((row["property"], row["unit"]))
            if name is None or prop is None:
                continue
            values = out[model].setdefault(name, {})
            if prop in values:
                raise ValueError(f"Duplicate {model} {name} {prop}")
            value = float(row["value"])
            values[prop] = value / 1000 if prop == "B_nuc_MeV" else value
        for name, values in out[model].items():
            if "B_nuc_MeV" in values:
                values["B_AME_MeV"] = values["B_nuc_MeV"] + electron_correction(ROSTER[name].z)
    return out


def controls():
    fit = json.loads(FIT.read_text())
    out = published_models()
    for model, coefficients in fit["coefficients_MeV"].items():
        c = [coefficients[k] for k in COEFFICIENTS]
        out[model] = {}
        for name, nucleus in ROSTER.items():
            binding = ld_eval(c, nucleus.a, nucleus.z)
            out[model][name] = {
                "B_AME_MeV": binding,
                "B_nuc_MeV": binding - electron_correction(nucleus.z),
            }
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fit", type=Path, required=True)
    args = parser.parse_args()
    with args.fit.open("x") as file:
        json.dump(fit_liquid_drop(), file, indent=2, allow_nan=False)
        file.write("\n")
