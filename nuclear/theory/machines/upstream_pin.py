#!/usr/bin/env python3
"""Where to read a pinned upstream file when repos/asymmetric-tensor has moved on.

`path("trefoil_05_supernucleon_periodic_ladder.py")` returns, for the 03af72a pin:
  1. the vendored file under repos/asymmetric-tensor/Nuclear Geometry/, if its sha256 is the pin's;
  2. otherwise the pinned copy under nuclear/upstream-pins/03af72a/Nuclear Geometry/, after checking its sha256.
     If the copy is missing and git is available, it is first written from `git show COMMIT:PATH`.

The copies are tracked because tools/ilk-remote never sends .git, so a remote host has no other way to see the
pin. They are byte-identical to blobs already in history (`git rev-parse COMMIT:PATH` = BLOB below), so git
stores them once. Regenerate or check them with:

    python3 nuclear/theory/machines/upstream_pin.py [--check]

COMMIT is a lane/nuclear commit whose tree holds upstream 03af72a: 39e97a1, the last commit before the
22b2b43 subtree pull, after the 2026-12-08 history rewrite (old 4b3d387; see
nuclear/decision-records/history-rewrite-2026-12-08.md). If history is rewritten again, the blob ids still find
the content (`git cat-file blob BLOB`), which is tried first.
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
VENDORED = ROOT / "repos/asymmetric-tensor/Nuclear Geometry"
SUB = "repos/asymmetric-tensor/Nuclear Geometry"

PINS = {
    "03af72a": {
        "commit": "39e97a1",
        "files": {  # name: (sha256, git blob id)
            "trefoil_00_build_step12_bank.py":
                ("ab554c72c8e4728187c83c03c342c331822bdc17851225acc9600f297a986b5f", "bd10c93ef39db5f63595cfdf67346d70d1bce52b"),
            "trefoil_01_part1_hadron_and_static_suite.py":
                ("d5a0761088abe17581c13d42398a50de2557b8405518cef5bf5ed27525474062", "9fe60fac5123732e318d3613c92be69a2d660566"),
            "trefoil_02_static_cuts_and_scission_paths.py":
                ("bcdfa3e43f26b18a6570c176eb1459db08f6ea0fb656270693d6a9013b0733fe", "1d8dfc86e6851e9da76f520f39ee93c5f20d0129"),
            "trefoil_03_part2_fewbody_quantum_a1_to_a5.py":
                ("6cdebff4e825d0caae28c0acb7830b6dbe7b209b3e99e884c962ec2b550fdd6a", "8b1e24477d65410d187899463fd581ae05f34f0a"),
            "trefoil_04_part2_quantum_gcm_z3_to_z7.py":
                ("7d8d41dd90788d25c5709f00ed635a2996aa0190c2a3ebb18595f24c7285582f", "3c0ab6bf93be23313fb008c2746f54343e50efaf"),
            "trefoil_05_supernucleon_periodic_ladder.py":
                ("f49585c12193a5d1c3b29949edcc0bf976c6e8d425407f8e97ee23587b0b94ff", "042c5e585be73882750bbcd95e5bfffa6e0cf494"),
            "trefoil_05_Output.txt":
                ("798a9eb06bb519a5f000ea906bb9145a4ea247da560e888e17d9703f204d9953", "e6a8c303f41bb926d71279ca3838d5670a91d68c"),
        },
    },
    "22b2b43": {
        "commit": "a6512cc",
        "files": {
            "trefoil_04_part2_quantum_gcm_z3_to_z7.py":
                ("ed539203bbdc705be709006c1ed7de5b66aadbf9d23dcb0d2e2447221c18e45a", "f35f8c74211b771d51ddbe0ee1309a978bc1cfe0"),
        },
    },
}


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def pin_dir(pin="03af72a"):
    """The directory holding the pin's copies (pass it as --ng to drivers that take a Nuclear Geometry dir)."""
    return ROOT / "nuclear/upstream-pins" / pin / "Nuclear Geometry"


def _from_git(pin, name):
    sha, blob = PINS[pin]["files"][name]
    for args in (["cat-file", "blob", blob], ["show", f"{PINS[pin]['commit']}:{SUB}/{name}"]):
        try:
            data = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, check=True).stdout
        except (OSError, subprocess.CalledProcessError):
            continue
        if hashlib.sha256(data).hexdigest() == sha:
            return data
    return None


def path(name, pin="03af72a"):
    """Path of `name` (a file in Nuclear Geometry/) exactly as it was at `pin`; SystemExit if unavailable."""
    sha, _ = PINS[pin]["files"][name]
    vendored = VENDORED / name
    if vendored.exists() and _sha(vendored) == sha:
        return vendored
    copy = pin_dir(pin) / name
    if not copy.exists():
        data = _from_git(pin, name)
        if data is None:
            raise SystemExit(f"{name} @ {pin}: vendored copy is not the pin, no pinned copy at {copy}, and git "
                             f"cannot provide it (run upstream_pin.py where the repository is)")
        copy.parent.mkdir(parents=True, exist_ok=True)
        copy.write_bytes(data)
    if _sha(copy) != sha:
        raise SystemExit(f"{copy}: sha256 {_sha(copy)} != pinned {sha} ({pin})")
    return copy


def main(argv):
    bad = 0
    for pin, spec in PINS.items():
        for name in spec["files"]:
            copy = pin_dir(pin) / name
            if "--check" in argv:
                ok = copy.exists() and _sha(copy) == spec["files"][name][0]
                bad += not ok
                print(f"{'ok ' if ok else 'BAD'} {pin} {name}")
            else:
                data = _from_git(pin, name)
                if data is None:
                    raise SystemExit(f"git cannot provide {name} @ {pin}")
                copy.parent.mkdir(parents=True, exist_ok=True)
                copy.write_bytes(data)
                print(pin, name, "->", copy.relative_to(ROOT))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
