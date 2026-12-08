"""Local launcher: hash committed inputs, then make one count-only tosh invocation."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

D = "nuclear/atlas/charge-radii/"
RECEIPT = D + "freeze-2026-12-06.json"
SCORE = ["python3", D + "compare.py", "score"]
FILES = [D + name for name in (
    "charge_radii.csv", "coverage.csv", "upstream-radius-variants.csv", "census.py",
    "decision.md", "protocol.md", "compare.py", "fixtures.py", "plots.py", "freeze.py",
)] + ["nuclear/atlas/ground-states.csv", "nuclear/atlas/upstream/observations.csv",
      "log/2026/12/2026-12-06-astrapair-gan-radius-wide/FINAL.md"]
for script in ("trefoil_00_build_step12_bank", "trefoil_01_part1_hadron_and_static_suite",
               "trefoil_03_part2_fewbody_quantum_a1_to_a5", "trefoil_04_part2_quantum_gcm_z3_to_z7"):
    FILES.append("repos/asymmetric-tensor/Nuclear Geometry/" + script + ".py")
    for suffix in (".out", ".receipt.txt"):
        FILES.append("nuclear/upstream/replay/cb149d3/cake/" + script + suffix)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def verify(manifest):
    assert set(manifest) == set(FILES)
    for path, expected in manifest.items():
        if sha(Path(path).read_bytes()) != expected:
            raise ValueError(f"freeze drift: {path}")


if __name__ == "__main__":
    if Path(RECEIPT).exists():
        sys.exit("Receipt already archived; replay with compare.py score")
    rev = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    manifest = {p: sha(subprocess.check_output(["git", "show", f"{rev}:{p}"])) for p in FILES}
    subprocess.run(["tools/ilk-remote", "--lane", "radius-wide", "--no-merge", "--fetch",
                    RECEIPT, "tosh", "--", "python3", D + "compare.py", "preflight", rev,
                    json.dumps(manifest, sort_keys=True)], check=True)
