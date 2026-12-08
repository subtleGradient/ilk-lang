"""List adopted nuclear transitions (not detector counts) by element or nuclide."""
import argparse
import csv
import gzip
import sys
from pathlib import Path

CATALOG = Path(__file__).resolve().parents[1] / "cards/data/ensdf/gammas.csv.gz"
HZ_PER_KEV = 1e3 * 1.602176634e-19 / 6.62607015e-34  # exact SI definitions


def hz(value):
    try:
        return f"{float(value) * HZ_PER_KEV:.8g}"
    except ValueError:
        return ""  # Keep the original field; missing is not zero.


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("element", help="chemical symbol, e.g. Li")
    p.add_argument("--mass", type=int, help="filter mass number A")
    p.add_argument("--level", type=int, help="filter initial ENSDF level index")
    args = p.parse_args()
    seen = False
    with gzip.open(CATALOG, "rt", newline="") as f:
        rows = csv.DictReader(f)
        out = csv.DictWriter(sys.stdout, fieldnames=rows.fieldnames + ["frequency_Hz", "frequency_unc_Hz"])
        out.writeheader()
        for r in rows:
            if r["symbol"].casefold() != args.element.casefold():
                continue
            if args.mass is not None and r["a"] != str(args.mass):
                continue
            if args.level is not None and r["start_level_idx"] != str(args.level):
                continue
            out.writerow(dict(r, frequency_Hz=hz(r["energy_keV"]), frequency_unc_Hz=hz(r["energy_unc_keV"])))
            seen = True
    if not seen:
        print("No matching adopted transitions in this snapshot; not evidence of no emission.", file=sys.stderr)


if __name__ == "__main__":
    main()
