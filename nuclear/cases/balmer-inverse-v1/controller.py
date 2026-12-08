"""Verified, outside the synced worktree; only score.py is mounted for scoring."""
import base64
import hashlib
import json
import os
from pathlib import Path
import platform
import sys
import tempfile
import traceback

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fixtures as f
import launch
import oracle
import runtime


def data(stream, slot):
    return base64.b64decode(slot[stream + "_b64"], validate=True)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def preflight(report, cpu, source):
    with tempfile.TemporaryDirectory() as tmp:
        probe = Path(tmp)/"probe.py"
        probe.write_text(launch.PROBE)
        hidden = [str(f.ROOT/"synthetic.truth.json"), str(source/"catalogue.truth.json"),
                  "/proc/1/root", "/worker/oracle.py"]
        require(all(Path(path).is_file() for path in hidden[:2]), "controller canaries missing")
        normal = report["isolation"] = launch.sandbox(probe, ["isolation", *hidden], b"", cpu)
        require(normal["exit"] == 0 and normal["within_limits"], "cannot launch isolated probe")
        expected = dict(socket_denied=True, fork_denied=True, isolated=True, worker_files=["probe.py"],
                        controller_denied=True, cpus=[cpu], AS=[launch.AS]*2, CPU=[launch.CPU]*2)
        require(json.loads(data("stdout", normal)) == expected, "isolation probe mismatch")
        failed = report["failure"] = launch.sandbox(probe, ["failure"], b"", cpu)
        require(failed["exit"] == 7 and failed["within_limits"] and
                data("stderr", failed) == b"retained failure\n", "lost failure/diagnostic")
        timed = report["timeout"] = launch.sandbox(probe, ["timeout"], b"", cpu, timeout=1.)
        require(timed["timeout"] and timed["exit"] != 0 and timed["reaped"] and
                not timed["within_limits"] and data("stdout", timed) == b"timeout probe started\n",
                "timeout/reap probe failed")


def check_truth(answers, truth):
    require(len(answers) == len(truth) == 8, "reserved roster length")
    for answer, item in zip(answers, truth):
        kind, source = item["kind"], item["source"]
        if kind == "fine":
            members = [f.NAMES[source-3]]
            status = "unique_within_tolerance"
        elif kind == "rounded":
            members = ["gamma", "delta"]
            status = "ambiguous"
            require(answer["candidates"]["delta"]["rank"] == 1, "rounded nominal rank")
            require(f.NAMES[source-3] in members, "lost generating label")
        else:
            members = []
            status = "absent_within_roster"
        require(answer["robust_identification"] == (kind == "fine"), "robustness")
        for state in [answer["nominal"], *answer["sweep"]]:
            require(state["set"] == members and state["status"] == status,
                    f"wrong {kind} verdict")


def delivery(report, lane, regime, cpu):
    raw = (f.ROOT/f"{lane}.stdin.json").read_bytes()
    truth = f.load(f"{lane}.truth.json")
    args = ["--regime", regime]
    report.update(regime=regime, input_sha256=hashlib.sha256(raw).hexdigest(), slots=[])
    for label in ["first", *(f"repeat{i}" for i in range(1, 6)), "metered"]:
        slot = {"label": label}
        report["slots"].append(slot)
        try:
            options = args + (["--meter"] if label == "metered" else [])
            slot.update(launch.sandbox(f.ROOT/"score.py", options, raw, cpu))
            slot["answer_sha256"] = hashlib.sha256(data("stdout", slot)).hexdigest()
        except Exception:
            slot["exception"] = traceback.format_exc()
    slots = report["slots"]
    report["all_six_within_caps"] = all(s.get("within_limits") and s.get("exit") == 0 for s in slots[:6])
    report["complete"] = all(s.get("exit") == 0 for s in slots)
    report["answer_bytes_agree"] = report["complete"] and len({s["stdout_b64"] for s in slots}) == 1
    meter = slots[-1]
    if meter.get("exit") == 0:
        report["meter"] = json.loads(data("stderr", meter))
    if slots[0].get("exit") != 0:
        report["numeric_check"] = "not-run: missing first answer"
        return False
    answers = json.loads(data("stdout", slots[0]))
    reference = oracle.reference(json.loads(raw), regime)
    oracle.compare(answers, reference)
    if lane == "synthetic":
        check_truth(answers, truth)
    else:
        report["exposed_assigned_family_distances"] = [
            dict(source_n=n, **rec["candidates"][f.NAMES[n-3]]) for n, rec in zip(truth, answers)]
    report["numeric_check"] = "passed"
    return report["all_six_within_caps"] and report["answer_bytes_agree"] and "meter" in report


def main():
    rev, pin, run, source = sys.argv[1:]
    cpus = sorted(os.sched_getaffinity(0))
    report = dict(attempt="balmer-inverse-v1/v1a", invocation=run, F=rev, manifest_sha256=pin,
                  runtime_pin_sha256=runtime.digest(f.ROOT/"runtime.pin.json"),
                  host=platform.node(), platform=platform.platform(), machine=platform.machine(),
                  cpu_info=next((line.split(":", 1)[1].strip() for line in
                                 Path("/proc/cpuinfo").read_text().splitlines()
                                 if line.startswith("model name")), "unknown"),
                  affinity=cpus, preflight={}, batches={})
    passed = True
    try:
        require(len(cpus) == 1, "must pin exactly one CPU")
        report["runtime"] = runtime.runtime()
        require(report["runtime"] == f.load("runtime.pin.json"), "runtime differs from F")
        f.validate()
        preflight(report["preflight"], cpus[0], Path(source))
        for lane, regime in (("synthetic", f.SHARED), ("catalogue", f.ADJUSTED)):
            batch = report["batches"][lane] = {}
            try:
                passed &= delivery(batch, lane, regime, cpus[0])
            except Exception:
                batch["exception"] = traceback.format_exc()
                passed = False
    except Exception:
        report["exception"] = traceback.format_exc()
        passed = False
    report["ok"] = passed
    print(json.dumps(report, indent=2, allow_nan=False))
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
