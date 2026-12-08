"""Frozen extrapolation lockbox for the gap loop. Do not change the rule after commit.

    python3 nuclear/gap-loop/lockbox.py            writes the lockbox card list to stdout
    python3 nuclear/gap-loop/lockbox.py CARD ...   prints "lockbox" or "-" per card

Lockbox = for every isotopic chain (fixed Z) with AME2020-measured masses, the two most
neutron-rich and two most proton-rich measured nuclides, plus every card with a post-2020
measurement. These are the edges of what is known: the closest proxy we have for how a theory
does on the nuclei and states nobody has measured yet. Cards in the lockbox are excluded from dev
as well, whatever holdout.py says.
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "cards/data"


def lockbox():
    chains = defaultdict(list)
    with open(DATA / "measured/ame-nubase-radii.csv", newline="") as f:
        for r in csv.DictReader(f):
            if r["property"] == "atomic_mass" and r["label"] == "measured" and r["card_id"].count("-") == 2:
                _, z, n = r["card_id"].split("-")
                chains[int(z)].append(int(n))
    out = set()
    for z, ns in chains.items():
        ns = sorted(set(ns))
        for n in ns[:2] + ns[-2:]:
            out.add(f"nuc-{z}-{n}")
    for name in ("post2020_masses.csv", "post2020_other.csv"):
        p = DATA / "post2020" / name
        if p.exists():
            with open(p, newline="") as f:
                out.update(r["card_id"] for r in csv.DictReader(f) if r.get("card_id"))
    return out


if __name__ == "__main__":
    box = lockbox()
    if sys.argv[1:]:
        for c in sys.argv[1:]:
            print(c, "lockbox" if c.split("-")[:3] and "-".join(c.split("-")[:3]) in box else "-")
    else:
        print("\n".join(sorted(box)))
