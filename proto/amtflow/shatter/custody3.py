"""Custody of RECORD3 diagnostic/control inputs at the consumers that exist (store, replay viewer).

The class is derived from pinned identity, never from a label. A compact input is a `control` iff its recipe
hash and whole-state digest equal a pin below; the pins come from the RECORD3 receipts, not from the data. A
control is never evidence: this module cannot upgrade anything. Claims of evidence go to zoo3_map.build_input_map,
which refuses while no launch ledger is pinned. Every refusal is an explicit raise (no `assert`), so -O keeps it.
"""
from collections import namedtuple
from contextlib import contextmanager
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import record3

# (recipe sha256, state digest) per case and build, from RECORD3.md "Evidence — 2026-12-12".
PINS = {
    "23e876266c18f732f9791928af29412d556d7b896377fa48a234ee96d6608df3":
        dict(steps=[-1, 0, 40, 80, 120, 160, 200, 240, 249, 250, 252, 256, 260, 264, 268, 272, 276, 280], case="meet", build="cake arm64 py3.14.10 numpy2.5.4",
             state="f069adb692a9ab151d0f295a7be2c9cd1cd03f1b4ad982a991e30a4e2032a2f7"),
    "713c65414aecf159ae3f6d52fbd23fa00f35c314ab06ab4a3ccc2fb21ab17eca":
        dict(steps=[0, 1, 2, 3, 4], case="faces", build="cake arm64 py3.14.10 numpy2.5.4",
             state="13a010aca84f96b9995f2dea1543d868ea190a3642e2e619a4d360b7fc16d5ca"),
    "9a644db6749b8c1f230685dbc0048d56fee236e182c8cab7fa94e94814723945":
        dict(steps=[-1, 0, 40, 80, 120, 160, 200, 240, 249, 250, 252, 256, 260, 264, 268, 272, 276, 280], case="meet", build="tosh x86_64 py3.12.16 numpy2.5.5",
             state="b6559980bb2b0f57f9c3abfd54e270f59200dec5b52bf8c94acbc8d551c2819c"),
    "4e8c0f77f93084e6f6904fac3f793f0432664ed7d5005aaa3b7df24449cb7e71":
        dict(steps=[0, 1, 2, 3, 4], case="faces", build="tosh x86_64 py3.12.16 numpy2.5.5",
             state="13a010aca84f96b9995f2dea1543d868ea190a3642e2e619a4d360b7fc16d5ca"),
}
FILES = ("run.json", "epoch.npz")
Snapshot = namedtuple("Snapshot", "dir custody frames")


def _check(snap, hashes):
    """All checks run on a private directory nobody else can change. Frames are loaded here, never supplied."""
    try:
        raw = json.loads((snap/"run.json").read_bytes())
    except ValueError as exc:
        raise ValueError("custody C2: unreadable recipe") from exc
    if type(raw) is not dict:
        raise ValueError("custody C3: recipe is not an object")
    if (raw.get("kind") == "evidence" or raw.get("synthetic") is False or "generator" in raw
            or str(raw.get("run_id", "")).startswith("e3:")):
        raise ValueError("custody C4: evidence claim on RECORD3 data; only build_input_map may admit evidence")
    claimed = raw.get("sha256")
    pin = PINS.get(claimed) if type(claimed) is str else None
    if pin is None:
        raise ValueError("custody C2: no pin for this recipe or build")
    spec = record3.read_recipe(snap)          # raises if source, build, parameters or bytes changed
    if spec["sha256"] != claimed or spec["case"] != pin["case"]:
        raise ValueError("custody C3: recipe does not match its pin")
    frames = record3.load(snap)
    if sorted(frames) != pin["steps"]:
        raise ValueError("custody C3: sample steps differ from the pin")
    state = record3.digest("".join(record3.state_hash(frames[k]) for k in sorted(frames)).encode())
    if state != pin["state"]:
        raise ValueError("custody C3: state digest differs from the pin")
    return dict(klass="control", evidence=False, case=pin["case"], recipe=claimed, state=state,
                steps=pin["steps"], files=hashes, pin=f"RECORD3.md receipt, {pin['build']}")


@contextmanager
def snapshot(directory):
    """Read each input file exactly once into a private directory, verify THAT, and yield it.

    Consumers must use `.dir`/`.frames`, never the original path again: the custody record (including the sha256 of
    the two files) then describes exactly the bytes consumed, whatever happens to the source afterwards.
    """
    directory = Path(directory)
    if not directory.is_dir() or {p.name for p in directory.iterdir()} != set(FILES):
        raise ValueError("custody C2/C3: expected exactly run.json and epoch.npz")
    blobs = {}
    for name in FILES:
        p = directory/name
        if p.is_symlink() or not p.is_file():
            raise ValueError("custody C2/C3: inputs must be regular files")
        blobs[name] = p.read_bytes()
    with TemporaryDirectory(prefix="custody-") as tmp:
        snap = Path(tmp)
        for name, data in blobs.items():
            (snap/name).write_bytes(data)
        hashes = {n: record3.digest(b) for n, b in blobs.items()}
        yield Snapshot(snap, _check(snap, hashes), record3.load(snap))


def verify(directory):
    """Custody record of a compact input, or ValueError naming the failed rule. Takes no caller-supplied state."""
    with snapshot(directory) as snap:
        return snap.custody
