"""Run in shatter/ on a compute host after building spall.cpp."""
import csv
import hashlib
from pathlib import Path
import subprocess


def collect():
    with open("receipts/spall-long.csv", "w", newline="") as out:
        writer = None
        for E, A in [(.02, .045), (.04, .03)]:
            for offset, sub in [(.25, 16), (.25, 32), (.125, 32), (.625, 32)]:
                for L, R in [(1, 1), (1, 0), (0, 1), (0, 0), (1, -1)]:
                    # No-wave states are exact equilibria; one check per stretch.
                    if L == R == 0 and sub != 16:
                        continue
                    trace = f"spall-{E}-{offset}.dat" if L == R == 1 and sub == 32 else "-"
                    args = [64, E, A, offset, sub, L, R, trace, 3000]
                    result = subprocess.check_output(["./spall", *map(str, args)], text=True)
                    row, = csv.DictReader(result.splitlines())
                    assert None not in row and None not in row.values(), row
                    row["trace_sha256"] = hashlib.sha256(Path(trace).read_bytes()).hexdigest() if trace != "-" else ""
                    if writer is None:
                        writer = csv.DictWriter(out, fieldnames=row.keys(), lineterminator="\n")
                        writer.writeheader()
                    writer.writerow(row)
                    out.flush()
                    print(result.splitlines()[-1], flush=True)
            for offset in (.25, .125, .625):
                result = subprocess.check_output(["./spall", "64", "0", str(A), str(offset),
                                                  "32", "1", "1", "-", "3000"], text=True)
                row, = csv.DictReader(result.splitlines())
                writer.writerow(row)


if __name__ == "__main__":
    collect()
