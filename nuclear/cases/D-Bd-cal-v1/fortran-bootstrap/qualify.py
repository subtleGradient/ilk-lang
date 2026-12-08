"""Build twice in disposable scratch; export only explicitly selected evidence."""
import gzip
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys
import tempfile

src = Path(__file__).resolve().parent
dest = Path(sys.argv[1]).resolve()
dest.mkdir(parents=True, exist_ok=False)
receipt = {"platform": platform.platform(), "qualified": False, "builds": []}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def record():
    (dest / "receipt.json").write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")


def collect(parent, number):
    result = subprocess.run(["/bin/bash", str(src / "build.sh"), str(parent)])
    work, = parent.glob("fortran.*")
    artifacts = dest / str(number)
    artifacts.mkdir()
    entry = {"exit": result.returncode, "scratch": str(work), "hashes": {}, "evidence": {}}
    receipt["builds"].append(entry)
    for name in ("av18.so", "av.o", "shim.o", "abi.o", "av18pot.f", "sanity"):
        if (work / name).exists():
            entry["hashes"][name] = digest(work / name)
    for name in ("build.log", "driver.log", "abi-driver.log", "link-driver.log",
                 "av.undefined", "image.undefined", "image.symbols", "image.linkage",
                 "mpfr.linkage", "signature.status", "wrap.flags", "toolchain.sha256"):
        path = work / name
        if path.exists():
            (artifacts / name).write_bytes(path.read_bytes())
    if result.returncode == 0:
        for name in ("av.o", "shim.o", "av18.so"):
            cmd = ["otool", "-tvV"] if platform.system() == "Darwin" else ["objdump", "-dr"]
            listing = subprocess.check_output(cmd + [name], cwd=work)
            (artifacts / (name + ".disassembly.gz")).write_bytes(gzip.compress(listing, mtime=0))
    for path in sorted(artifacts.iterdir()):
        entry["evidence"][path.name] = digest(path)
    record()
    if result.returncode or not (work / "COMPLETE").exists():
        raise SystemExit("failed build: " + str(artifacts / "build.log"))
    return entry


with tempfile.TemporaryDirectory() as td:
    builds = []
    for number in (1, 2):
        parent = Path(td) / str(number)
        parent.mkdir()
        builds.append(collect(parent, number))
    for name in ("av18.so", "av.o", "abi.o", "shim.o"):
        if builds[0]["hashes"][name] != builds[1]["hashes"][name]:
            raise SystemExit("different bytes across scratch directories: " + name)
    receipt["qualified"] = True
    record()
