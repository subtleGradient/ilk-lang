"""One scalar forward evaluation. No grader imports."""
import hashlib
import json
import math
from pathlib import Path
import sys


def evaluate(raw):
    p = json.loads(raw)
    c, m = p["case"], p["method"]
    ion = c in ("he3ion", "he4ion") and m in ("bohr", "reduced")
    if not (ion or (c == "he4neutral" and m in ("screened", "sheet"))):
        raise ValueError("unregistered route")
    keys = {"case", "method", "scale"}
    if m != "bohr":
        keys.add("q")
    if set(p) != keys or any(type(v) is not str for v in p.values()):
        raise ValueError("unexpected inputs")
    s = float(p["scale"])
    r = 1.0 if m == "bohr" else 1.0 / (1.0 + 1.0 / float(p["q"]))
    if ion:
        y, unit = 3.0 * s * r, "Hz"
    else:
        k = 217/256 if m == "screened" else 1157/1280
        y, unit = k * r * s / 1e6, "MHz"
    if not math.isfinite(y):
        raise ValueError("nonfinite")
    return [c, m, hashlib.sha256(raw).hexdigest(), unit, y.hex()]


if __name__ == "__main__":
    print(json.dumps(evaluate(Path(sys.argv[1]).read_bytes())))
