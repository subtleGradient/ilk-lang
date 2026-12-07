"""I/O shared by the conventional comparator builders."""
import csv
import gzip
from io import TextIOWrapper
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent
NUCLEAR = DATA.parents[1]


def read_csv(path):
    with path.open(newline="", encoding="utf-8") as handle:
        yield from csv.DictReader(handle)


def write_csv(path, fields, rows):
    with path.open("wb") as raw:
        stream = gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) if path.suffix == ".gz" else raw
        with TextIOWrapper(stream, newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle, lineterminator="\n")
            writer.writerow(fields.split())
            writer.writerows(rows)


def measured_properties(properties):
    """Group requested AME2020/NUBASE2020 card properties by identity."""
    cards = {}
    for row in read_csv(DATA / "measured/ame-nubase-radii.csv"):
        if row["property"] in properties:
            cards.setdefault(row["card_id"], {})[row["property"]] = row
    return cards


def measured_value(row):
    return row is not None and row["label"] == "measured" and row["value"] not in ("", "?")


def observed_branch(row):
    if row is None:
        return False
    flags = set(row["flags"].split(";"))
    return "observed_intensity_unknown" in flags or (
        measured_value(row) and float(row["value"]) > 0
        and not flags.intersection(("upper_limit", "allowed_not_observed"))
    )
