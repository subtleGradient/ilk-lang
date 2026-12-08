"""Replay this synthetic pair and exercise the three substitution cases."""

import hashlib
import json
import shlex
import statistics
import subprocess
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent
AUTHORIZED = dict(contract="contract.md", cell="ab", realization="fixed",
                  reference="ref.txt", edition=1, reduction="identity")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load_pins():
    blobs = {}
    for line in (ROOT / "SHA256SUMS").read_text().splitlines():
        digest, name = line.split()
        data = (ROOT / name).read_bytes()
        require(hashlib.sha256(data).hexdigest() == digest, name)
        blobs[name] = data
    return blobs


def accuracy(selection, answer, blobs):
    if selection != AUTHORIZED:
        return "denied"
    residual = Decimal(answer.decode().strip()) - Decimal(blobs["ref.txt"].decode().strip())
    margin, tolerance = Decimal("0.25"), Decimal("0.5")
    if abs(residual) + margin <= tolerance:
        return "pass"
    return "miss" if abs(residual) - margin > tolerance else "unresolved"


def wall(rows, answer, blobs):
    samples = []
    slots = ["cold", "warm1", "warm2", "warm3", "warm4", "warm5"]
    require([row[0] for row in rows] == slots, "trial roster")
    for slot, status, ms, output in rows:
        if status == "missing":
            require((ms, output) == ("-", "-"), "missing trial has evidence")
            continue
        require(status == "ok" and int(ms) >= 0, "invalid trial")
        if blobs[output] != answer:
            return "denied"
        if slot != "cold":
            samples.append(int(ms))
    if any(row[1] != "ok" for row in rows):
        return "unknown"
    return "pass" if statistics.median(samples) <= 1000 else "miss"


def assess(method, blobs, swap_reference, swap_trial):
    receipt = (ROOT / f"{method}-01.md").read_text()
    selection = json.loads(receipt.split("```json\n")[1].split("```")[0])
    if swap_reference:
        selection["reference"] = "same-bytes.txt"

    recipe = receipt.split("```sh\n")[1].splitlines()[0].split(" < ")[0]
    answer = subprocess.run(shlex.split(recipe), cwd=ROOT, input=blobs["in.txt"],
                            capture_output=True, check=True).stdout
    require(answer == blobs[f"{method}.stdout"], f"{method}: replay mismatch")

    weights = {"add": 1, "multiply": 1, "divide": 4}
    gas = 0
    for line in blobs[f"{method}.counts"].decode().splitlines()[3:]:
        phase, precision, operation, count = line.split()
        require((phase, precision) == ("kernel", "binary64"), "invalid count phase/precision")
        gas += weights[operation] * int(count)

    rows = [line.split() for line in blobs[f"{method}.trials"].decode().splitlines()[3:]]
    if swap_trial:
        rows[1][3] = "midpoint.stdout"
    return accuracy(selection, answer, blobs), gas, wall(rows, answer, blobs)


def main():
    blobs = load_pins()
    require(blobs["same-bytes.txt"] == blobs["ref.txt"], "invalid negative control")
    weighted = ("pass", 6, "pass")
    midpoint = ("miss", 5, "unknown")
    cases = [
        ("legitimate", set(), False, [weighted, midpoint]),
        ("one reference swapped", {"weighted"}, False, [("denied", 6, "pass"), midpoint]),
        ("both references swapped", {"weighted", "midpoint"}, False,
         [("denied", 6, "pass"), ("denied", 5, "unknown")]),
        ("weighted warm1 output swapped", set(), True, [("pass", 6, "denied"), midpoint]),
    ]
    for label, swapped, change_trial, expected in cases:
        results = [assess(m, blobs, m in swapped, change_trial and m == "weighted")
                   for m in ("weighted", "midpoint")]
        require(results == expected, f"{label}: unexpected {results}")
        print(f"{label}: exact replay; (arithmetic, fixture gas, fixture wall) {results}")


if __name__ == "__main__":
    main()
