"""Build fixed Geant4 and legacy block-bond liquid-drop refit columns."""
import json
import sys

import numpy as np

from common import HERE, NUCLEAR, read_csv, write_csv

sys.path.insert(0, str(NUCLEAR / "theory/machines"))
from block_bond import LD_G4, U_KEV, fold_of, ld_terms

G4_SOURCE = "Geant4-11.2.0-analytic"
REFIT_SOURCE = "block-bond-AME2020-refit"


def main():
    atlas = list(read_csv(NUCLEAR / "atlas/ground-states.csv"))
    mass = {(int(r["Z"]), int(r["A"])): r for r in atlas}
    hydrogen = float(mass[1, 1]["atomic_mass_micro_u"])
    neutron = float(mass[0, 1]["atomic_mass_micro_u"])
    keys = sorted((z, a - z) for z, a in mass if 0 < z < a)
    design = np.array([ld_terms(z + n, z) for z, n in keys])
    binding, ref_unc, mass_kind = [], [], []
    for z, n in keys:
        row = mass[z, z + n]
        mass_kind.append(row["mass_kind"])
        value = row["atomic_mass_micro_u"]
        unc = row["mass_unc_micro_u"]
        measured = row["mass_kind"] == "evaluated_non_extrapolated" and value and "#" not in value
        binding.append(
            (z * hydrogen + n * neutron - float(value)) * U_KEV * 1e-9 if measured else np.nan
        )
        ref_unc.append(float(unc) * U_KEV * 1e-9 if measured and unc else None)
    binding = np.array(binding)
    folds = np.array([fold_of(f"nuc-{z}-{n}") for z, n in keys])
    measured = np.isfinite(binding)
    light = np.array([z + n <= 40 for z, n in keys])
    masks = {"all": measured, "H0": measured & (folds == 1), "H1": measured & (folds == 0),
             "R": measured & light}
    names = ("volume", "surface", "asymmetry", "coulomb", "pairing")
    fixed = np.array([LD_G4[name] for name in names])
    fits = {key: np.linalg.lstsq(design[mask], binding[mask], rcond=None)[0]
            for key, mask in masks.items()}
    # Five-term sum, independent of BLAS threading.
    predictions = {key: (design * coefficients).sum(axis=1)
                   for key, coefficients in {"fixed": fixed, **fits}.items()}
    cross_fit = np.where(folds == 0, predictions["H0"], predictions["H1"])

    def rms(prediction, mask):
        return round(float(np.sqrt(np.mean((prediction[mask] - binding[mask]) ** 2))), 8)

    metrics = {
        "coefficient_order": names,
        "fixed_source": G4_SOURCE,
        "refit_source": REFIT_SOURCE,
        "fixed_coefficients_MeV": fixed.tolist(),
        "refit_coefficients_MeV": {key: coef.round(10).tolist() for key, coef in fits.items()},
        "training_counts": {key: int(mask.sum()) for key, mask in masks.items()},
        "rms_MeV": {
            "all_measured_fixed": rms(predictions["fixed"], measured),
            "all_measured_refit_H_oof": rms(cross_fit, measured),
            "all_measured_refit_in_sample": rms(predictions["all"], measured),
            "A_le_40_refit_R_in_sample": rms(predictions["R"], measured & light),
            "A_gt_40_fixed": rms(predictions["fixed"], measured & ~light),
            "A_gt_40_refit_R_oos": rms(predictions["R"], measured & ~light),
        },
    }
    (HERE / "liquid_drop_fits.json").write_text(json.dumps(metrics, indent=2) + "\n")

    def rows():
        for i, (z, n) in enumerate(keys):
            unbound_mass_excess = (z * (hydrogen - 1e6) + n * (neutron - 1e6)) * U_KEV * 1e-9
            g4, full, split_h, split_r = (
                predictions["fixed"][i], predictions["all"][i], cross_fit[i], predictions["R"][i]
            )
            yield (
                f"nuc-{z}-{n}", z, n, z + n, mass_kind[i],
                f"{binding[i]:.8f}" if measured[i] else "",
                f"{ref_unc[i]:.8g}" if ref_unc[i] is not None else "",
                f"{g4:.6f}", f"{unbound_mass_excess - g4:.6f}", G4_SOURCE,
                f"{full:.6f}", f"{unbound_mass_excess - full:.6f}",
                f"{split_h:.6f}" if measured[i] else "",
                f"{unbound_mass_excess - split_h:.6f}" if measured[i] else "",
                f"{split_r:.6f}", f"{unbound_mass_excess - split_r:.6f}",
                REFIT_SOURCE, int(folds[i]),
            )

    write_csv(
        HERE / "liquid_drop.csv",
        "card_id Z N A mass_kind ame_binding_MeV ame_atomic_mass_unc_in_binding_MeV "
        "fixed_binding_MeV fixed_atomic_mass_excess_MeV fixed_source refit_all_binding_MeV "
        "refit_all_atomic_mass_excess_MeV refit_H_oof_binding_MeV refit_H_oof_atomic_mass_excess_MeV "
        "refit_R_binding_MeV refit_R_atomic_mass_excess_MeV refit_source fold_H",
        rows(),
    )


if __name__ == "__main__":
    main()
