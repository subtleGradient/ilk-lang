"""Score a committed, pooled M05 forecast against the repository's frozen card tables."""

import argparse
import csv
import hashlib
import json
import math
import subprocess
import sys
from pathlib import Path

from m05final_checks import LD_G4, ld_binding
from m05final_common import ROOT
from alpha_shape_gen_pool import RULE_COMMITS


BASE = Path(ROOT)
DATA = BASE / "nuclear/cards/data"
sys.path.insert(0, str(BASE / "nuclear/gap-loop"))
from holdout import side
from lockbox import lockbox


def committed_forecast(prereg, run):
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=BASE, text=True)

    pre = git("rev-parse", "--verify", f"{prereg}^{{commit}}").strip()
    forecast = git("rev-parse", "--verify", f"{run}^{{commit}}").strip()
    if pre == forecast:
        raise ValueError("the preregistration must precede the forecast")
    git("merge-base", "--is-ancestor", pre, forecast)
    git("cat-file", "-e", f"{pre}:nuclear/theory/results/alpha-shape-gen-prereg.md")
    panel = json.loads(git("show", f"{pre}:nuclear/theory/results/alpha-shape-gen-panel.json"))["counts"]
    path = "nuclear/theory/results/alpha-shape-gen-forecast.json"
    if subprocess.run(["git", "cat-file", "-e", f"{pre}:{path}"], cwd=BASE,
                      stderr=subprocess.DEVNULL).returncode == 0:
        raise ValueError("forecast already existed at preregistration")
    return json.loads(git("show", f"{forecast}:{path}")), panel


def read_cards(path, ids, label):
    wanted = {"charge_radius": "fm", "binding_energy_per_nucleon": "keV"}
    found = {}
    with path.open(newline="") as fp:
        for row in csv.DictReader(fp):
            cid, prop = row["card_id"], row["property"]
            if cid not in ids or prop not in wanted or row["label"] != label:
                continue
            if row["unit"] != wanted[prop] or (cid, prop) in found:
                raise ValueError(f"unexpected unit or duplicate row: {(cid, prop)}")
            found[cid, prop] = row
    return found


def score(forecast, panel, open_lockbox):
    cores = forecast["cores"]
    if (forecast.get("rule_commit") != RULE_COMMITS["v3"] or forecast.get("method") != "v3" or not panel or
            panel != sorted(set(panel)) or not set(panel) <= {11, 12, 15, 16, 17} or
            [r["count"] for r in cores] != panel):
        raise ValueError("incomplete or different forecast panel")
    if any(c["status"] not in ("restart-confirmed", "unresolved") for c in cores):
        raise ValueError("forecast has unfinished searches")
    admitted = {f"nuc-{2*c['count']}-{2*c['count']}": c for c in cores
                if c["status"] == "restart-confirmed"}
    unresolved = [dict(count=c["count"], status="unresolved", reason=c["reason"])
                  for c in cores if c["status"] == "unresolved"]
    if not admitted:
        return dict(opened=[], admitted=[], unresolved=unresolved, rows=[], summary={},
                    full_panel_coverage=False)
    lock = lockbox()
    opened = sorted(admitted.keys() & lock)
    if opened and not open_lockbox:
        raise ValueError(f"lockbox scoring/logging authorization needed for {opened}")
    measured_file = DATA / "measured/ame-nubase-radii.csv"
    model_file = DATA / "models/hfb24.csv"
    measured = read_cards(measured_file, admitted, "measured")
    table = read_cards(model_file, admitted, "conventional")
    rows = []
    for cid, core in admitted.items():
        z = 2 * core["count"]
        a = 2 * z
        # Convert the bare-nucleus binding to the AME atomic convention (MeV).
        electron_correction = (14.4381*z**2.39 + 1.55468e-6*z**5.35 - z*13.6057) / 1e6
        for prop in ("binding_energy_per_nucleon", "charge_radius"):
            exp, hfb = measured.get((cid, prop)), table.get((cid, prop))
            if exp is None or hfb is None:
                rows.append(dict(card=cid, property=prop, missing_measured=exp is None,
                                 missing_hfb=hfb is None))
                continue
            is_mass = prop == "binding_energy_per_nucleon"
            factor = a / 1000 if is_mass else 1
            model = (-core["best"]["E_LOCV4"] + electron_correction if is_mass else core["best"]["r_ch"])
            liquid = ld_binding(a, z, LD_G4) if is_mass else math.sqrt(3/5) * 1.2 * a**(1/3)
            value = float(exp["value"]) * factor
            preds = dict(M05=model, LD=liquid, HFB24=float(hfb["value"]) * factor)
            rows.append(dict(card=cid, split=side(cid), lockbox=cid in lock, property=prop,
                             scored_as="total B (MeV)" if is_mass else "r_ch (fm)",
                             measured=value, uncertainty=float(exp["unc"]) * factor if exp["unc"] else None,
                             source=exp["source_id"], comparator_source=hfb["source_id"], hfb_flags=hfb["flags"],
                             predictions=preds, residuals={k: v-value for k, v in preds.items()}))
    summary = {}
    for prop in ("binding_energy_per_nucleon", "charge_radius"):
        matched = [r for r in rows if r["property"] == prop and "residuals" in r]
        rms = {key: math.sqrt(sum(r["residuals"][key]**2 for r in matched) / len(matched))
               for key in ("M05", "LD", "HFB24")} if matched else {}
        summary[prop] = dict(n=len(matched), rms=rms)
    return dict(opened=opened, admitted=sorted(admitted), unresolved=unresolved,
                full_panel_coverage=not unresolved, rows=rows, summary=summary,
                input_sha256={p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                              for p in (measured_file, model_file)})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prereg_commit")
    parser.add_argument("forecast_commit")
    parser.add_argument("output", type=Path)
    parser.add_argument("--open-lockbox", action="store_true",
                        help="only for a permitted, logged forecast comparison")
    args = parser.parse_args()
    forecast, panel = committed_forecast(args.prereg_commit, args.forecast_commit)
    result = score(forecast, panel, args.open_lockbox)
    with args.output.open("x") as fp:
        json.dump(result, fp, indent=2, allow_nan=False)
        fp.write("\n")


if __name__ == "__main__":
    main()
