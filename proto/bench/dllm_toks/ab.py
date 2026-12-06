#!/usr/bin/env python3
"""Interleaved A/B step timing in one process and one model, robust to a neighbour's load swings; plus bit-identity
of the exact trims on the golden rows. Lib: build.sh with cells/denoise_ll.c, cells/swiglu_sel.c and
+cells/denoise_cache.c (runtime switches proto_ll, proto_sw).

    python3 -I ab.py LIB [L ...] [--rounds N]

Variants per round, in rotation (each one warm step, timed): shipped (proto_ll = proto_sw = 0), last-layer pruning,
one-division swiglu, both, a dual-cache refresh step, a dual-cache cached step (block = the last 64 columns, all
masked). --cpu times the calling thread's CPU clock instead of the wall (with DLLM_THREADS=1 it is the
whole step, and a neighbour's CPU load cannot inflate it). Reports per variant the median and its ratio to shipped. Prototype, not evidence.
"""
import argparse, ctypes, json, os, sys, time
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "dllm"))
import dllm_ctypes, dllm_paths

ap = argparse.ArgumentParser(); ap.add_argument("lib"); ap.add_argument("L", nargs="*", type=int)
ap.add_argument("--rounds", type=int, default=9)
ap.add_argument("--cpu", action="store_true", help="time with the calling thread's CPU clock (use DLLM_THREADS=1)")
a = ap.parse_args()
clock = time.thread_time if a.cpu else time.perf_counter
lib = ctypes.CDLL(a.lib, mode=ctypes.RTLD_LOCAL)
m = dllm_ctypes.Model(lib, str(dllm_paths.weights_file()))
ll, sw = ctypes.c_int.in_dll(lib, "proto_ll"), ctypes.c_int.in_dll(lib, "proto_sw")
i32p, f32p = ctypes.POINTER(ctypes.c_int32), ctypes.POINTER(ctypes.c_float)
cached = lib.proto_denoise_cached; cached.restype = ctypes.c_long
cached.argtypes = [ctypes.c_void_p, i32p, i32p, f32p, ctypes.c_long, ctypes.c_long, ctypes.c_long, ctypes.c_long]

# bit identity of the exact trims on the golden rows
rows = [json.loads(l) for l in open(dllm_paths.GOLDEN / "rows.jsonl")]
def outs(fl, fs):
    ll.value, sw.value = fl, fs
    return [m.denoise(r["ids"]) for r in rows]
base = outs(0, 0)
for name, fl, fs in (("last-layer pruning", 1, 0), ("one-division swiglu", 0, 1), ("both", 1, 1)):
    got = outs(fl, fs)
    same = sum(all(np.array_equal(np.asarray(x).view(np.uint32), np.asarray(y).view(np.uint32)) for x, y in zip(p, q))
               for p, q in zip(base, got))
    print(f"{name}: bit-identical on {same}/{len(rows)} golden rows (top, conf, zl, lse)", flush=True)

for L in a.L or [291, 163]:
    ids = np.random.default_rng(0).integers(0, 151643, L).astype(np.int32); ids[-64:] = m.mask_id
    top = np.zeros(64, np.int32); conf = np.zeros(64, np.float32)
    def run_flags(fl, fs):
        def f():
            ll.value, sw.value = fl, fs; m.denoise(ids)
        return f
    def run_cache(refresh):
        def f():
            ll.value, sw.value = 0, 0
            cached(m.h, ids.ctypes.data_as(i32p), top.ctypes.data_as(i32p), conf.ctypes.data_as(f32p), L, L - 64, L, refresh)
        return f
    var = [("shipped", run_flags(0, 0)), ("last-layer pruning", run_flags(1, 0)), ("one-division swiglu", run_flags(0, 1)),
           ("both trims", run_flags(1, 1)), ("cache: refresh step", run_cache(1)), ("cache: cached step", run_cache(0))]
    for _, f in var: f(); f()
    ts = {n: [] for n, _ in var}
    la = os.getloadavg()[0]
    for _ in range(a.rounds):
        for n, f in var:
            t = clock(); f(); ts[n].append(clock() - t)
    b = np.median(ts["shipped"])
    print(f"L={L} (threads {os.environ.get('DLLM_THREADS', 'default')}, load {la:.1f}->{os.getloadavg()[0]:.1f}, "
          f"{a.rounds} interleaved rounds, {'thread CPU time' if a.cpu else 'wall time'}):")
    for n, _ in var:
        md = np.median(ts[n])
        print(f"   {n:22s} median {1e3 * md:7.1f} ms   min {1e3 * min(ts[n]):7.1f}   ratio to shipped {md / b:5.3f}", flush=True)
m.close()
