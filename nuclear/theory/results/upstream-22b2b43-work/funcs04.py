#!/usr/bin/env python3
"""Function-level check of the m04core C kernels against upstream M04 at 22b2b43.

For each of the five kernels, take the calls main() makes (m04core.call_list on the 22b2b43 module, plus the
B(E2) q2 calls), group them by (protons, neutrons, flag), keep the first and last call of each group on a spread
of at most 48 rotations, and compare the C kernel with the 22b2b43 Python. Output: JSON with the worst relative
difference per group and output slot.
Usage: python3 funcs04.py OUT.json   (from the repo root)
"""
import json
import os
import sys
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "proto/m04core.ilk"))
import m04core  # noqa: E402

ROT = {"slater": 6, "box": 5, "gordon": 5, "r2": 3, "q2": 2}       # index of al_e in each signature
FLAG = {"slater": 10, "box": 11, "gordon": 9}                       # need_c3 / include_tan / rot_only


def cut(column, args, k=48):
    i0 = ROT[column]
    e = len(args[i0])
    idx = np.unique(np.linspace(0, e - 1, min(e, k)).astype(int))
    args = list(args)
    for i in range(i0, i0 + 4):
        args[i] = np.asarray(args[i])[idx]
    return tuple(args)


def flat(res):
    if isinstance(res, dict):
        return [np.asarray(x) for nu in sorted(res) for x in res[nu]]
    if isinstance(res, tuple):
        return [np.asarray(x) for x in res]
    return [np.asarray(res)]


def main(out):
    m04 = m04core.load_upstream(pin="22b2b43")
    listed = m04core.call_list(m04)
    calls = listed + m04core.be2_calls(m04, listed)
    kern = m04core.Kernels(m04)
    py = {c: getattr(m04, m04core.FUNCTIONS[c]) for c in m04core.COLUMNS}
    groups = defaultdict(list)
    for column, args in calls:
        cfg = args[0] if column == "q2" else args[2] if column == "slater" else args[1]
        flag = args[FLAG[column]] if column in FLAG and len(args) > FLAG[column] else (
            tuple(args[6]) if column == "q2" else None)
        if column == "box":
            flag = (flag, args[10])
        groups[(column, len(cfg[0]), len(cfg[3]), str(flag))].append(args)
    rows = []
    for key, lst in sorted(groups.items()):
        for which, args in (("first", lst[0]), ("last", lst[-1])) if len(lst) > 1 else (("only", lst[0]),):
            a = cut(key[0], args)
            t = time.perf_counter()
            ref = flat(py[key[0]](*a))
            tp = time.perf_counter() - t
            got = flat(kern.call(key[0], a))
            rel = [float(np.max(np.abs(g - r)) / max(1e-30, float(np.max(np.abs(r))))) if r.size else 0.0
                   for g, r in zip(got, ref)]
            absd = [float(np.max(np.abs(g - r))) if r.size else 0.0 for g, r in zip(got, ref)]
            rows.append(dict(column=key[0], n_p=key[1], n_n=key[2], flag=key[3], calls=len(lst), which=which,
                             rotations=len(a[ROT[key[0]]]), rel=rel, abs=absd, py_s=tp))
            print(json.dumps(rows[-1]), flush=True)
    Path(out).write_text(json.dumps(dict(host=os.uname().nodename, rows=rows), indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
