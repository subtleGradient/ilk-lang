"""Evidence for the replay tool. Run on tosh (isolated lane) with the thread variables set to 1:

  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 \
    nice -n 15 python3 -B check.py WORKDIR     # WORKDIR must not exist; keeps archive/, runs/, expect.json

Writes compact inputs with the RECORD3 check, reconstructs every mode, and checks the results against numbers
computed straight from the compact inputs (record3.load), not from the reconstruction. check.sh then drives
the viewer in headless Chromium.
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE)]
import reconstruct as rec  # noqa: E402  (sets sys.path for record3 and amtstream)
import amtstream  # noqa: E402
import record3  # noqa: E402
import record3_check as rc  # noqa: E402

fails = []


def ok(cond, name, extra=""):
    print(("PASS " if cond else "FAIL ") + name, extra, flush=True)
    if not cond:
        fails.append(name)


def events(run):
    return [(e.meta["name"], e.meta["step"]) for e in run.records("event")]


def main(work):
    work.mkdir()
    arc = work/"archive"
    arc.mkdir()
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()):
        rc.check(arc)
    out = work/"runs"
    expect = {}
    for case in ("faces", "meet"):
        d = arc/case
        info = rec.archive_info(d)
        ok(info["readable"], f"{case}: compact input readable on this build", str(info["bytes"]))
        frames = record3.load(d)
        spec = record3.read_recipe(d)
        for mode in rec.MODES:
            if mode == "lost-seams" and case != "faces":
                continue
            r = rec.reconstruct(d, out, mode)
            run = amtstream.open_run(out/r["run"])
            ok(not run.verify(), f"{case}/{mode}: amtstream verify clean", r["run"])
            want = "unresolved" if mode == "lost-seams" else "ok"
            ok(r["status"] == want and run.end["data"]["status"] == want, f"{case}/{mode}: end status {want}")
            ok(run.meta["synthetic"] is True and "Not physical evidence" in run.meta["control"], f"{case}/{mode}: control flagged")
            ev = events(run)
            verifies = [e.meta["data"] for e in run.records("event", "verify")]
            ok(all(v["exact_match"] for v in verifies), f"{case}/{mode}: regenerated states match the stored epoch exactly", f"{len(verifies)} compared")
            if mode == "stored":
                steps = [e.meta["step"] for e in run.records("particles", "elements")]
                ok(steps == sorted(frames), f"{case}/stored: one reconstructed state per stored step", str(steps)[:80])
                # independent numbers straight from the compact input
                sc = run.scalars()
                for i, s in enumerate(sorted(frames)):
                    m = record3.restore(spec, frames[s])
                    b = m.book()
                    good = (sc["occupied_volume"][i] == m.volumes().sum() and sc["kinetic_energy"][i] == b[4]
                            and sc["mass"][i] == b[0])
                    if not good:
                        ok(False, f"{case}/stored: step {s} diagnostics equal compact-input numbers")
                        break
                else:
                    ok(True, f"{case}/stored: diagnostics equal numbers computed from the compact input", f"{len(frames)} states")
                pp = {e.meta["step"]: [n for n in e.meta["attr_names"] if n in ("q",) or n.startswith(("slip_", "rot_"))]
                      for e in run.records("particles", "elements")}
                has = {s for s, v in pp.items() if v}
                want_pp = {s for s, f in frames.items() if "q" in f}
                ok(has == want_pp, f"{case}/stored: PP channels appear exactly where the input stores them", str(sorted(has)))
                ok(not any(n.startswith("stress") or n == "pressure" for e in run.records("particles", "elements")
                           for n in e.meta["attr_names"]) or case == "meet", f"{case}/stored: no stress for the prescribed control")
                if case == "meet":
                    expect["meet"] = {}
                    for s in sorted(frames):
                        if s in (-1, 0, 250, 280) or s == sorted(frames)[len(frames)//2]:
                            f = frames[s]
                            m = record3.restore(spec, f)
                            expect["meet"][str(s)] = dict(
                                ke=float(m.book()[4]), vol=float(m.volumes().sum()),
                                sum_pos=float(np.float32(f["x"].mean(axis=1)).astype(np.float64).sum()))
            if case == "faces":
                names = [n for n, _ in ev]
                if mode in ("stored", "checkpoint", "recipe"):
                    ok(names.count("recontact") == 1 and names.count("reopening") == 1 and "opening" in names and "release" in names,
                       f"faces/{mode}: release, opening, recontact, reopening", str(names))
                if mode == "lost-seams":
                    ok("unresolved" in names and run.end["data"]["last_valid_step"] == 3, "faces/lost-seams: stops unresolved at step 3")
                    ok(max(e.meta["step"] for e in run.records("particles", "elements")) == 3, "faces/lost-seams: no state after the last valid one")
            if case == "meet" and mode == "checkpoint":
                steps = [e.meta["step"] for e in run.records("particles", "elements")]
                ok(len(steps) == len(set(steps)) and steps[-1] == 280 and 251 in steps and 251 not in frames,
                   "meet/checkpoint: every step 251..280 reconstructed though only some were stored", f"{len(steps)} states")
    (work/"expect.json").write_text(json.dumps(expect))
    print("RESULT", "FAIL %d" % len(fails) if fails else "ALL PASS", flush=True)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1])))
