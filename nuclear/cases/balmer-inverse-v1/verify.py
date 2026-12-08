"""Verify returned artifacts and (optionally) O/R history locally, without scoring."""
import argparse
import base64
import hashlib
import json
from pathlib import Path
import subprocess


D = "nuclear/cases/balmer-inverse-v1"
K = "f6fdf0b9908a1629a9731f6bb07ec1059956ca9f"
ARTIFACTS = [f"{D}/results/v1a/{name}.json" for name in ("tosh", "replay")]


def git(*args):
    return subprocess.check_output(["git", *args])


def digest(data):
    return hashlib.sha256(data).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def new_in_history(path, parent):
    require(not git("log", "--format=%H", parent, "--", path), f"{path} used previously")


def verify(F, O=None, R=None, receipt=None):
    for rev in (F, O, R):
        if rev:
            require(git("rev-parse", "--verify", rev+"^{commit}").decode().strip() == rev,
                    "use full commit IDs")
    git("merge-base", "--is-ancestor", K, F)
    require(git("show", f"{K}:{D}/contract.md") == git("show", f"{F}:{D}/contract.md"),
            "contract changed since K")
    manifest = git("show", f"{F}:{D}/SHA256SUMS")
    for line in manifest.decode().splitlines():
        sha, name = line.split("  ")
        require(digest(git("show", f"{F}:{D}/{name}")) == sha, "bad F blob: "+name)
    runtime = git("show", f"{F}:{D}/runtime.pin.json")
    for path in ARTIFACTS:
        new_in_history(path, F)
    if O:
        require(git("rev-list", "--parents", "-n1", O).split() == [O.encode(), F.encode()],
                "O must have only parent F")
        require(set(git("diff", "--name-status", F, O).decode().splitlines()) ==
                {"A\t"+p for p in ARTIFACTS}, "unexpected O diff")
    answers = {}
    bindings = {}
    for path, run in zip(ARTIFACTS, ("tosh", "replay")):
        raw = git("show", f"{O}:{path}") if O else Path(path).read_bytes()
        bindings[path] = digest(raw)
        doc = json.loads(raw)
        require(doc.get("invocation") == run and doc.get("F") == F and
                doc.get("manifest_sha256") == digest(manifest) and
                doc.get("runtime_pin_sha256") == digest(runtime), "artifact binding: "+path)
        require(doc.get("runtime") == json.loads(runtime) and doc.get("ok"), f"failed run: {path}")
        require(set(doc["batches"]) == {"synthetic", "catalogue"}, "missing lane")
        require(set(doc["preflight"]) == {"isolation", "failure", "timeout"}, "missing preflight")
        for lane, batch in doc["batches"].items():
            raw_input = git("show", f"{F}:{D}/{lane}.stdin.json")
            require(batch["input_sha256"] == digest(raw_input), "input binding")
            slots = batch["slots"]
            require([s["label"] for s in slots] == ["first", *(f"repeat{i}" for i in range(1, 6)),
                                                     "metered"], "timing roster")
            require(batch["numeric_check"] == "passed" and batch["all_six_within_caps"], "batch failed")
            for s in slots:
                require(s["exit"] == 0 and s["reaped"] and not s["timeout"], "failed slot")
                if s["label"] != "metered":
                    require(s["monotonic_ns"] <= 3_000_000_000 and s["child_cpu_s"] <= 2,
                            "timing cap")
                output = base64.b64decode(s["stdout_b64"], validate=True)
                require(digest(output) == s["answer_sha256"], "answer digest")
                require(answers.setdefault(lane, output) == output, "answer bytes differ")
            meter = json.loads(base64.b64decode(slots[-1]["stderr_b64"], validate=True))
            require(meter == batch["meter"] == answers.setdefault(lane+"_gas", meter),
                    "meter bytes/fields or independent counts differ")
            weighted = sum(count * (4 if op == "truediv" else 1)
                           for p in meter["primitives"].values() for ops in p.values()
                           for op, count in ops.items())
            require(weighted == meter["weighted_kernel_gas"] and meter["cap"] == "uncapped",
                    "gas accounting")
    if R:
        require(O and receipt and O != R, "specify proper O and receipt path for R")
        git("merge-base", "--is-ancestor", O, R)
        for parent in git("rev-list", "--parents", "-n1", R).decode().split()[1:]:
            require(subprocess.run(["git", "cat-file", "-e", f"{parent}:{receipt}"],
                                   capture_output=True).returncode != 0, "receipt existed in parent")
        text = git("show", f"{R}:{receipt}").decode()
        for token in (O, "balmer-inverse-v1/v1a", *bindings, *bindings.values()):
            require(token in text, "receipt missing binding: "+token)
    return bindings


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    for arg in ("F", "O", "R", "receipt"):
        parser.add_argument(arg, **({} if arg == "F" else {"nargs": "?"}))
    print(json.dumps(verify(**vars(parser.parse_args())), indent=2))
