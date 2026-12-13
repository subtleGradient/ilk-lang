"""Scaled pressure tests. Only fresh TemporaryDirectory stores; no path arguments."""
from hashlib import sha256
import json
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

import numpy as np

import record3
from record3_check import faces, from_meet
from store3 import CAPS, Evidence, Store, amtstream, byte_count, fingerprint, flag, preview


def regenerate(directory):
    spec = record3.read_recipe(directory)
    if spec["case"] == "faces":
        return faces(spec)
    samples, result, _ = from_meet(spec, True)
    short, first, _ = from_meet(spec, False)
    assert first["trigger"] == result["trigger"] and first["stop"] == result["stop"] == "separated"
    step = max(short)
    samples[step] = dict(short[step], heat=np.asarray(first["heat"]))
    return samples


def refused(exception, fn, *args):
    try:
        fn(*args)
    except exception:
        return
    raise AssertionError(f"expected {exception.__name__} from {fn}")


def flags():
    e = Evidence("opening", .5)
    assert flag(e, [e]*2) == "rare" and flag(e, [e]*3) is None
    pair = Evidence("opening", .5, collision=("a", "b"))
    reverse = Evidence("opening", .5, collision=("b", "a"))
    assert flag(pair, [reverse]*4) == "collision" and flag(pair, [reverse]*5) is None
    debug = Evidence("opening", .5, unexplained=True)
    assert flag(debug, [debug]*19) == "books" and flag(debug, [debug]*20) is None
    kill = Evidence("opening", .5, razor="E1", citation="kill")
    near = Evidence("opening", .5, razor="E1", citation="nearest")
    assert flag(near, [kill]) == "protected"
    refused(ValueError, flag, kill, [kill, near])
    refused(ValueError, Evidence, "opening", 0)


def check_mesh(directory, expected, nverts, nfaces):
    run = amtstream.open_run(directory/"traces")
    samples = run.records("mesh")
    assert not run.verify() and len(samples) == expected
    assert sum("faces" in r.meta["parts"] for r in samples) == 1
    h = sha256()
    for r in samples:
        m = r.mesh()
        assert set(m) == {"verts", "faces", "attrs"}
        assert m["verts"].shape == m["attrs"].shape == (nverts, 3)
        assert m["faces"].shape == (nfaces, 3)
        assert len(np.unique(m["faces"])) == nverts
        for key in ("verts", "faces", "attrs"):
            h.update(m[key].tobytes())
    if nverts == 32:  # all eight tets are untied, including their coincident outer corners
        touch = samples[2].mesh()
        assert samples[2].step == 3 and len(np.unique(touch["verts"], axis=0)) == 7
        assert len(np.unique(samples[3].mesh()["verts"], axis=0)) == 14
    runtime = shutil.which("node") or shutil.which("bun")
    if runtime:
        subprocess.run([runtime, Path(__file__).with_name("store3_mesh.mjs"), run.dir,
                        h.hexdigest()], check=True)
    else:
        print("JS mesh: no node/bun in lane PATH")


def settle(store, order):
    before = store.usage()
    preserved = {k: fingerprint(store.tiers[t]/k) for k, (t, e) in store.entries.items()
                 if k not in order}
    permanent = fingerprint(store.t0)
    store.settle()
    log = [json.loads(line) for line in store.log.read_text().splitlines()]
    assert [row["key"] for row in log] == order
    for row in log:
        k, tier = row["key"], row["tier"]
        assert row["recipe"] == store.receipt(k)["recipe"]
        assert not (store.tiers[tier]/k).exists() and (store.tiers[tier-1]/k).exists()
    for k, files in preserved.items():
        assert fingerprint(store.tiers[store.entries[k][0]]/k) == files
    assert permanent.items() <= fingerprint(store.t0).items()
    after = store.usage()
    assert after[0] <= store.archive_limit
    for i in (1, 2):
        assert before[i] <= store.caps[i] and after[i]*100 <= 85*store.caps[i]
    print(dict(caps=store.caps, before=before, after=after, evicted=order))


def full_pressure(root, meet, face):
    store = Store(root/"full", "tosh", unit=124_000)
    # Labelled replicas test ranking, not independent evidence. These three
    # are the first examples; all lower-surprise protected entries must stay.
    keys = [store.add(meet, Evidence("gap", p)) for p in (.95, .1, .999)]
    for pin in (dict(block="fresh", judgement=True), dict(block="holdout"),
                dict(control=True), dict(gate="G1"), dict(irreplaceable=True)):
        store.add(meet, Evidence("gap", 1., labelled_copy=True, **pin))
    # A small payload with a more likely outcome still has MORE bits per GB.
    store.add(face, Evidence("small", .9999))
    store.add(face, Evidence("small", 1., failure="synthetic: unresolved at step 3"))
    store.add(face, Evidence("only", 1.))
    store.add(face, Evidence("small", 1., razor="E1", citation="kill"))
    store.add(face, Evidence("small", 1., razor="E1", citation="nearest"))
    refused(BufferError, store.add, meet, Evidence("other", .2))
    settle(store, [keys[2], keys[0]])
    check_mesh(store.tiers[1]/keys[2], 9, 5, 6)
    assert store.receipt("000004")["evidence"]["block"] == "holdout"
    assert store.receipt("000009")["evidence"]["failure"]


def preview_pressure(root, meet, face):
    # Three small full examples of the same test outcome make subsequent
    # unflagged runs T1. Scale the cap to hold exactly three previews plus 2%.
    sizing = root/"sizing"
    preview(sizing, record3.read_recipe(meet), record3.load(meet))
    store = Store(root/"working", "cake", unit=byte_count(sizing)*306//500)
    for _ in range(3):
        store.add(face, Evidence("opening", .5))
    keys = [store.add(meet, Evidence("opening", p)) for p in (.1, .99, .2)]
    victim = keys[1]
    settle(store, [victim])
    # Only T0 remains. The generator gets no reference frames or source path.
    frames = regenerate(store.t0/victim)
    store.verify_replay(victim, frames)
    print("T0 replay exact:", store.receipt(victim)["state"])
    frames[250]["heat"] = np.asarray(0.)
    refused(ValueError, store.verify_replay, victim, frames)


def pressure_stop(root, face):
    cost = (face/"epoch.npz").stat().st_size
    store = Store(root/"pinned", "cake", unit=cost//5+1)
    store.add(face, Evidence("only", 1.))
    before = fingerprint(store.root)
    refused(BufferError, store.settle)
    refused(BufferError, store.add, face, Evidence("full", .1))
    refused(FileExistsError, Store, store.root, "cake")
    assert fingerprint(store.root) == before
    tiny = Store(root/"tiny", "tosh", unit=1)
    refused(BufferError, tiny.add, face, Evidence("failure", 1., failure="test"))
    assert tiny.usage() == (0, 0, 0)


def check(root):
    assert sum(CAPS["tosh"]) == 400 and sum(CAPS["cake"]) == 10
    flags()
    meet, face = root/"meet", root/"face"
    fs = record3.recipe("faces")
    record3.record(face, fs, faces(fs))
    preview(root/"split", fs, record3.load(face))
    check_mesh(root/"split", 4, 32, 24)
    pressure_stop(root, face)
    ms = record3.recipe("meet")
    seed = root/"recipe"
    seed.mkdir()
    (seed/"run.json").write_bytes(record3.canonical(ms))
    record3.record(meet, ms, regenerate(seed))
    originals = fingerprint(meet), fingerprint(face)
    full_pressure(root, meet, face)
    preview_pressure(root, meet, face)
    assert originals == (fingerprint(meet), fingerprint(face))
    print("PASS: STORE3")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("checks need assertions")
    with TemporaryDirectory(prefix="store3-") as tmp:
        check(Path(tmp))
