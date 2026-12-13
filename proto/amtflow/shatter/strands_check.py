"""Blind exact-mask S1 check. Geometry and family names stay in this scorer."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import random
import sys

import numpy as np

from strands import assess
from zoo3 import Fixture


FREEZE = "8d3e1be04608350b7de63cf88c580c41af0c95b1"
ORACLE = {"ring": [()], "seam-ring": [()], "trefoil+": [(3,)], "trefoil-": [(3,)],
          "twisted-unknot": [()], "figure-eight": [(5,)], "unlinked": [(), ()], "hopf": [(), ()]}
LINK = {"unlinked": 0, "hopf": 1}
NEG = ("empty", "full", "hollow", "wrap-x", "wrap-y", "wrap-z", "ball", "edge", "corner")


def generate(name, n):
    if name == "ball":
        x = (np.arange(n)+.5)*12/n-6
        return x[:, None, None]**2+x[None, :, None]**2+x[None, None, :]**2 <= 1
    if name in ("edge", "corner"):
        mask = np.zeros((n,)*3, bool)
        mask[2:6, 2:6, 2:6] = True
        k = 6 if name == "corner" else 2
        mask[6:10, 6:10, k:k+4] = True
        return mask
    return Fixture(name, n).mask()


def emit(**kw):
    print(json.dumps(dict(planted=True, **kw), sort_keys=True), flush=True)


def main():
    rng = random.Random(int(FREEZE[:16], 16))
    emit(freeze=FREEZE, files={name: sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
                              for name in ("strands.py", "strands_check.py", "zoo3.py", "detect3.py")})
    ok = True
    for n in (64, 96, 128):
        names = list(ORACLE)+list(NEG)
        rng.shuffle(names)
        counts = {(reverse, shifted): Counter() for reverse in (False, True) for shifted in (False, True)}
        for name in names:
            mask = generate(name, n)
            shift = tuple(rng.randrange(1, n) for _ in range(3))
            moved = np.roll(mask, shift, axis=(0, 1, 2))
            pitch = 12/n
            for reverse in (False, True):
                first = None
                for shifted, field in enumerate((mask, moved)):
                    stats = counts[reverse, bool(shifted)]
                    result = assess(field, pitch, reverse)
                    objects, link, gap = result
                    stats["translation_changes"] += int(first is not None and first != result)
                    first = result
                    calls = [v for v in objects if isinstance(v, tuple)]
                    answers = ORACLE.get(name, [])
                    correct = sum((Counter(answers) & Counter(calls)).values())
                    stats["correct"] += correct
                    stats["misses"] += len(answers)-correct
                    stats["false"] += len(calls)-correct
                    if name in LINK or link is not None:
                        stats["links"] += int(link is not None and link == LINK.get(name))
                        stats["missing_link"] += int(link is None)
                        stats["false_link"] += int(link is not None and link != LINK.get(name))
                    if name in ORACLE or calls or name in ("ball", "corner", "edge"):
                        emit(n=n, reverse=reverse, shift=shift if shifted else None,
                             case=name, fox=calls, abstain=[v for v in objects if isinstance(v, str)],
                             link=link, body_gap=gap, possible_bridge=None if gap is None else gap <= 2*pitch)
        for (reverse, shifted), stats in counts.items():
            passed = not (stats["false"] or stats["false_link"] or stats["translation_changes"]
                          or (n == 128 and (stats["misses"] or stats["missing_link"])))
            emit(n=n, reverse=reverse, shifted=shifted, counts=stats, passed=passed,
                 min_core_wall=pitch/2, min_nonincident=pitch)
            ok &= passed
    return int(not ok)


if __name__ == "__main__":
    sys.exit(main())
