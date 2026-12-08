"""Sanity check every model CSV against AME2020 measured (non-#) masses.

Usage: python3 -I scripts/check.py            (from nuclear/cards/data/models/)

Reads ../../../atlas/ground-states.csv (AME2020 mass_1.mas20 atomic masses) and every
model CSV's mass_excess rows; writes rms.csv and prints a table plus spot values.
Columns:
  n_all / rms_all     every AME2020 non-extrapolated mass with Z,N >= 8 that the model covers
  n_ee / rms_ee       even-even subset
  n_new / rms_new     subset NOT flagged exp_in_fit_base, i.e. measured after the model's own
                      fit/reference AME edition (only for models whose table marks that)
  mean_all            mean(AME - model), keV
"""
import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
GS = HERE.parents[2] / "atlas" / "ground-states.csv"
KEV_PER_MICRO_U = 0.93149410242  # AME2020: 1 u = 931494.10242 keV

ame = {}
for r in csv.DictReader(open(GS)):
    if r["mass_kind"] != "evaluated_non_extrapolated":
        continue
    z, a = int(r["Z"]), int(r["A"])
    ame[(z, a - z)] = (float(r["atomic_mass_micro_u"]) - 1e6 * a) * KEV_PER_MICRO_U

SPOT = [(8, 8), (20, 28), (50, 82), (82, 126), (92, 146)]


def rms(v):
    return math.sqrt(sum(x * x for x in v) / len(v)) if v else float("nan")


def main():
    out = []
    print(f"{'file':28s} {'source':26s} {'n_all':>5s} {'rms_all':>8s} {'n_ee':>4s} {'rms_ee':>7s} "
          f"{'n_new':>5s} {'rms_new':>8s} {'mean':>7s}  spot AME-model (keV) " + " ".join(map(str, SPOT)))
    for path in sorted(HERE.glob("*.csv")):
        if path.name in ("sources.csv", "rms.csv"):
            continue
        d, src = {}, ""
        for r in csv.DictReader(open(path)):
            if r["property"] == "mass_excess":
                z, n = map(int, r["card_id"].split("-")[1:3])
                d[(z, n)] = (float(r["value"]), "exp_in_fit_base" in r["flags"])
                src = r["source_id"]
        if not d:
            continue
        marks = any(f for _, f in d.values())
        res = [(ame[k] - v, f, k) for k, (v, f) in d.items() if k in ame and k[0] >= 8 and k[1] >= 8]
        allr = [x for x, _, _ in res]
        ee = [x for x, _, k in res if k[0] % 2 == 0 and k[1] % 2 == 0]
        new = [x for x, f, _ in res if not f] if marks else []
        spot = [f"{ame[k] - d[k][0]:+.0f}" if k in d else "-" for k in SPOT]
        row = dict(file=path.name, source_id=src, n_all=len(allr), rms_all_keV=f"{rms(allr):.0f}",
                   n_ee=len(ee), rms_ee_keV=f"{rms(ee):.0f}", n_new=len(new) if marks else "",
                   rms_new_keV=f"{rms(new):.0f}" if marks and new else "",
                   mean_all_keV=f"{sum(allr) / len(allr):.0f}", n_model=len(d))
        out.append(row)
        print(f"{path.name:28s} {src:26s} {len(allr):5d} {rms(allr):8.0f} {len(ee):4d} {rms(ee):7.0f} "
              f"{row['n_new']!s:>5s} {row['rms_new_keV']:>8s} {row['mean_all_keV']:>7s}  " + " ".join(spot))
    with open(HERE / "rms.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out)


if __name__ == "__main__":
    main()
