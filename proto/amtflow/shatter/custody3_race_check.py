"""Fault injection for custody consistency: does a pinned receipt describe the bytes actually consumed?

Deterministic: the source files are changed from a hook that runs right after a read, never by timing.
Scratch data only. Must hold under -O. Run (tosh, nice, one thread, lane amt-custody):
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 \
    nice -n 15 ilk-python [-O|-OO] -B custody3_race_check.py
Each scenario prints REPRODUCED (a discrepancy: custody or a receipt claims something the consumed bytes are not) or
HELD. The frozen expectation after the fix is HELD everywhere.
"""
from hashlib import sha256
import json
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1]/"amtstream"/"replay")]
import custody3  # noqa: E402
import record3  # noqa: E402
from record3_check import faces  # noqa: E402
from store3 import Evidence, Store  # noqa: E402
import reconstruct  # noqa: E402

RESULTS = []


def report(name, reproduced, extra=""):
    RESULTS.append((name, reproduced))
    print(("REPRODUCED " if reproduced else "HELD       ") + name, extra, flush=True)


def make_faces(root, name, mutate=None):
    spec = record3.recipe("faces")
    frames = faces(spec)
    if mutate:
        frames = mutate(frames)
    record3.record(root/name, spec, frames)
    return root/name


def sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def altered(f):
    f = dict(f); f[2] = dict(f[2], v=f[2]["v"]*(1+1e-8)); return f


def after_first_load(mutate):
    """record3.load wrapper: run `mutate` once, right after the first load returns."""
    real, fired = record3.load, []

    def load(directory):
        out = real(directory)
        if not fired:
            fired.append(1)
            mutate()
        return out
    return load


def main(work):
    work.mkdir()
    good = make_faces(work, "good")
    evil = make_faces(work, "evil", altered)
    pin_state = custody3.PINS[json.loads((good/"run.json").read_bytes())["sha256"]]["state"]

    # S1 store: source epoch swapped for an altered one after the store loaded it, before it copies it.
    src = work/"s1-src"; shutil.copytree(good, src)
    store = Store(work/"s1-store", "tosh", unit=10**6)
    swap = lambda: shutil.copyfile(evil/"epoch.npz", src/"epoch.npz")
    with patch.object(record3, "load", after_first_load(swap)):
        try:
            key = store.add(src, Evidence("x", .5))
        except ValueError as exc:
            report("S1 store: source changed between load and copy", False, f"refused: {exc}"[:90])
        else:
            kept = store.tiers[2]/key/"epoch.npz"
            mismatch = sha(kept) != sha(good/"epoch.npz")
            report("S1 store: source changed between load and copy", mismatch,
                   f"receipt state==pin {store.receipt(key)['state'] == pin_state}; stored epoch is the "
                   f"{'ALTERED' if mismatch else 'verified'} one")

    # S2 viewer: same swap between custody verification and reconstruction.
    src = work/"s2-src"; shutil.copytree(good, src)
    swap = lambda: shutil.copyfile(evil/"epoch.npz", src/"epoch.npz")
    with patch.object(record3, "load", after_first_load(swap)):
        try:
            r = reconstruct.reconstruct(src, work/"s2-out", "stored")
        except ValueError as exc:
            report("S2 viewer: source changed between verify and reconstruct", False, f"refused: {exc}"[:90])
        else:
            run = json.loads((work/"s2-out"/r["run"]/"run.json").read_text())
            inp = [json.loads(l) for l in (work/"s2-out"/r["run"]/"records.jsonl").read_text().splitlines()
                   if '"name": "input"' in l or '"name":"input"' in l][0]["data"]
            bad = run["custody"]["state"] != inp["state_digest"] or inp["state_digest"] != pin_state
            report("S2 viewer: source changed between verify and reconstruct", bad,
                   f"custody.state==pin {run['custody']['state'] == pin_state}; reconstructed state==pin {inp['state_digest'] == pin_state}")

    # S3 verify(frames=...) trusts the caller's frames.
    try:
        c = custody3.verify(evil, record3.load(good))
        report("S3 verify trusts caller-supplied frames", True, f"accepted altered directory as {c['klass']}")
    except TypeError:
        report("S3 verify trusts caller-supplied frames", False, "frames parameter no longer exists")
    except ValueError as exc:
        report("S3 verify trusts caller-supplied frames", False, f"refused: {exc}"[:80])

    # S4 renumbering: relabel step keys inside the epoch; none may be accepted as the pinned control.
    def renumber(name, fn):
        d = work/name; shutil.copytree(good, d)
        with np.load(good/"epoch.npz", allow_pickle=False) as z:
            data = {k: z[k] for k in z.files}
        out = fn(data)
        np.savez_compressed(d/"epoch.npz", **out)
        try:
            custody3.verify(d)
            return True
        except (ValueError, KeyError):
            return False
    def shift(data):
        out = {"recipe": data["recipe"], "steps": data["steps"]+10}
        out.update({f"{int(k.split('/')[0])+10}/{k.split('/')[1]}": v for k, v in data.items() if "/" in k})
        return out
    def swap_payload(data):
        out = dict(data)
        for k in data:
            if k.startswith("2/"):
                out["3/"+k[2:]], out[k] = data[k], data.get("3/"+k[2:], data[k])
        return out
    def steps_only(data):
        return dict(data, steps=data["steps"][::-1].copy())
    def dup_rename(data):   # keep states, change which step index the first sample claims
        out = dict(data); out["steps"] = np.array([0, 1, 2, 3, 5]); out.update({"5/"+k[2:]: v for k, v in data.items() if k.startswith("4/")})
        out = {k: v for k, v in out.items() if not k.startswith("4/")}
        return out
    for name, fn in (("shifted steps", shift), ("swapped sample payloads", swap_payload), ("reversed step list", steps_only), ("last step renamed", dup_rename)):
        report(f"S4 renumbering: {name}", renumber("s4-"+name.replace(" ", "-"), fn), "accepted as pinned" )

    # S5 a symlinked input is refused rather than followed (the target could change after the read)
    d = work/"s5"; shutil.copytree(good, d); (d/"epoch.npz").unlink(); (d/"epoch.npz").symlink_to(good/"epoch.npz")
    try:
        custody3.verify(d)
        report("S5 symlinked input", True, "accepted")
    except ValueError as exc:
        report("S5 symlinked input", False, f"refused: {exc}"[:80])

    bad = [n for n, r in RESULTS if r]
    print("optimized" if not __debug__ else "normal", "mode;", "REPRODUCED:" if bad else "RESULT ALL HELD", bad)
    return 1 if bad else 0


if __name__ == "__main__":
    with TemporaryDirectory(prefix="custody3-race-") as tmp:
        sys.exit(main(Path(tmp)/"w"))
