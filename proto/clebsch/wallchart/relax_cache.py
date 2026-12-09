"""Relaxed placements for /live: the nearest minimum of V from every placement, computed once, offline. UNRATIFIED, OURS.

Every visitor of /live/<nuclide> would otherwise relax the same placement in the browser. This does it once with the
reference code (dynamics/dyn.py `quench`: damped dynamics with the spin off, then L-BFGS), and writes one small file per
nuclide that server.ts serves at /live/relaxed/<card>.json and live.worker.js loads instead of relaxing.

    PYG='env DYN_DEVICE=cuda nice -n 10 uv run --no-project --index https://download.pytorch.org/whl/cu126 --index-strategy unsafe-best-match --with torch==2.7.1 --with numpy --with scipy python'
    $PYG proto/clebsch/wallchart/relax_cache.py [--amax 80] [--budget 3000] [--only 4He,12C] [--force]

Order: the paper's 25 assemblies, then every zoo nuclide by A. It resumes: an entry is skipped when its file has the
current key. `--budget` stops after that many seconds. The cache is gitignored (data/live-relaxed/).

Key = RELAX_VERSION (the constant in live.ts) : source : hash of the placement. For the paper it is the hash of
data/assemblies.json, for the zoo the `sha256_16` of the nuclide in data/zoo/best.json. A zoo round that changes a shape
therefore changes its key, and the server stops serving the old file until this script has refreshed it. When
dynamics/dyn.py changes the model (constants, wall, Pauli), bump RELAX_VERSION in live.ts.

File: {"key", "version", "card", "A", "V_placement", "V_quench", "max_force", "max_torque", "rms_shift_fm",
       "max_turn_deg", "t_relax_fm_c", "kinds": "pnnp...", "c": [x, y, z, ...] (fm, mean-centred), "q": [w, x, y, z, ...]}
"""
import hashlib
import json
import re
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "dynamics"))
import dyn  # noqa: E402

OUT = HERE / "data" / "live-relaxed"
ASSEMBLIES = HERE / "data" / "assemblies.json"
ZOO = HERE / "data" / "zoo"
VERSION = re.search(r'RELAX_VERSION\s*=\s*"([^"]+)"', (HERE / "live.ts").read_text()).group(1)


def arg(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def r6(a):
    return [round(float(x), 6) for x in np.asarray(a).reshape(-1)]


def items():
    """(card, source, hash, trefoils, name) of every placement /live can start from, paper first, then zoo by A."""
    doc = json.loads(ASSEMBLIES.read_text())
    h = hashlib.sha256(ASSEMBLIES.read_bytes()).hexdigest()[:16]
    seen = set()
    for n in sorted(doc["nuclides"], key=lambda n: (n["A"], n["Z"])):
        v = next((v for v in n["variants"] if v.get("default")), n["variants"][0])
        card = f"nuc-{n['Z']}-{n['N']}"
        seen.add(card)
        yield card, "paper", h, v["trefoils"], n["id"]
    idx = json.loads((ZOO / "best.json").read_text())
    for e in sorted(idx["nuclides"], key=lambda e: (e["A"], e["Z"])):
        if e["card_id"] in seen:
            continue
        shape = json.loads((ZOO / "best" / f"{e['card_id']}.json").read_text())
        yield e["card_id"], "zoo", e["sha256_16"], shape["trefoils"], e["card_id"]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    amax = int(arg("--amax", 10**6))
    budget = float(arg("--budget", 10**9))
    only = set(arg("--only", "").split(",")) - {""}
    force = "--force" in sys.argv
    t0 = time.time()
    done = skipped = failed = 0
    for card, src, h, tr, name in items():
        if len(tr) > amax or (only and name not in only and card not in only):
            continue
        key = f"{VERSION}:{src}:{h}"
        path = OUT / f"{card}.json"
        if path.exists() and not force and json.loads(path.read_text()).get("key") == key:
            skipped += 1
            continue
        if time.time() - t0 > budget:
            print("budget used up")
            break
        t1 = time.time()
        try:
            kinds = [1 if t["kind"] == "p" else 0 for t in tr]
            C = np.array([t["centre"] for t in tr], float)
            F = np.array([t["frame"] for t in tr], float)
            C = C - C.mean(0)
            s = dyn.System(kinds, pauli=1.0)
            x1, R1, info = dyn.quench(s, C, F)
            q = np.array([dyn.mat_to_quat(m) for m in R1])
            rec = dict(key=key, version=VERSION, card=card, A=len(tr), kinds="".join("p" if k else "n" for k in kinds),
                       V_placement=info["V_placement"], V_quench=info["V_quench"], max_force=info["max_force"],
                       max_torque=info["max_torque"], rms_shift_fm=info["rms_shift_fm"], max_turn_deg=info["max_turn_deg"],
                       t_relax_fm_c=info["t_relax_fm_c"], c=r6(x1), q=r6(q))
            tmp = path.with_suffix(".tmp")
            tmp.write_text(json.dumps(rec, separators=(",", ":")))
            tmp.rename(path)
            done += 1
            print(f"{name} (A={len(tr)}): V {info['V_placement']:.1f} -> {info['V_quench']:.1f} MeV, |F| {info['max_force']:.1e}, {time.time() - t1:.1f} s", flush=True)
        except Exception as e:  # keep going: the browser relaxes what is missing
            failed += 1
            print(f"{name}: FAILED {e!r}", flush=True)
    print(f"done {done}, up to date {skipped}, failed {failed}, {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
