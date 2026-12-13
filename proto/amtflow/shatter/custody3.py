"""Custody of RECORD3 diagnostic/control inputs at the consumers that exist (store, replay viewer).

The class is derived from pinned identity, never from a label. A compact input is a `control` iff its recipe
hash and whole-state digest equal a pin below; the pins come from the RECORD3 receipts, not from the data. A
control is never evidence: this module cannot upgrade anything. Claims of evidence go to zoo3_map.build_input_map,
which refuses while no launch ledger is pinned. Every refusal is an explicit raise (no `assert`), so -O keeps it.
"""
import json
from pathlib import Path

import record3

# (recipe sha256, state digest) per case and build, from RECORD3.md "Evidence — 2026-12-12".
PINS = {
    "23e876266c18f732f9791928af29412d556d7b896377fa48a234ee96d6608df3":
        dict(case="meet", build="cake arm64 py3.14.10 numpy2.5.4",
             state="f069adb692a9ab151d0f295a7be2c9cd1cd03f1b4ad982a991e30a4e2032a2f7"),
    "713c65414aecf159ae3f6d52fbd23fa00f35c314ab06ab4a3ccc2fb21ab17eca":
        dict(case="faces", build="cake arm64 py3.14.10 numpy2.5.4",
             state="13a010aca84f96b9995f2dea1543d868ea190a3642e2e619a4d360b7fc16d5ca"),
    "9a644db6749b8c1f230685dbc0048d56fee236e182c8cab7fa94e94814723945":
        dict(case="meet", build="tosh x86_64 py3.12.16 numpy2.5.5",
             state="b6559980bb2b0f57f9c3abfd54e270f59200dec5b52bf8c94acbc8d551c2819c"),
    "4e8c0f77f93084e6f6904fac3f793f0432664ed7d5005aaa3b7df24449cb7e71":
        dict(case="faces", build="tosh x86_64 py3.12.16 numpy2.5.5",
             state="13a010aca84f96b9995f2dea1543d868ea190a3642e2e619a4d360b7fc16d5ca"),
}
FILES = {"run.json", "epoch.npz"}


def verify(directory, frames=None):
    """Return the custody record of a compact input, or raise ValueError saying which rule failed."""
    directory = Path(directory)
    if not directory.is_dir() or {p.name for p in directory.iterdir()} != FILES:
        raise ValueError("custody C2/C3: expected exactly run.json and epoch.npz")
    try:
        raw = json.loads((directory/"run.json").read_bytes())
    except (OSError, ValueError) as exc:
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
    spec = record3.read_recipe(directory)          # raises if source, build, parameters or bytes changed
    if spec["sha256"] != claimed or spec["case"] != pin["case"]:
        raise ValueError("custody C3: recipe does not match its pin")
    frames = record3.load(directory) if frames is None else frames
    state = record3.digest("".join(record3.state_hash(frames[k]) for k in sorted(frames)).encode())
    if state != pin["state"]:
        raise ValueError("custody C3: state digest differs from the pin")
    return dict(klass="control", evidence=False, case=pin["case"], recipe=claimed, state=state,
                pin=f"RECORD3.md receipt, {pin['build']}")
