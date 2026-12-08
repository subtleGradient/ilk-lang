"""Regenerate ground-state charge-radius availability from the frozen IAEA CSV."""

import csv
import hashlib
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "charge_radii.csv"
SHA256 = "683d028dae93235376ddf7a345f736561ee7c0dba070091912c034bdf740eee6"
RMS = "rms_charge_radius"
MS = "mean_square_charge_radius"


def read(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


def write(name, rows):
    with (HERE / name).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    if hashlib.sha256(SOURCE.read_bytes()).hexdigest() != SHA256:
        raise ValueError("IAEA source checksum mismatch")
    source = {}
    for line, row in enumerate(read(SOURCE), 2):
        key = row["z"], row["a"]
        assert key not in source and int(row["z"]) + int(row["n"]) == int(row["a"])
        source[key] = line, row

    coverage = {}
    for gs in read(HERE.parent / "ground-states.csv"):
        key = gs["Z"], gs["A"]
        assert key not in coverage
        entry = {f: gs[f] for f in ("Z", "A", "nuclide")}
        line, row = source.get(key, ("", {}))
        rms = row.get("radius_val", "") if key != ("0", "1") else ""
        signed = row.get("radius_val", "") if key == ("0", "1") else ""
        preliminary = row.get("radius_preliminary_val", "")
        if row:
            assert gs["nuclide"] == row["a"] + row["symbol"]
        entry.update(
            published_rms_status="evaluated" if rms else "missing",
            rms_fm=rms, rms_unc_fm=row["radius_unc"] if rms else "",
            preliminary_rms_fm=preliminary,
            preliminary_unc_fm=row.get("radius_preliminary_unc", ""),
            signed_mean_square_fm2=signed, signed_unc_fm2=row["radius_unc"] if signed else "",
            source_line=line,
        )
        coverage[key] = entry
    assert len(coverage) == 3558 and source.keys() <= coverage.keys()

    variants = []
    for obs in read(HERE.parent / "upstream/observations.csv"):
        if obs["observable"] not in (RMS, MS):
            continue
        entry = coverage[obs["Z"], obs["A"]]
        assert obs["nuclide"] == entry["nuclide"]
        if obs["comparison_admissibility"] == "proxy_reference":
            match = "proxy_reference"
        elif obs["state"] != "gs" or obs["final_state"]:
            match = "state_mismatch"
        elif obs["observable"] == MS and obs["unit"] == "fm^2" and entry["signed_mean_square_fm2"]:
            match = "signed_mean_square_only"
        elif obs["observable"] == RMS and obs["unit"] == "fm" and entry["rms_fm"]:
            match = "published_gs_rms"
        else:
            match = "no_compatible_published_value"
        variants.append(dict(obs, match=match, source_line=entry["source_line"]))

    write("coverage.csv", list(coverage.values()))
    write("upstream-radius-variants.csv", variants)
    print("Published RMS status:", dict(Counter(e["published_rms_status"] for e in coverage.values())))
    print("Preliminary RMS identities:", sum(bool(e["preliminary_rms_fm"]) for e in coverage.values()))
    for match in sorted({v["match"] for v in variants}):
        rows = [v for v in variants if v["match"] == match]
        print(match, len(rows), "variants /", len({v["nuclide"] for v in rows}), "identities",
              dict(Counter(v["comparison_admissibility"] for v in rows)))


if __name__ == "__main__":
    main()
