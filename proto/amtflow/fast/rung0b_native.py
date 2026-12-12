#!/usr/bin/env python3
"""The whole of rung 0b (cavity/rung0b.py: 668 runs, 12.7 core-hours of numpy on 2026-12-11) through amtline's native tier, compared with the receipts.

    python fast/rung0b_native.py --regularized [PROCS] [REGEX]

Prints wall time and throughput, then per job the worst relative difference between the stored series and the native one (G(tau), radius, J), and whether
rung0b's own classifier gives the same class. Reads frozen receipts/0b-runs.jsonl, writes receipts/native-0b-diagnostic.json."""
import json, math, re, sys, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent.parent / "amtline"), str(HERE.parent / "cavity"), str(HERE.parent.parent / "amtstream")]
import lines, rung0b  # noqa: E402
import radial as R  # noqa: E402
from historical import FROZEN, replay_args

if __name__ == "__main__":
    args = replay_args()
    procs = int(args[0]) if args else 6
    rx = args[1] if len(args) > 1 else ""
    old = rung0b.load("0b-runs.jsonl", root=FROZEN)
    J = [j for j in rung0b.jobs() if re.search(rx, j["id"]) and j["id"] in old]
    print(len(J), "jobs of", len(old), "stored; procs", procs, "tier", lines.bound_tier(), flush=True)
    t0 = time.time()
    res, cpu = lines.run_parallel(J, procs=procs, T=100.0, every=0.25, chunk=4, hints=[old[j['id']]['steps'] for j in J], return_cpu=True, regularized=True)
    wall = time.time() - t0
    steps = sum(r["steps"] for r in res)
    npy = sum(old[j['id']]['wall_s'] for j in J)
    print(f"native: {wall:.0f} s wall on {procs} processes; {cpu:.0f} CPU-seconds in all for {steps} run-steps ({cpu / steps * 1e6:.1f} us per run-step); numpy spent {npy:.0f} core-seconds ({npy / 3600:.1f} core-hours) on the same 668 runs: x{npy / cpu:.1f} in CPU time", flush=True)
    rows, same = [], 0
    for j, r in zip(J, res):
        o = old[j["id"]]
        G = np.array(r["L_wall"]) / (r["L_wall"][0] or 1.0)
        n = min(len(G), len(o["G"]))
        d = {k: float(np.max(np.abs(np.array(v)[:n] - np.array(w)[:n]) / (np.abs(np.array(w)[:n]).max() + 1e-300))) for k, v, w in
             (("G", G, o["G"]), ("radius", r["a"], o["radius"]), ("J", r["J"], o["J"]))}
        new = dict(o, dead=r["dead"], steps=r["steps"], tau=list(r["tau"]), G=list(G), radius=list(r["a"]), r_yield=list(r["r_yield"]), J=list(r["J"]))
        try:
            c_old, c_new = rung0b.classify(o, regularized=True), rung0b.classify(new, regularized=True)
        except Exception:  # noqa: BLE001
            c_old = c_new = None
        same += c_old is not None and c_old[0] == c_new[0]
        rows.append(dict(id=j["id"], dev=max(d.values()), steps=(o["steps"], r["steps"]), dead=(o["dead"], r["dead"]), cls=(c_old and c_old[0], c_new and c_new[0]), n=(len(o["tau"]), len(r["tau"]))))
    rows.sort(key=lambda x: -x["dev"])
    for x in rows[:12]:
        print(x)
    bad = [x for x in rows if x["dev"] > 1e-3 or x["dead"][0] != x["dead"][1] or x["n"][0] != x["n"][1]]
    print(f"{len(rows)} jobs: {sum(x['dev'] < 1e-6 for x in rows)} within 1e-6 of the stored series, {sum(x['dev'] < 1e-3 for x in rows)} within 1e-3; same class {same}; "
          f"different death or record count {sum(x['dead'][0] != x['dead'][1] or x['n'][0] != x['n'][1] for x in rows)}")
    (HERE / "receipts").mkdir(exist_ok=True)
    (HERE / "receipts" / "native-0b-diagnostic.json").write_text(json.dumps(dict(scope="regularized diagnostic", wall_s=wall, procs=procs, run_steps=steps, tier=lines.bound_tier(), lib=lines.library_sha(), jobs=rows, cpu_s=cpu, numpy_core_s=npy), indent=1, default=float) + "\n")
