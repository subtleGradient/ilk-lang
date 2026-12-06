"""Worker-side answer collection; no reference or physics scorer is an input."""
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile
import time


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(host, attempt, freeze, source_hash, runner_hash):
    if platform.node().split(".")[0] != host or host not in {"cake", "tosh"}:
        raise ValueError("wrong host")
    if not attempt.isalnum() or len(freeze) != 40:
        raise ValueError("invalid attempt")
    root = Path(__file__).resolve().parent
    if digest(Path(__file__)) != runner_hash:
        raise ValueError("runner drift")
    dest = root / "results" / attempt / (host + ".json")
    dest.parent.mkdir(parents=True, exist_ok=True)
    flags = ["-std=c99", "-O2", "-ffp-contract=off", "-fno-fast-math"]
    report = dict(host=host, attempt=attempt, freeze=freeze, os=platform.platform(),
                  cc=subprocess.check_output(["cc", "--version"], text=True),
                  flags=flags, threads=1, arguments={}, binaries={}, runs={},
                  source_sha256=source_hash, runner_sha256=runner_hash)
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp)/"hpilot.c"
        shutil.copyfile(root/"native"/source.name, source)
        if digest(source) != source_hash:
            raise ValueError("kernel drift")
        os.chdir(tmp)
        for name in ("plain", "meter"):
            cmd = ["cc", *flags, *(["-DMETER"] if name == "meter" else []),
                   "hpilot.c", "-lm", "-o", name]
            subprocess.run(cmd, check=True)
            report["binaries"][name] = dict(command=cmd, sha256=digest(Path(name)))
        for method in ("C", "F", "U"):
            args = [method, "3289841960250000"]
            if method != "U":
                args.append("1836.152673426")
            report["arguments"][method] = args
            trials = report["runs"][method] = {}
            for kind in ("cold", "warm", "meter"):
                cmd = ["./meter" if kind == "meter" else "./plain", *args]
                if kind == "warm":
                    cmd.append("--warm")
                start = time.monotonic_ns()
                try:
                    # The 10 s cap is scored separately; retain slow results.
                    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
                    trials[kind] = dict(elapsed_ns=time.monotonic_ns()-start,
                                        command=cmd, rc=proc.returncode,
                                        stdout=proc.stdout, stderr=proc.stderr)
                except subprocess.TimeoutExpired:
                    trials[kind] = dict(elapsed_ns=time.monotonic_ns()-start,
                                        command=cmd, error="timeout")
    with dest.open("x") as out:
        json.dump(report, out, indent=2)
        out.write("\n")
    print(dest)


if __name__ == "__main__":
    main(*sys.argv[1:])
