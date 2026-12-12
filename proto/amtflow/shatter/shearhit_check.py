"""Apply SHEARHIT-FREEZE gates to the saved convergence table."""
import csv
from pathlib import Path

with Path(__file__).with_name("shearhit.csv").open() as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 120
groups = {}
for row in rows:
    key = tuple(row[k] for k in ("law", "rate", "A", "s"))
    groups.setdefault(key, {})[int(row["r"])] = row
assert len(groups) == 30
for key, grids in groups.items():
    assert set(grids) == {64, 128, 256, 512}
    a, b = grids[256], grids[512]
    product = key[0] == "product"
    if any(row["status"] not in ("end", "hit") for row in (a, b)):
        print(*key, "unresolved", a["status"], b["status"])
        continue
    assert a["status"] == b["status"]
    assert abs(float(a["peak"]) - float(b["peak"])) < .02
    assert abs(float(a["t"]) - float(b["t"])) <= 2 * float(a["dt"])
    for row in (a, b):
        assert float(row["maxResidual"]) < (1e-4 if product else 1e-9)
        if key[0] == "elastic":
            assert float(row["exactError"]) < 1e-10
    print(*key, b["status"], b["t"], b["peak"], b["near"])
