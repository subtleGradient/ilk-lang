#!/usr/bin/env python3
"""sha256 of the records of a fixed set of runs, per tier: equal across tiers and across hosts (tosh x86-64 AVX2, cake arm64 NEON) or the column's contract is broken.
    python amtline/identity.py [tier ...]"""
import hashlib, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "amtflow" / "cavity"), str(HERE.parent / "amtstream")]
import lines, rung0b  # noqa: E402
J = [j for j in rung0b.jobs() if j["N"] == 800 and j["case"] in ("hM_rc", "vs-curv_rt", "driven_rc", "vs-spin_rc")][::7]
for tier in sys.argv[1:] or [None]:
    h = hashlib.sha256()
    for law_grp in range(0, len(J), 5):                      # different batch compositions: the bits must not care
        for r in lines.run(J[law_grp:law_grp + 5], T=2.0, tier=tier, regularized=True):
            for k in lines.FIELDS:
                h.update(np.ascontiguousarray(r[k]).tobytes())
    h2 = hashlib.sha256()
    for r in lines.run(J[::-1], T=2.0, tier=tier, regularized=True):
        pass
    print(f"tier {tier or lines.bound_tier():10s} {len(J)} jobs  sha256 {h.hexdigest()[:24]}")
