import hashlib
import json
import math
from fractions import Fraction as F


def pack(packet):
    return (json.dumps(packet, sort_keys=True, separators=(",", ":")) + "\n").encode()


def registered(packet, raw):
    if raw != pack(packet):
        raise ValueError("packet bytes differ from the registered input manifest")


def exact(p):
    q = F(p["q"]) if "q" in p else None
    scale = F(p["scale"]) * (q / (1 + q) if q is not None else 1)
    if p["case"] in ("he3ion", "he4ion"):
        return "Hz", 4 * (1 - F(1, 4)) * scale
    orbital = (2 - F(5, 16))**2 - 2
    if p["method"] == "sheet":
        orbital += F(9, 160)
    return "MHz", scale * orbital / 10**6


def verify(p, raw, receipt):
    unit, expected = exact(p)
    prefix = [p["case"], p["method"], hashlib.sha256(raw).hexdigest(), unit]
    registered(p, raw)
    if len(receipt) != 5 or receipt[:4] != prefix:
        raise ValueError("receipt binding")
    y = float.fromhex(receipt[4])
    if not math.isfinite(y) or y.hex() != receipt[4]:
        raise ValueError("noncanonical result")
    err = abs(F(y) - expected)
    if err > 8 * F(math.ulp(float(expected))):
        raise ValueError("outside numerical allowance")
    return str(err)
