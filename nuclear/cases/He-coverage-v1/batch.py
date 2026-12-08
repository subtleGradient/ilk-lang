"""Gated, exclusive-create, append-only remote evidence. No target comparisons."""
import hashlib
import json
import os
import platform
import re
import resource
import shutil
import socket
import sys
import tempfile
import time
from pathlib import Path

from oracle import registered, verify
from sandbox import HERE, LINUX, MIB, launch, peak

ROOT = HERE.parents[2]
TRIALS = ("cold", "warm1", "warm2", "warm3")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def freeze(expected):
    manifest = HERE / "freeze.json"
    require(digest(manifest) == expected, "wrong freeze identity")
    for name, sha in json.loads(manifest.read_bytes()).items():
        require(digest(ROOT / name) == sha, f"changed frozen input: {name}")


def released():
    for task in ("nuclear-pilot-nucleus", "nuclear-worker-pool"):
        text = (ROOT / f".tasks/task-{task}.md").read_text().split("---", 2)[1]
        require(re.search(r"^status: done$", text, re.M), f"blocked: {task}")


def gas(method):
    neutral = method in ("screened", "sheet")
    adds = int(method != "bohr")
    divides = 2 * adds + int(neutral)
    # Charge one coefficient construction even if CPython folded it.
    setup = 4 * int(neutral)
    return dict(setup_div=int(neutral), setup_gas=setup, add=adds, mul=2, div=divides,
                total=setup + adds + 2 + 4 * divides)


def memory_bound():
    # bwrap can have a waiting namespace launcher in addition to the interpreter.
    # Bound up to three processes by their inherited AS cap; Darwin sandbox-exec
    # execs the interpreter and the profile denies fork. ru_maxrss on Darwin is bytes.
    children = 3 * 128*MIB if LINUX else peak(resource.RUSAGE_CHILDREN)
    return peak(resource.RUSAGE_SELF) + children


def batch(host, expected, write):
    start = time.monotonic()
    released()
    freeze(expected)
    require(socket.gethostname().split(".")[0].lower() == host, "wrong machine")
    require((host, sys.platform) in (("cake", "darwin"), ("tosh", "linux")), "wrong platform")
    if LINUX:
        os.sched_setaffinity(0, {min(os.sched_getaffinity(0))})
    packets = json.loads((HERE / "schedule.json").read_bytes())
    worker_python = Path("/usr/bin/python3" if LINUX else sys._base_executable).resolve()
    write(dict(event="setup", host=host, freeze=expected, platform=platform.platform(),
               controller=sys.version, python=str(worker_python), python_sha256=digest(worker_python),
               setup_s=time.monotonic()-start))
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp).resolve()
        atom = Path(shutil.copy(HERE / "atom.py", tmp))
        probe = Path(shutil.copy(HERE / "probe.py", tmp))
        packet = tmp / "packet.json"
        packet.write_bytes(b'{"case":"he4ion","method":"bohr","scale":"1","target":"1"}')

        def run(stage, script, args=None, limit=90):
            require(time.monotonic() < start + 300, "batch timeout")
            receipt = launch(script, packet, args, min(start+300, time.monotonic()+limit))
            write(dict(event="launch", stage=stage, **receipt))
            require(time.monotonic()-start <= 300 and memory_bound() <= 512*MIB, "resource limit")
            if stage != "watchdog":
                require(not receipt["timeout"] and receipt["elapsed_s"] <= limit, "stage timeout")
            return receipt

        denied = run("denials", probe, [str(HERE / "oracle.py"), str(ROOT / "nuclear/data/refs.toml")])
        require(denied["exit"] == 0 and denied["stdout"].strip() == "denied", "denial probe")
        bad = run("malformed", atom)
        require(bad["exit"] != 0 and "ValueError: unexpected inputs" in bad["stderr"], "malformed probe")
        timer = run("watchdog", probe, ["watchdog"], 1.5)
        require(timer["timeout"] and timer["stdout"].strip() == "armed", "watchdog probe")
        for p in packets:
            name = p["case"] + "-" + p["method"]
            before = time.monotonic()
            raw = (HERE / "packets" / (name+".json")).read_bytes()
            registered(p, raw)
            packet.write_bytes(raw)
            counts = gas(p["method"])
            require(counts["total"] <= 100, "atomic gas ceiling")
            write(dict(event="packet", name=name, setup_s=time.monotonic()-before, gas=counts))
            for trial in TRIALS:
                stage = f"{name}/{trial}"
                result = run(stage, atom)
                before = time.monotonic()
                require(result["exit"] == 0 and not result["stderr"], "worker failure")
                error = verify(p, raw, json.loads(result["stdout"]))
                require(time.monotonic()-before <= 90, "verification stage timeout")
                write(dict(event="verified", stage=stage, abs_numerical_error=error,
                           verification_s=time.monotonic()-before))
    elapsed = time.monotonic()-start
    bound = memory_bound()
    require(elapsed <= 300 and bound <= 512*MIB, "inclusive batch limits")
    write(dict(event="complete", elapsed_s=elapsed, peak_upper_bytes=bound,
               supervisor_peak_bytes=peak(resource.RUSAGE_SELF),
               child_peak_bytes=peak(resource.RUSAGE_CHILDREN)))


if __name__ == "__main__":
    host, expected, output = sys.argv[1:]
    with open(output, "x", buffering=1) as evidence:
        def write(row):
            evidence.write(json.dumps(row, allow_nan=False) + "\n")
            evidence.flush()
            os.fsync(evidence.fileno())
        try:
            batch(host, expected, write)
        except Exception as exc:
            write(dict(event="failure", reason=repr(exc)))
            raise
