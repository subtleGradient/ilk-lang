"""Endpoint: run from an isolated archive, with externally pinned SHA256SUMS."""
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
import time


ROOT = Path(__file__).resolve().parent


def invoke(script, args, data, seconds, cwd):
    command = [sys.executable, "-IB", str(ROOT / script), *args]
    start = time.perf_counter_ns()
    try:
        proc = subprocess.run(command, input=data, capture_output=True, cwd=cwd,
                              timeout=seconds, env={"LC_ALL": "C"})
        elapsed = time.perf_counter_ns() - start
        return dict(ns=elapsed, within_time=elapsed <= seconds * 10**9,
                    returncode=proc.returncode, stdout=proc.stdout.decode(),
                    stderr=proc.stderr.decode())
    except subprocess.TimeoutExpired as exc:
        return dict(ns=time.perf_counter_ns()-start, within_time=False, timeout=True,
                    stdout=(exc.stdout or b"").decode(), stderr=(exc.stderr or b"").decode())


def main(pin, revision):
    manifest = (ROOT / "SHA256SUMS").read_bytes()
    if hashlib.sha256(manifest).hexdigest() != pin:
        raise ValueError("wrong freeze")
    for line in manifest.decode().splitlines():
        digest, name = line.split("  ")
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != digest:
            raise ValueError(name)
    cpus = sorted(os.sched_getaffinity(0))
    if len(cpus) != 1:
        raise ValueError("pin a single allowed CPU")
    data = (ROOT / "inputs.json").read_bytes()
    report = dict(freeze_sha256=pin, revision=revision, host=platform.node(),
                  platform=platform.platform(), machine=platform.machine(), cpu_affinity=cpus,
                  interpreter=sys.version, executable=sys.executable,
                  provenance=json.loads((ROOT / "ancestry.json").read_bytes()), deliveries={})
    ok = True
    with tempfile.TemporaryDirectory() as cwd:
        for method in ("exposed_reduced_mass", "upstream_invariant_leading_law"):
            delivery = report["deliveries"][method] = {}
            runs = delivery["unmetered"] = []
            try:
                for label in ["cold", *(f"warm{i}" for i in range(1, 6))]:
                    runs.append(dict(label=label, **invoke("worker.py", [method], data, 2, cwd)))
                meter = delivery["metered"] = invoke("worker.py", [method, "--meter"], data, 2, cwd)
                request = dict(rows=json.loads(data), method=method,
                               samples=[json.loads(r["stdout"]) for r in runs],
                               metered=json.loads(meter["stdout"]))
                checker = delivery["independent_checker"] = invoke(
                    "check.py", [], json.dumps(request).encode(), 5, cwd)
                verdict = json.loads(checker["stdout"])
                ok &= all(r.get("returncode") == 0 and r["within_time"]
                          for r in [*runs, meter, checker])
                ok &= all(verdict[k] for k in ("arithmetic_ok", "deliveries_identical",
                                               "nulls_ok", "counts_verified", "within_gas"))
            except Exception as exc:
                delivery["exception"] = repr(exc)
                ok = False
    print(json.dumps(report, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
