"""Score one lap-2 split. Filters on card, observable and all endpoints before decoding values."""

import argparse
import csv
from datetime import datetime, timezone
from hashlib import sha256
import json
import math
from pathlib import Path
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "nuclear/cards/data"
RESULTS = ROOT / "nuclear/theory/results"
sys.path.insert(0, str(ROOT / "nuclear/gap-loop"))
from holdout import side
from lockbox import lockbox

WHEEL = "d94ac8ef70d7bcdb48bde10669f38d89f5a87647edc2a326b2a49ec0d0b65f8b"
PAIRS = [(f"nuc-16-{n}", f"nuc-14-{n}") for n in (14, 16, 20)] + [("nuc-40-56", "nuc-38-56")]
READINGS = ("primary", "secant", "bounded")
MODELS = {"WS4+RBF": "ws4-rbf", "DZ28+RBF": "dz28-rbf", "UNEDF0": "massexplorer-unedf0",
          "BSkG3": "bskg3", "WS*-rch": "ws-rch"}
PROPS = {"B": ("binding_energy_per_nucleon", "keV"),
         "rE": ("charge_radius", "fm"), "S2p": ("s_2p", "keV")}


def factor(key, card):
    if key == "B":
        _, z, n = card.split("-")
        return (int(z) + int(n)) / 1000
    return .001 if key == "S2p" else 1.


def read_table(path, wanted, keys, *, measured=False):
    output = {}
    with path.open(newline="") as f:
        for row in csv.DictReader(f):
            card, prop = row["card_id"], (row["property"], row["unit"])
            if prop not in keys:
                continue
            key = keys[prop]
            if card not in wanted.get(key, ()) or (measured and row["label"] != "measured"):
                continue
            mult = factor(key, card)
            item = (key, card)
            if item in output:
                raise ValueError(f"Duplicate {item} in {path}")
            output[item] = {"value": float(row["value"])*mult, "source": row["source_id"],
                            "unc": float(row["unc"])*mult if row["unc"] else None}
    return output


def fb_shape(coefs, radius):
    """Moments of sum a_j j0(j*pi*r/R), zero outside R; analytic radial integrals."""
    moments = [0., 0., 0.]
    for j, a in enumerate(coefs, 1):
        k = j*math.pi
        boundary = (-1)**(j+1)/k
        integral = boundary
        for i, power in enumerate((1, 3, 5)):
            if power > 1:
                integral = boundary - power*(power-1)*integral/k**2
            moments[i] += a * integral/k
    norm, m2, m4 = moments
    return {"value": (m4/norm)**.25/(m2/norm)**.5, "integrated_charge": 4*math.pi*radius**3*norm,
            "cutoff_fm": radius, "coefficients_fm-3": coefs}


def read_shapes(wheel, ids):
    if sha256(wheel.read_bytes()).hexdigest() != WHEEL:
        raise ValueError("Not the frozen phasr 0.5.3 wheel")
    fits = {}
    with zipfile.ZipFile(wheel) as z, z.open("phasr/nuclei/data/params_FB.txt") as f:
        for line in f:
            tokens = line.split()
            if len(tokens) < 4 or not tokens[1].isdigit() or not tokens[2].isdigit():
                continue
            a, protons = int(tokens[1]), int(tokens[2])
            card = f"nuc-{protons}-{a-protons}"
            if card in ids:
                fit = fb_shape(list(map(float, tokens[3:-1])), float(tokens[-1]))
                fits.setdefault(card, []).append(fit)
    return {("R4_R2", c): {"value": fs[0]["value"], "unc": None, "fits": fs,
                            "source": "de Vries et al., ADNDT 36 (1987) 495; phasr 0.5.3 FB",
                            "alternative_range": [min(x["value"] for x in fs), max(x["value"] for x in fs)]}
            for c, fs in fits.items()}


def score(split, wheel, panel_keys):
    box = lockbox()
    digest = sha256(("\n".join(sorted(box))+"\n").encode()).hexdigest()
    all_ids = {c for pair in PAIRS for c in pair}
    if not digest.startswith("60332998bfeaf87b") or (all_ids | {"nuc-14-28"}) & box:
        raise ValueError("Split custody check failed")
    ids = {c for c in all_ids if side(c) == split}
    pairs = {p: d for p, d in PAIRS if
             ("holdout" if "holdout" in (side(p), side(d)) else "dev") == split}
    active = ids | pairs.keys() | set(pairs.values())
    shards = ["dev"] if split == "dev" else ["dev", "holdout"]
    predictions = {r: {} for r in READINGS}
    ok = {}
    hashes = {}
    for s in shards:
        for lane in ("cake", "tosh"):
            path = RESULTS / f"lap2-{s}-{lane}.json"
            data = path.read_bytes()
            hashes[path.name] = sha256(data).hexdigest()
            shard = json.loads(data)
            if shard["lockbox_digest"] != digest:
                raise ValueError("Solver used different split")
            for row in shard["rows"]:
                c, r = row["card"], row["reading"]
                if c in active:
                    if side(c) != s or (r, c) in ok:
                        raise ValueError(f"Bad prediction identity: {s}, {r}, {c}")
                    predictions[r][c] = row["runs"][-1]
                    ok[r, c] = row["ok"]
    if any(set(rows) != active for rows in predictions.values()):
        raise ValueError("Incomplete forecast")
    keys = {v: k for k, v in PROPS.items()}
    wanted = {"B": ids, "rE": ids, "S2p": pairs}
    truth = read_table(DATA/"measured/ame-nubase-radii.csv",
                       {k: v for k, v in wanted.items() if k in panel_keys}, keys, measured=True)
    if "R4_R2" in panel_keys:
        truth.update(read_shapes(wheel, ids))
    models = {}
    for name, filename in MODELS.items():
        table = read_table(DATA/f"models/{filename}.csv", {"B": active, "rE": ids, "R4": ids},
                           {**keys, ("charge_radius_r4", "fm"): "R4"})
        values = {k: item["value"] for k, item in table.items()}
        for c in ids:
            if ("R4", c) in values and ("rE", c) in values:
                values["R4_R2", c] = values["R4", c]/values["rE", c]
        for c, d in pairs.items():
            if ("B", c) in values and ("B", d) in values:
                values["S2p", c] = values["B", c]-values["B", d]
        models[name] = values
    panels = {}
    for key in panel_keys:
        rows = {}
        for (k, c), ref in sorted(truth.items()):
            if k != key:
                continue
            ends = [c, pairs[c]] if k == "S2p" else [c]
            values = {}
            for r, pred in predictions.items():
                values[r] = pred[c]["B"]-pred[ends[1]]["B"] if k == "S2p" else pred[c][k]
            values.update({r: data[k, c] for r, data in models.items() if (k, c) in data})
            rows[c] = {"reference": ref, "endpoints": ends, "values": values,
                       "residuals": {r: v-ref["value"] for r, v in values.items()},
                       "converged": {r: all(ok[r, endpoint] for endpoint in ends) for r in READINGS}}
        rms = {}
        if rows:
            for r in (*READINGS, *models):
                if all(r in row["residuals"] for row in rows.values()):
                    rms[r] = math.sqrt(sum(row["residuals"][r]**2 for row in rows.values())/len(rows))
        controls = {r: v for r, v in rms.items() if r in models}
        panels[key] = {"rows": rows, "rms": rms, "best_control": min(controls, key=controls.get) if controls else None,
                       "complete_numerics": bool(rows) and all(all(row["converged"].values()) for row in rows.values())}
    return {"split": split, "utc": datetime.now(timezone.utc).isoformat(), "lockbox_digest": digest,
            "prediction_sha256": hashes, "phasr_wheel_sha256": WHEEL, "panels": panels}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("split", choices=("dev", "holdout"))
    parser.add_argument("wheel", type=Path)
    args = parser.parse_args()
    path = RESULTS/f"lap2-{args.split}-score.json"
    # Reserve before joining. An existing receipt prevents a second holdout opening.
    with path.open("x") as f:
        if args.split == "dev":
            result = score("dev", args.wheel, ("B", "rE"))
        else:
            result = score("holdout", args.wheel, ("B", "rE", "S2p", "R4_R2"))
            result["dev_second_observables"] = score("dev", args.wheel, ("S2p", "R4_R2"))["panels"]
        json.dump(result, f, indent=2, allow_nan=False)
        f.write("\n")
