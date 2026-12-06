"""Join the frozen public target only on the controller, after collecting output."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

base = Path(__file__).resolve().parent
sys.path.insert(0, str(base/"check"))
from check import evaluate, CENTROID


def check(condition, message):
    if not condition:
        raise ValueError(message)


def main(path):
    import tomllib
    report = json.loads(path.read_text())
    host = report["host"]
    check(path.stem == host and host in ("cake", "tosh"), "host identity")
    check(path.parent.name == report["attempt"], "attempt identity")
    check(report["attempt"] == "v1a" and report["threads"] == 1, "unregistered attempt")
    check(report["flags"] == ["-std=c99", "-O2", "-ffp-contract=off", "-fno-fast-math"], "changed flags")
    for file, key in [("native/hpilot.c", "source_sha256"), ("worker.py", "runner_sha256")]:
        rel = f"nuclear/cases/H-A6-replay-v1/{file}"
        blob = subprocess.check_output(["git", "show", f"{report['freeze']}:{rel}"])
        check(hashlib.sha256(blob).hexdigest() == report[key], f"freeze mismatch: {file}")
    raw = subprocess.check_output(["git", "show", "63bcc0c:nuclear/data/refs.toml"])
    ref = tomllib.loads(raw.decode())["ref"]["h"]["1s2s"]
    r = ref["value"].replace(" ", "")
    check(ref["unit"] == "Hz" and r == "2466061413187035", "unauthorized reference")
    check(ref["uncertainty"] == "10", "unexpected reference precision")
    facts = dict(unit="Hz", observable=CENTROID, reference_unit="Hz", reference=r,
                 uReference=ref["uncertainty"], K="3289841960250000", uK="3600",
                 prereg="intact", replay="verified", authorized_inputs=True)
    result = {}
    for method in ("C", "F", "U"):
        inputs = [method, facts["K"]] + ([] if method == "U" else ["1836.152673426"])
        check(report["arguments"][method] == inputs, "input mismatch")
        runs = report["runs"][method]
        for kind in ("cold", "warm", "meter"):
            check(runs[kind].get("rc") == 0, f"{method} {kind}: failed worker")
        trials = {kind: json.loads(v["stdout"]) for kind, v in runs.items()}
        cold, warm, meter = (trials[k] for k in ("cold", "warm", "meter"))
        keys = ("method", "status", "hz") + (("grids", "extrap") if method == "F" else ())
        check(cold["method"] == method and cold["status"] == "ok", "bad answer")
        check([len(t["samples"]) for t in (cold, warm, meter)] == [1, 5, 1], "missing trial")
        for t in (warm, meter, warm["primer"], *cold["samples"], *warm["samples"], *meter["samples"]):
            check(all(t[k] == cold[k] for k in keys), "trial disagrees with cold answer")
        prices = dict(fadd=1, fsub=1, fmul=1, fdiv=4, fcmp=1, iadd=1, isub=1, imul=1, icmp=1)
        counts = meter["counts"]
        check(set(counts) == {"setup", "solve"}, "missing counted phase")
        gas = {}
        for phase, counts_row in counts.items():
            check(set(counts_row) == set(prices), "undeclared primitive")
            check(all(type(v) is int and v >= 0 for v in counts_row.values()), "invalid counter")
            gas[phase] = sum(prices[k]*v for k, v in counts_row.items())
        times = [runs["cold"]["elapsed_ns"], *(s["wall_ns"] for s in warm["samples"])]
        check(all(type(v) is int and v > 0 for v in times), "invalid timing")
        f = dict(facts)
        if method != "U":
            f.update(M=inputs[-1], uM="0.000000032")
        result[method] = dict(assessment=evaluate(cold, f), gas=gas, gas_pass=sum(gas.values()) <= 50_000_000,
                              time_ns=times, time_pass=max(times) <= 10_000_000_000,
                              dependency="target-adjusted", exposure="lookup/replay", group="Parthey-2011-A6")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
