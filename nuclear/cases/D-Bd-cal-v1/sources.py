"""Pinned inputs. Never import the executable upstream suite."""
import ast
import base64
import difflib
import hashlib
import subprocess
import tempfile
import zlib
from pathlib import Path

CASE = Path(__file__).resolve().parent
ROOT = CASE.parents[2]
M03 = ROOT / "repos/asymmetric-tensor/Nuclear Geometry/trefoil_03_part2_fewbody_quantum_a1_to_a5.py"
M03_SHA = "6cdebff4e825d0caae28c0acb7830b6dbe7b209b3e99e884c962ec2b550fdd6a"
BANK_SHA = "3badc1f24c8b44eeef5b2770a6fdb28dffbc44be23ab2913b80d5f23531d6301"
AV_URL = "https://www.phy.anl.gov/theory/research/av18/av18pot.f"
AV_SHA = "5afca12695a8899b58f88144b209ce0cacc624b58dc674d7579ecce9f2cc9675"
REFS = ROOT / "nuclear/data/refs.toml"
REF_SHA = "302d24d7a224632a65f36f6aae101e74edcfe883fd784f496d74c6a5da98fe23"
BOOT_INPUTS = ("build.sh", "cake.sh", "tosh.sh", "abi.f90", "shim.c", "sanity.c", "audit.py")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def extract():
    raw = M03.read_bytes()
    require(sha(raw) == M03_SHA, "unexpected cb149d3 M03 bytes")
    lines = raw.decode().splitlines(True)

    def take(a, b):
        return "".join(lines[a-1:b])

    # Omit the unused singlet potential (280), keep the midpoint endpoint
    # conventions and source BLAS matvec. Do not execute a source entry point.
    bank = zlib.decompress(base64.b85decode(ast.literal_eval(take(71, 112).split("=", 1)[1].strip())))
    require(len(bank) == 385 * 8 and sha(bank) == BANK_SHA, "M03 bank mismatch")
    text = ("import base64, zlib\nimport numpy as np\n" + take(43, 43) + take(46, 46)
            + take(48, 48) + take(50, 50) + take(71, 135) + take(228, 229)
            + "\ndef assemble():\n    _, betas, al5, fits, sog = unpack_step12_bank()\n"
            + take(274, 279) + take(282, 302) + "    return ab\n")
    diff = "".join(difflib.unified_diff(lines, text.splitlines(True), "M03", "extracted.py"))
    return text, bank, sha(diff.encode())


def fetch_av(dest):
    # Some vintages of the ANL server reject urllib's default UA (403).
    raw = subprocess.check_output(["curl", "--fail", "--silent", "--show-error", "--location",
                                   "--proto", "=https", "--proto-redir", "=https", "--max-time", "25",
                                   "--max-filesize", "19939", AV_URL], timeout=30)
    require(len(raw) == 19939 and sha(raw) == AV_SHA, "ANL vintage/digest mismatch")
    dest.write_bytes(raw)


def implementation():
    files = [CASE/name for name in (
        "contract.md","registration-v2.md","sources.py","control.py","evidence.py","watch.py","worker.py",
        "replay.sh","stages.py","audit_v2.py","forward.py","mass.py","av_interval.py","grade.py",
        "interval.hpp","verify.cpp","header-bootstrap/build-cake.sh","strict-forward/build.sh",
        "strict-forward/primary.cpp","strict-forward/run.py")]
    files.extend(CASE/"fortran-bootstrap"/name for name in BOOT_INPUTS)
    files.extend([ROOT / "log/2026/12/2026-12-06-astrapair-gan-deuteron-pilot/FINAL.md",
                  ROOT / "nuclear/policy/score.py"])
    return {str(p.relative_to(ROOT)): sha(p.read_bytes()) for p in files}


if __name__ == "__main__":
    import json
    import sys
    text, bank, diff = extract()
    require(sha(REFS.read_bytes()) == REF_SHA, "reference edition mismatch")
    with tempfile.TemporaryDirectory() as td:
        if "--av" in sys.argv:
            fetch_av(Path(td) / "av18pot.f")
    print(json.dumps(dict(m03=M03_SHA, bank=sha(bank), extraction_diff=diff,
                          av18=AV_SHA if "--av" in sys.argv else None, refs=REF_SHA)))
