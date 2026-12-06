"""Remote half of nuclear-workers. No scorer or registered answers as inputs."""
import fcntl
import hashlib
import json
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import time


ROOT = Path(__file__).resolve().parents[2]
CASE = "H-A6-replay-v1"
SOURCE = ROOT / "nuclear/cases" / CASE / "native/hpilot.c"
FREEZE = "567bc3913376330f4faa02ae08ffb55b96aa9bda"
KERNEL = "3f94fa83330a7e5eee66178f5699e3679a657e18f99144b1f615a8e78fee8ff6"
FLAGS = ["-std=c99", "-O2", "-ffp-contract=off", "-fno-fast-math"]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def commands(method):
    args = [method, "3289841960250000"]
    if method != "U":
        args.append("1836.152673426")
    return {
        "runtime": ["ilk", "align", "proto/common.ilk"],
        "compiler": ["cc", "--version"],
        "plain": ["cc", *FLAGS, "hpilot.c", "-lm", "-o", "plain"],
        "meter": ["cc", *FLAGS, "-DMETER", "hpilot.c", "-lm", "-o", "meter"],
        "cold": ["./plain", *args],
        "warm": ["./plain", *args, "--warm"],
        "counted": ["./meter", *args],
    }


def run(dest, node, job, method, seconds):
    actual = platform.node().lower().split(".")[0]
    if actual != node or actual == "gold" or method not in ("C", "F", "U"):
        raise ValueError("unexpected worker identity or method")
    dest.mkdir(parents=True, exist_ok=False)
    shutil.copyfile(SOURCE, dest / "hpilot.c")
    if digest(dest / "hpilot.c") != KERNEL:
        raise ValueError("kernel differs from " + FREEZE)
    report = dict(attempt=dest.name, node=actual, job=job, method=method,
                  freeze=FREEZE, payload=digest(Path(__file__)),
                  platform=platform.platform(), python=platform.python_version(),
                  machine=platform.machine(), commands={}, hashes={})
    for key, argv in commands(method).items():
        start = time.monotonic_ns()
        proc = subprocess.run(argv, cwd=ROOT if key == "runtime" else dest,
                              capture_output=True, text=True, timeout=seconds)
        report["commands"][key] = dict(argv=argv, rc=proc.returncode, stdout=proc.stdout,
                                      stderr=proc.stderr, elapsed_ns=time.monotonic_ns()-start)
        proc.check_returncode()
    report["hashes"] = {name: digest(dest / name) for name in ("hpilot.c", "plain", "meter")}
    (dest / "report.json").write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    directory, host, task, method, limit = sys.argv[1:]
    # All disposable lanes for this SSH user share a parent on the worker.
    # A surviving remote process still owns the slot if its coordinator went away.
    with (ROOT.parent / ".nuclear-workers.lock").open("a") as slot:
        fcntl.flock(slot, fcntl.LOCK_EX | fcntl.LOCK_NB)
        run(Path(directory), host, task, method, int(limit))
