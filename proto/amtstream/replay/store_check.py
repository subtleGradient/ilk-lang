"""Store -> viewer path with a flagged diagnostic run, in a disposable directory on tosh (nice, one thread):

  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 \
    nice -n 15 python3 -B store_check.py WORKDIR      # WORKDIR must not exist; no live data is read or written

1. record the MEET diagnostic and flag it (failure + control, pre-run probability .5);
2. ingest it with replicas into a scaled store until T2 passes its watermark; settle (eviction by the store's rule);
3. resolve the flagged key (T2) and the two demoted keys (regenerated from T0) into viewer archives;
4. reconstruct each in every viewer mode and compare with the reconstruction of the original run: recipe hash,
   state digest, and the sha256 of every chunk of every record;
5. leave WORKDIR/web/{archive -> ../archive, expect.json} for store_check.sh's browser step.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE)]
import reconstruct as rec  # noqa: E402
import amtstream  # noqa: E402
import record3  # noqa: E402
from store3 import Evidence, Store, fingerprint  # noqa: E402
from store3_check import regenerate  # noqa: E402
from store_resolve import resolve  # noqa: E402

fails = []


def ok(c, name, extra=""):
    print(("PASS " if c else "FAIL ") + name, extra, flush=True)
    if not c:
        fails.append(name)


def chunks(run):
    """(kind, name, step, part) -> sha256 of every stored chunk; times and wall clocks excluded on purpose."""
    return {(r.meta["kind"], r.meta["name"], r.meta["step"], p): v["sha256"]
            for r in run.records() for p, v in r.meta["parts"].items()}


def main(work):
    work.mkdir()
    orig = work/"original"
    ms = record3.recipe("meet")
    seed = work/"seed"
    seed.mkdir()
    (seed/"run.json").write_bytes(record3.canonical(ms))
    record3.record(orig, ms, regenerate(seed))
    original_prints = fingerprint(orig)
    flagged = Evidence("diagnostic", .5, control=True, irreplaceable=True,
                       failure="diagnostic: MEET opening failed causality (MEET-CAUSAL); engineering control")
    store = Store(work/"store", "tosh", unit=124_000)
    # replicas are labelled copies: they test ranking and caps, not independent evidence
    rare = [store.add(orig, Evidence("gap", p)) for p in (.95, .1, .999)]
    fk = store.add(orig, flagged)
    for pin in (dict(block="fresh", judgement=True), dict(block="holdout"), dict(gate="G1"), dict(control=True)):
        store.add(orig, Evidence("gap", 1., labelled_copy=True, **pin))
    before = store.usage()
    ok(store.entries[fk][0] == 2 and before[2] > 85*store.caps[2]//100, "flagged run is in T2 and T2 is over its watermark", str(before))
    store.settle()
    after = store.usage()
    log = [json.loads(l) for l in store.log.read_text().splitlines()]
    ok([r["key"] for r in log] == [rare[2], rare[0]], "eviction follows the surprise-per-GB rule", str([r["key"] for r in log]))
    ok(store.entries[fk][0] == 2 and (store.tiers[2]/fk/"epoch.npz").exists(), "flagged run was never demoted")
    ok(after[2]*100 <= 85*store.caps[2] and all(a <= c for a, c in zip(after[1:], store.caps[1:])), "usage within caps after settle", str(after))
    ok(store.receipt(fk)["evidence"]["failure"].startswith("diagnostic") and store.receipt(fk)["flag"] == "protected", "receipt carries the flag and its reason")
    # the original reconstruction is the reference
    ref = {m: rec.reconstruct(orig, work/"ref", m) for m in ("stored", "checkpoint")}
    refrun = {m: amtstream.open_run(work/"ref"/r["run"]) for m, r in ref.items()}
    arc = work/"archive"
    arc.mkdir()
    out = work/"runs"
    results = {}
    for label, key in (("flagged", fk), ("evicted-first", rare[2]), ("evicted-second", rare[0])):
        info = resolve(store, key, arc/label, regenerate)
        ok(info["recipe"] == ms["sha256"] and info["state"] == store.receipt(key)["state"], f"{label}: identity = recipe and state digest of the receipt", info["how"])
        ok(store.entries[key][0] == (2 if label == "flagged" else 1), f"{label}: tier as expected", str(store.entries[key][0]))
        for mode in ("stored", "checkpoint", "recipe"):
            r = rec.reconstruct(arc/label, out/label, mode)
            run = amtstream.open_run(out/label/r["run"])
            inp = run.records("event", "input")[0].meta["data"]
            ok(r["status"] == "ok" and not run.verify(), f"{label}/{mode}: viewer run ends ok and verifies")
            ok(inp["state_digest"] == store.receipt(key)["state"] and run.meta["params"]["recipe"] == ms["sha256"],
               f"{label}/{mode}: run identity matches the store receipt")
            vv = [e.meta["data"]["exact_match"] for e in run.records("event", "verify")]
            ok(all(vv), f"{label}/{mode}: regenerated states match stored", f"{len(vv)} checks")
            if mode in refrun:
                a, b = chunks(run), chunks(refrun[mode])
                ok(a == b, f"{label}/{mode}: every chunk of every record equals the original run's", f"{len(a)} chunks")
        results[label] = info
    ok(fingerprint(orig) == original_prints, "original compact run untouched")
    # expectations for the browser step: the flagged archive must show up with the receipt's identity
    web = work/"web"
    web.mkdir()
    (web/"archive").symlink_to(arc)
    (web/"expect.json").write_text(json.dumps(dict(store=dict(archive="flagged", recipe=ms["sha256"],
                                                              state=store.receipt(fk)["state"], tier=2,
                                                              steps=sorted(record3.load(orig))))))
    print("RESULT", "FAIL %d" % len(fails) if fails else "ALL PASS", flush=True)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1])))
