#!/usr/bin/env python3
"""Strict-mode parity of the AMT (M3e) path, run on the host it checks, under the shared GPU lock (waits for it).
    python3 parity.py DATA_DIR CODE_DIR cases...      cases: strict | legacy | strict-nofuse | legacy-nofuse (nofuse = AMTFLOW_NOFUSE=1)
Runs n.M3e.R1.A2.N144.s0 to 1.0 tau0 (--keep-going) per case, then compares every scalar with the first.
Diagnostic only: completion is not an error tolerance. Report absolute differences when the reference is zero."""
import fcntl
import json
import os
import subprocess
import sys
from pathlib import Path

data, code, cases = Path(sys.argv[1]).expanduser(), Path(sys.argv[2]).expanduser(), sys.argv[3:]
RID, T = "n.M3e.R1.A2.N144.s0", "1.0"
py = str(Path("~/ilk-lanes/amtflow-env/.venv/bin/python").expanduser())
if not os.environ.get("PARITY_COMPARE"):
    lock = open(Path("~/ilk-lanes/amtflow-env/gpu.lock").expanduser(), "a")
for c in ([] if os.environ.get('PARITY_COMPARE') else cases):
    d = data / c
    env = dict(os.environ, AMTFLOW_COMMIT="parity", AMTFLOW_GPULOCK="held", PYTORCH_CUDA_ALLOC_CONF="expandable_segments:True")
    env["AMTFLOW_LEGACY_FLOORS"] = "1" if c.startswith("legacy") else "0"
    env.pop("AMTFLOW_NOFUSE", None)
    if c.endswith("nofuse"):
        env["AMTFLOW_NOFUSE"] = "1"
    fcntl.flock(lock, fcntl.LOCK_SH)                      # waits for an exclusive holder; shares with the small slot
    try:
        r = subprocess.run(["nice", py, str(code / "proto/amtflow/elastic/m3e.py"), RID, "--t-end", T, "--cfl", "0.4", "--keep-going",
                            "--tier", "sweep", "--stage", "S0", "--data", str(d), "--fresh"], env=env, capture_output=True, text=True, pass_fds=(lock.fileno(),))
    finally:
        fcntl.flock(lock, fcntl.LOCK_UN)
    print(c, "rc", r.returncode, flush=True)
sys.path.insert(0, str(code / "proto/amtstream"))
import amtstream as ams  # noqa: E402
import numpy as np  # noqa: E402
runs = {}
for c in cases:
    try:
        runs[c] = ams.open_run(data / c / "streams" / RID)
    except Exception as e:  # noqa: BLE001
        print(c, "no stream:", e)
if not cases or cases[0] not in runs:
    raise SystemExit("missing parity reference")
base = cases[0]
sb = runs[base].scalars()
out = {"run": RID, "t_end_tau0": float(T), "cases": {}, "missing": sorted(set(cases) - runs.keys())}
for c, r in runs.items():
    sc = r.scalars()
    n = min(len(sc["t"]), len(sb["t"]))
    diff, absolute, unknown = {}, {}, {}
    for k in sorted((sb.keys() & sc.keys()) - {"t", "step"}):
        x, y = sb[k][:n], sc[k][:n]
        finite = np.isfinite(x) & np.isfinite(y)
        if not finite.all():
            unknown[k] = int((~finite).sum())
        change = finite & (x != y)
        if change.any():
            absolute[k] = float(np.max(np.abs(x[change] - y[change])))
            diff[k] = (None if (x[change] == 0).any() else
                       float(np.max(np.abs(x[change] - y[change]) / np.abs(x[change]))))
    prm = r.meta["params"]
    end = r.end["data"].get("status") if r.end else None
    aligned = n == 21 and all(np.array_equal(sb[k], sc[k]) for k in ("t", "step"))
    missing = sorted(sb.keys() ^ sc.keys())
    out["cases"][c] = {"rows": len(sc["t"]), "compared_rows": n, "aligned": aligned, "missing_columns": missing,
                       "identity": prm.get("solver_identity"), "backend": prm.get("solver_backend"),
                       "fuse": [t["prov"] for t in prm.get("amt_terms", []) if t.get("term") == "numerics: point formulas"],
                       "events": [e["name"] for e in r.events()], "end": end, "unknown_pairs": unknown,
                       "scalars_differing_from_" + base: diff, "max_abs": absolute,
                       "worst_rel": max(diff.values(), default=0.) if aligned and end == "ok" and not (
                           unknown or missing or None in diff.values()) else None}
(data / "parity.json").write_text(json.dumps(out, indent=1, default=str))
print(json.dumps(out, indent=1, default=str))
if out["missing"] or any(not x["aligned"] or x["end"] != "ok" or x["missing_columns"] for x in out["cases"].values()):
    raise SystemExit("incomplete parity comparison")
