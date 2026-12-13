"""Custody checks for the frozen contract in .tasks/task-shatter-custody.md. No `assert`: they must hold under -O.

  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 \
    nice -n 15 python3 [-O|-OO] -B custody3_check.py       (tosh: the pins cover its build; scratch data only)
"""
import ast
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
import ensemble3  # noqa: E402
import record3  # noqa: E402
from record3_check import faces  # noqa: E402
from store3 import Evidence, Store, fingerprint  # noqa: E402
from store3_check import regenerate  # noqa: E402
from zoo3 import Fixture  # noqa: E402
from zoo3_map import build_input_map  # noqa: E402
import reconstruct  # noqa: E402

FAILS = []


def ok(cond, name, extra=""):
    print(("PASS " if cond else "FAIL ") + name, extra, flush=True)
    if not cond:
        FAILS.append(name)


def refuses(fn, pattern, name):
    try:
        fn()
    except ValueError as exc:
        ok(pattern in str(exc), name, f"[{exc}]"[:140])
    except Exception as exc:   # a different failure type is still a refusal, but name it
        ok(False, name, f"wrong exception {type(exc).__name__}: {exc}")
    else:
        ok(False, name, "ACCEPTED")


def make(root, name, case, mutate=None):
    d = root/name
    spec = record3.recipe(case)
    if case == "faces":
        frames = faces(spec)
    else:
        seed = root/(name+"-seed")
        seed.mkdir()
        (seed/"run.json").write_bytes(record3.canonical(spec))
        frames = regenerate(seed)
    if mutate:
        frames = mutate(frames)
    record3.record(d, spec, frames)
    return d


def bad_inputs(root, good):
    """name -> (directory, expected rule). Built once; every consumer must refuse each."""
    out = {}
    def copy(name):
        d = root/name
        shutil.copytree(good, d)
        return d
    out["nonexistent"] = (root/"nothing", "C2/C3")
    d = copy("no-epoch"); (d/"epoch.npz").unlink(); out["no epoch"] = (d, "C2/C3")
    d = copy("no-recipe"); (d/"run.json").unlink(); out["no recipe"] = (d, "C2/C3")
    d = copy("garbage"); (d/"run.json").write_bytes(b"{"); out["unreadable recipe"] = (d, "C2: unreadable")
    d = copy("extra-file"); (d/"notes.txt").write_text("x"); out["extra file"] = (d, "C2/C3")
    d = copy("wrong-sha"); r = json.loads((d/"run.json").read_bytes()); r["sha256"] = "0"*64
    (d/"run.json").write_bytes(json.dumps(r).encode()); out["unpinned recipe hash"] = (d, "C2: no pin")
    d = copy("edited-param"); r = json.loads((d/"run.json").read_bytes()); r["end"] = 5.
    (d/"run.json").write_bytes(json.dumps(r).encode()); out["edited parameter, old hash"] = (d, "")
    d = copy("evidence-label"); r = json.loads((d/"run.json").read_bytes()); r.update(kind="evidence", synthetic=False)
    (d/"run.json").write_bytes(json.dumps(r).encode()); out["evidence relabel"] = (d, "C4")
    d = copy("e3-label"); r = json.loads((d/"run.json").read_bytes()); r.update(generator=ensemble3.VERSION, run_id="e3:"+"a"*64)
    (d/"run.json").write_bytes(json.dumps(r).encode()); out["E3 relabel"] = (d, "C4")
    meet = make(root, "meet-for-swap", "meet")
    d = copy("swapped-epoch"); shutil.copyfile(meet/"epoch.npz", d/"epoch.npz"); out["epoch of another recipe"] = (d, "")
    def alter(f): f = dict(f); f[2] = dict(f[2], v=f[2]["v"]*(1+1e-8)); return f
    def drop(f): f = dict(f); del f[4]; return f
    def extra(f): f = dict(f); f[5] = dict(f[4], time=np.asarray(5.)); return f
    for label, mut in (("altered sample", alter), ("dropped sample", drop), ("extra sample", extra)):
        out[label] = (make(root, label.replace(" ", "-"), "faces", mut), "C3: state digest")
    return out, meet


def consumers(root, bad, store_root):
    """Run each bad input through the store and the viewer; return the names that were ACCEPTED."""
    accepted = []
    for name, (d, _) in bad.items():
        for label, fn in (("store", lambda: Store(store_root/f"s-{len(accepted)}-{name.replace(' ', '_')}", "tosh", unit=10**6)
                           .add(d, Evidence("x", .5))),
                          ("viewer", lambda: reconstruct.reconstruct(d, store_root/"viewer-out", "stored"))):
            try:
                fn()
                accepted.append(f"{label}: {name}")
            except (ValueError, OSError, KeyError):
                pass
    return accepted


def main(work):
    work.mkdir()
    good = make(work, "faces-good", "faces")
    meet_good = make(work, "meet-good", "meet")
    # 1. positive: both pinned controls, class derived
    for d, case in ((good, "faces"), (meet_good, "meet")):
        c = custody3.verify(d)
        ok(c["klass"] == "control" and c["evidence"] is False and c["case"] == case, f"{case}: pinned control, evidence false", c["recipe"][:12])
    # 2-3. missing / inconsistent / relabelled: named reasons
    bad, _meet = bad_inputs(work, good)
    for name, (d, rule) in bad.items():
        if rule and rule != "C2/C3":
            refuses(lambda d=d: custody3.verify(d), rule, f"refused: {name}")
        else:
            refuses(lambda d=d: custody3.verify(d), "" if not rule else "custody C", f"refused: {name}")
    with patch.object(custody3, "PINS", {}):
        refuses(lambda: custody3.verify(good), "C2: no pin", "refused: valid input of an unpinned build")
    # 4. store: relabel as evidence, claims, unchanged bytes, receipt
    s = Store(work/"store", "tosh", unit=10**6)
    before = fingerprint(s.root)
    for label, ev in (("fresh judgement", Evidence("x", .5, block="fresh", judgement=True)), ("holdout", Evidence("x", .5, block="holdout"))):
        refuses(lambda ev=ev: s.add(good, ev), "C4", f"store refuses control relabelled {label}")
    ok(fingerprint(s.root) == before and not s.entries, "refusals leave the store byte-identical")
    key = s.add(good, Evidence("x", .5, block="fresh", judgement=True, labelled_copy=True))
    rc = s.receipt(key)
    ok(rc["custody"]["klass"] == "control" and rc["custody"]["evidence"] is False and rc["evidence"]["labelled_copy"], "receipt carries custody and the labelled-copy declaration")
    k2 = s.add(meet_good, Evidence("y", .5))
    ok(s.receipt(k2)["custody"]["case"] == "meet", "plain control admitted with custody recorded")
    # 5. all bad inputs: neither consumer accepts any
    accepted = consumers(work, bad, work)
    ok(not accepted, "no consumer (store, viewer) accepts any bad input", str(accepted))
    # viewer: good input carries custody
    r = reconstruct.reconstruct(good, work/"viewer-ok", "stored")
    run_meta = json.loads((work/"viewer-ok"/r["run"]/"run.json").read_text())
    ok(run_meta["custody"]["klass"] == "control" and run_meta["custody"]["evidence"] is False, "viewer run records custody")
    info = reconstruct.archive_info(work/"extra-file")
    ok(info["readable"] is False and "custody" in info["why"], "viewer lists an input without custody as unreadable")
    # 6. evidence path: RECORD3 data relabelled as E3 evidence meets the existing consumer
    forged = dict(Fixture("ring").recipe, kind="evidence", synthetic=False, generator=ensemble3.VERSION, run_id="e3:"+"b"*64)
    refuses(lambda: build_input_map({forged["run_id"]: forged}, [dict(forged)], ledger=None, contents={}), "no trusted", "build_input_map refuses relabelled data without a pinned ledger")
    ok(custody3.PINS and not __import__("zoo3_map")._TRUSTED_LEDGERS, "no trusted evidence ledger exists: nothing here can become evidence")
    # 7. -O safety: no assert statements on the gate path; negative control
    for f in ("custody3.py", "zoo3_map.py", "ensemble3.py", "store3.py", "record3.py", "../../amtstream/replay/reconstruct.py"):
        tree = ast.parse((HERE/f).read_text())
        ok(not any(isinstance(n, ast.Assert) for n in ast.walk(tree)), f"no assert statements in {Path(f).name}")
    stub = lambda directory, frames=None: dict(klass="control", evidence=False, case="faces", recipe="0"*64, state="0"*64, pin="stub")
    (work/"neg").mkdir()
    only_custody = {k: v for k, v in bad.items() if k in ("altered sample", "dropped sample", "extra sample")}
    with patch.object(custody3, "verify", stub):   # these load fine; only the pinned digest can refuse them
        leaked = consumers(work, only_custody, work/"neg")
    ok(len(leaked) == 2*len(only_custody), "negative control: with the gate disabled both consumers accept every digest-only input", str(leaked)[:100])
    print("optimized" if not __debug__ else "normal", "mode;", "RESULT", "FAIL %d" % len(FAILS) if FAILS else "ALL PASS")
    return 1 if FAILS else 0


if __name__ == "__main__":
    with TemporaryDirectory(prefix="custody3-") as tmp:
        sys.exit(main(Path(tmp)/"w"))
