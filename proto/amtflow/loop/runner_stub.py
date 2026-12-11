#!/usr/bin/env python3
"""A stub with the single-run CLI the loop drives (the contract the real runner must meet; README.md "Runner
contract"). It writes a SYNTHETIC amtstream run (every record synthetic=true, so nothing it makes can enter a
statistic), checkpoints, resumes, honours SIGTERM, and can be told to crash, abort, blow up or refuse.

  runner_stub.py caps
  runner_stub.py run --spec SPEC.json --root STREAMS --ckpt CKPT_DIR --status STATUS.json --receipts DIR [--resume]

Exit codes: 0 done · 2 spec refused · 3 aborted (receipt written, path in status.json) · 4 blow-up (NaN/CFL) ·
5 unsupported here · 75 interrupted by SIGTERM after a checkpoint · anything else (or a signal) = crash.
status.json (rewritten atomically): {run, state: running|done|aborted|blowup|unsupported|interrupted, t_tau0,
horizon_tau0, step, heartbeat, receipt, message, exit}.

Test behaviour from spec["stub"]: step_s (wall seconds per 0.05 tau0; default 0.02), crash_at (tau0: SIGKILL
itself, first attempt only), abort_at (tau0: a conservation abort with a receipt), blowup_at (tau0, only at the
original step), unsupported (bool), ckpt_every (tau0; default 0.5).
"""
from __future__ import annotations

import argparse
import json
import math
import os
import signal
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "amtstream"))
sys.path.insert(0, str(HERE.parent / "report"))
import amtstream as ams  # noqa: E402

TAU0 = 0.37758
DIAG = ["E", "Z", "H", "wmax", "smax", "w999", "s999", "eps", "div_rms", "umax", "Gc", "dmin", "Wr", "ncomp", "adet",
        "Vcav", "as_min", "sigma_core", "axial_flux", "centroid_x", "centroid_y", "centroid_z", "impulse_x",
        "impulse_y", "impulse_z", "ang_impulse_x", "ang_impulse_y", "ang_impulse_z"]


def put(path: Path, obj):
    tmp = path.with_name(f".{path.name}.tmp")
    tmp.write_text(json.dumps(obj))
    os.replace(tmp, path)


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("caps")
    r = sub.add_parser("run")
    r.add_argument("--spec", required=True)
    r.add_argument("--root", required=True)
    r.add_argument("--ckpt", required=True)
    r.add_argument("--status", required=True)
    r.add_argument("--receipts", required=True)
    r.add_argument("--resume", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "caps":
        caps = [f"level:{lv}" for lv in ("M0r500", "M0r2000", "M1", "M1b", "M2a", "M2b", "M3")]
        caps += ["reading:R2", "reading:R3", "amp:A2"]
        print(json.dumps(caps))
        return 0
    spec = json.loads(Path(a.spec).read_text())
    stub = spec.get("stub", {})
    run, H = spec["run"], float(spec["horizon_tau0"])
    status = Path(a.status)
    ck = Path(a.ckpt)
    st = {"run": run, "state": "running", "t_tau0": 0.0, "horizon_tau0": H, "step": 0, "heartbeat": time.time(),
          "receipt": None, "message": None, "exit": None, "pid": os.getpid()}

    def done(code, state, msg=None, receipt=None):
        st.update(state=state, message=msg, receipt=receipt, exit=code, heartbeat=time.time())
        put(status, st)
        return code

    if stub.get("unsupported"):
        return done(5, "unsupported", "stub told to refuse")
    for k in ("stratum", "N", "seed", "cfl"):
        if k not in spec:
            return done(2, "refused", f"spec lacks {k}")
    root = Path(a.root)
    t0 = 0.0
    if a.resume and (ck / "state.json").exists():
        t0 = json.loads((ck / "state.json").read_text())["t_tau0"]
        w = ams.Writer.reopen(root / run, resume_from_t=t0 * TAU0, note="stub resume from checkpoint")
    else:
        prm = {k: spec.get(k) for k in ("ic", "build_id", "stratum", "N", "seed", "cfl", "box_fm", "precision", "control",
                                         "pair_with", "stage", "tier", "horizon_tau0", "campaign_sha256", "prereg_sha256",
                                         "amendments")}
        w = ams.Writer(root, label=run, params=prm, synthetic=True, solver="runner_stub.py (no physics)", device="none",
                       seed=spec["seed"], run_id=run, t_units="fm/c", notes="SYNTHETIC: loop test stub")
    ck.mkdir(parents=True, exist_ok=True)
    stop = {"term": False}
    signal.signal(signal.SIGTERM, lambda *_: stop.update(term=True))
    dt, step_s = 0.05, float(stub.get("step_s", 0.02))
    every = float(stub.get("ckpt_every", 0.5))
    t = t0
    k = int(round(t0 / dt))
    first_attempt = not a.resume
    while t < H - 1e-9:
        k += 1
        t = round(k * dt, 6)
        time.sleep(step_s)
        vals = {d: 1.0 + 0.1 * math.sin(t + i) for i, d in enumerate(DIAG)}
        vals.update(ncomp=1.0, adet=3.0, sigma_core=0.1, t_check=t)
        w.scalars(vals, t=t * TAU0, step=k, name="diag")
        st.update(t_tau0=t, step=k, heartbeat=time.time())
        if k % 5 == 0:
            put(status, st)
        if stub.get("abort_at") is not None and t >= float(stub["abort_at"]):
            rec = Path(a.receipts) / f"{run}.json"
            rec.parent.mkdir(parents=True, exist_ok=True)
            rec.write_text(json.dumps({"run": run, "check": "energy balance dE/dt = -eps", "closed_to": 0.031, "tolerance": 0.01,
                                       "t_tau0": t, "what_it_would_take": "nothing may be adjusted (PLAN §5)", "SYNTHETIC": True}))
            w.event("abort", {"check": "energy balance", "receipt": str(rec)}, t=t * TAU0, step=k)
            w.close("abort: energy balance")
            return done(3, "aborted", "energy balance not closed to 1 %", str(rec))
        if stub.get("blowup_at") is not None and t >= float(stub["blowup_at"]) and not spec.get("step_halved"):
            w._log.close()
            return done(4, "blowup", "NaN in u (stub)")
        if abs(t / every - round(t / every)) < 1e-9 or stop["term"]:
            put(ck / "state.json", {"t_tau0": t, "step": k})
        if stop["term"]:
            w._log.close()
            return done(75, "interrupted", "SIGTERM: checkpointed")
        if first_attempt and stub.get("crash_at") is not None and t >= float(stub["crash_at"]):
            put(status, st)
            os.kill(os.getpid(), signal.SIGKILL)
    w.close("ok")
    return done(0, "done")


if __name__ == "__main__":
    sys.exit(main())
