"""Attack: is the gemm cell's AMX state safe under preemption on this kernel?

Several processes are pinned to ONE core (taskset -c 5), so the scheduler must switch between them in the middle of
AMX sequences (LDZ ... FMA32 ... STZ). Each worker repeats the same gemm and compares every result bit for bit with
its first. If the kernel does not save and restore the AMX register file, workers see each other's Z/X/Y rows.
A second mode does the same with threads of one process (ctypes releases the GIL during the call).

Run: taskset -c 5 ../.venv-ref/bin/python -I attack_amx.py [procs] [seconds]
"""
import ctypes
import os
import subprocess
import sys
import threading
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import counsel_common as cc
from counsel_common import Arr

L_ = ctypes.c_long


def setup(seed):
    rng = np.random.default_rng(seed)
    I, J, K = 576, 768, 256
    P = Arr((K, I), fill=rng.normal(0, 1, (K, I)).astype(np.float32))
    Q = Arr((K, J), fill=rng.normal(0, 1, (K, J)).astype(np.float32))
    Z = Arr((J, I), fill=rng.normal(0, 1, (J, I)).astype(np.float32))
    C = Arr((J, I), fill=0.0)
    f = cc.lib().ilk_gemm__t8103
    f.restype = None
    args = (C.ptr(), Z.ptr(), P.ptr(), Q.ptr(), L_(I), L_(J), L_(K), L_(I), L_(I), L_(I), L_(J))
    return f, args, C, (P, Q, Z)


def worker(seed, seconds):
    f, args, C, keep = setup(seed)
    f(*args)
    first = C.a.copy()
    n = bad = 0
    t0 = time.time()
    while time.time() - t0 < seconds:
        f(*args)
        n += 1
        if not np.array_equal(C.a, first):
            bad += 1
    return n, bad


def main():
    procs = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    seconds = float(sys.argv[2]) if len(sys.argv) > 2 else 8
    if len(sys.argv) > 3 and sys.argv[3] == "worker":
        n, bad = worker(int(sys.argv[4]), seconds)
        print(f"{n} {bad}")
        return
    aff = sorted(os.sched_getaffinity(0))
    print(f"affinity {aff}; {procs} processes x {seconds}s, gemm t8103 I=576 J=768 K=256 with Z0")
    ps = [subprocess.Popen([sys.executable, "-I", __file__, str(procs), str(seconds), "worker", str(s)],
                           stdout=subprocess.PIPE, text=True) for s in range(procs)]
    tot = totbad = 0
    for p in ps:
        out, _ = p.communicate()
        n, bad = map(int, out.split())
        tot += n
        totbad += bad
        print(f"  pid worker: {n} calls, {bad} differed from its first result")
    print(f"processes: {totbad} of {tot} results differed")
    # threads of one process
    res = [None] * procs
    def run(i):
        res[i] = worker(100 + i, seconds)
    ts = [threading.Thread(target=run, args=(i,)) for i in range(procs)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    print(f"threads: {sum(b for _, b in res)} of {sum(n for n, _ in res)} results differed")


if __name__ == "__main__":
    main()
