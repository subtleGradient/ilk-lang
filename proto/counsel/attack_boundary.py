"""Attack 3: the boundary. Argument validation in ilk_decide, reads/writes outside the caller's buffers, and the
Python boundary (frozen mayaz_ctypes.py) in front of it.

Run: taskset -c 5 ../.venv-ref/bin/python -I attack_boundary.py
"""
import ctypes
import subprocess
import sys
import threading
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import counsel_common as cc
from counsel_common import Arr

items = {it["id"]: it for it in cc.items()}
BASE = items["synthetic/012"]          # 71 tokens, 5 options
lib = cc.lib()
dec = lib.ilk_decide
dec.restype = ctypes.c_long
L_ = ctypes.c_long


def call(ids, pos, seg, os_, oe, L=None, qs=None, qe=None, K=None, zlen=None):
    L = len(ids) if L is None else L
    K = len(os_) if K is None else K
    qs = BASE["q_start"] if qs is None else qs
    qe = BASE["q_end"] if qe is None else qe
    bufs = [Arr((max(len(a), 1),), np.int32, fill=0) for a in (ids, pos, seg, os_, oe)]
    for b, a in zip(bufs, (ids, pos, seg, os_, oe)):
        b.a[:len(a)] = a
    z = Arr((zlen if zlen is not None else max(K, 1),), np.float32, fill=np.nan)
    before = [b.a.copy() for b in bufs]
    m = cc.model()
    r = dec(ctypes.c_void_p(m.m), *[b.ptr() for b in bufs], z.ptr(), L_(L), L_(qs), L_(qe), L_(K))
    m.close()
    guards = all(b.guards_ok() for b in bufs) and z.guards_ok()
    unchanged = all(np.array_equal(b.a, o) for b, o in zip(bufs, before))
    return r, z.a.copy(), guards, unchanged


def base():
    it = BASE
    return [list(it[k]) for k in ("input_ids", "position_ids", "segment_ids", "opt_start", "opt_end")]


def row(tid, what, r, expect, extra=""):
    print(f"{tid:5s} {what:58s} returned {r:3d} (expected {expect}) {extra}")


def validation():
    print("==== ilk_decide argument validation (fresh handle per call; canary-guarded buffers)")
    ids, pos, seg, os_, oe = base()
    r, z, g, u = call(ids, pos, seg, os_, oe)
    row("V0", "valid row (synthetic/012)", r, 0, f"guards ok {g}, inputs unchanged {u}, "
        f"max|dz| vs onnx {np.abs(z - np.asarray(BASE['logits'])).max():.2e}")
    cases = [
        ("V1", "ids[3] = -1", dict(ids=lambda a: a.__setitem__(3, -1)), -2),
        ("V2", "ids[3] = 50368 (= NV)", dict(ids=lambda a: a.__setitem__(3, 50368)), -2),
        ("V3", "pos[3] = 512", dict(pos=lambda a: a.__setitem__(3, 512)), -2),
        ("V4", "pos[3] = -1", dict(pos=lambda a: a.__setitem__(3, -1)), -2),
        ("V5", "os[0] = L", dict(os_=lambda a: a.__setitem__(0, len(BASE['input_ids']))), -3),
        ("V6", "oe[0] = -1", dict(oe=lambda a: a.__setitem__(0, -1)), -3),
    ]
    for tid, what, mut, expect in cases:
        a = dict(zip(("ids", "pos", "seg", "os_", "oe"), base()))
        for k, f in mut.items():
            f(a[k])
        r, z, g, u = call(**a)
        row(tid, what, r, expect, f"guards ok {g}")
    ids, pos, seg, os_, oe = base()
    L = len(ids)
    for tid, what, kw, expect in [
        ("V7", "K = 65 (z sized 65, os/oe repeated)", dict(os_=(os_ * 13)[:65], oe=(oe * 13)[:65]), -1),
        ("V8", "K = 0", dict(K=0), -1),
        ("V9", "L = 1537 (buffers sized 1537)", dict(ids=ids + [0] * (1537 - L), pos=pos + [0] * (1537 - L),
                                                     seg=seg + [-1] * (1537 - L)), -1),
        ("V10", "L = 0", dict(L=0), -1),
        ("V11", "qs > qe", dict(qs=BASE["q_end"], qe=BASE["q_start"]), -1),
        ("V12", "qe = L + 1", dict(qe=L + 1), -1),
        ("V13", "qs = -1", dict(qs=-1), -1),
    ]:
        a = dict(ids=ids, pos=pos, seg=seg, os_=os_, oe=oe)
        a.update(kw)
        r, z, g, u = call(**a)
        row(tid, what, r, expect, f"guards ok {g}")


def accepted_vs_onnx():
    print("==== rows ilk_decide accepts that no renderer makes: compared with onnxruntime on the same row")
    sess = cc.onnx_session()
    ids, pos, seg, os_, oe = base()
    L = len(ids)
    qs, qe = BASE["q_start"], BASE["q_end"]
    variants = [
        ("A1", "seg of shared tokens = 9 (an option id no option has)", dict(seg=[9 if s == 0 else s for s in seg])),
        ("A2", "seg = -7 on the question tokens", dict(seg=[-7 if qs <= i < qe else s for i, s in enumerate(seg)])),
        ("A3", "os > oe (spans reversed)", dict(os_=oe, oe=os_)),
        ("A4", "option spans point into the shared text (os = oe = 0)", dict(os_=[0] * len(os_), oe=[0] * len(oe))),
        ("A5", "qs = qe = L (empty question at the end)", dict(qs=L, qe=L)),
        ("A6", "every position 511", dict(pos=[511] * L)),
        ("A7", "positions decreasing", dict(pos=list(range(L))[::-1])),
    ]
    for tid, what, kw in variants:
        a = dict(ids=ids, pos=pos, seg=seg, os_=os_, oe=oe, qs=qs, qe=qe)
        a.update(kw)
        r, z, g, u = call(a["ids"], a["pos"], a["seg"], a["os_"], a["oe"], qs=a["qs"], qe=a["qe"])
        o = cc.onnx_logits(sess, a["ids"], a["pos"], a["seg"], a["qs"], a["qe"], a["os_"], a["oe"])
        d = float(np.abs(z - o).max()) if r == 0 else float("nan")
        print(f"{tid:5s} {what:58s} returned {r} · max|dz| vs onnx {d:.2e} · finite {bool(np.isfinite(z).all())} · guards ok {g}")


def page_guard():
    """Each caller buffer ends exactly at a PROT_NONE page: an over-read or over-write faults (child process)."""
    print("==== page-guard over-read test (each of ids, pos, seg, os, oe, z flush against an inaccessible page)")
    code = r"""
import ctypes, sys, numpy as np
sys.path.insert(0, '.')
import counsel_common as cc
it = {i['id']: i for i in cc.items()}[sys.argv[1]]
names = ('input_ids', 'position_ids', 'segment_ids', 'opt_start', 'opt_end')
bufs = []
for k in names:
    b = cc.PageEnd(len(it[k]), np.int32); b.a[:] = it[k]; bufs.append(b)
z = cc.PageEnd(it['k'], np.float32)
m = cc.model()
f = cc.lib().ilk_decide; f.restype = ctypes.c_long
r = f(ctypes.c_void_p(m.m), *[b.ptr() for b in bufs], z.ptr(), ctypes.c_long(it['n']), ctypes.c_long(it['q_start']),
      ctypes.c_long(it['q_end']), ctypes.c_long(it['k']))
print(r, float(np.abs(z.a - np.asarray(it['logits'])).max()))
"""
    for ident in ("synthetic/004", "synthetic/018", "synthetic/020"):
        p = subprocess.run([sys.executable, "-I", "-c", code, ident], cwd=cc.COUNSEL, capture_output=True, text=True, timeout=120)
        print(f"  {ident}: exit {p.returncode} {p.stdout.strip()} {p.stderr.strip()[-200:]}")


def python_boundary():
    print("==== the Python boundary (frozen mayaz_ctypes.Model.logits_raw)")
    m = cc.model()
    it = BASE
    ids, pos, seg = (np.asarray(it[k]) for k in ("input_ids", "position_ids", "segment_ids"))
    os_, oe = np.asarray(it["opt_start"]), np.asarray(it["opt_end"])
    ref = m.logits_raw(ids, pos, seg, it["q_start"], it["q_end"], os_, oe)
    # P1: int64 values wrap silently into int32 and pass validation
    pos64 = pos.astype(np.int64) + (1 << 32)
    ids64 = ids.astype(np.int64) - (1 << 32)
    z = m.logits_raw(ids64, pos64, seg, it["q_start"], it["q_end"], os_, oe)
    print(f"P1    ids - 2^32 and positions + 2^32 (int64 arrays): no error; logits identical to the original row: "
          f"{np.array_equal(z, ref)}")
    # P2: float positions silently truncated
    z = m.logits_raw(ids, pos + 0.9, seg, it["q_start"], it["q_end"], os_, oe)
    print(f"P2    positions + 0.9 (float array): no error; logits identical to the original row: {np.array_equal(z, ref)}")
    # P3: arrays of different lengths are not checked: L comes from len(ids), K from len(opt_start)
    code = r"""
import sys, numpy as np
sys.path.insert(0, '.')
import counsel_common as cc
it = {i['id']: i for i in cc.items()}['synthetic/012']
m = cc.model()
pos = cc.PageEnd(5, np.int32); pos.a[:] = it['position_ids'][:5]     # 5 positions for a 71-token row
try:
    z = m.logits_raw(it['input_ids'], pos.a, it['segment_ids'], it['q_start'], it['q_end'], it['opt_start'], it['opt_end'])
    print('returned', z)
except Exception as e:
    print('raised', repr(e))
"""
    p = subprocess.run([sys.executable, "-I", "-c", code], cwd=cc.COUNSEL, capture_output=True, text=True, timeout=120)
    print(f"P3    position_ids of length 5 for a 71-token row, ending at an inaccessible page: exit {p.returncode} "
          f"({'SIGSEGV' if p.returncode == -11 else ''}) {p.stdout.strip()[:200]}")
    oe_short = list(oe[:2])
    try:
        z = m.logits_raw(ids, pos, seg, it["q_start"], it["q_end"], os_, oe_short)
        print(f"P4    opt_end of length 2 for 5 options (heap buffer): returned {np.round(z, 3).tolist()} "
              f"(onnx for the full row {np.round(np.asarray(it['logits']), 3).tolist()}) — over-read, no error")
    except Exception as e:  # noqa: BLE001
        print(f"P4    opt_end of length 2 for 5 options: raised {e!r}")
    m.close()
    # P5: probabilities at temperature 0 or below (mayaz_decide_ids does not check)
    f = lib.mayaz_decide_ids
    f.restype = ctypes.c_long
    m = cc.model()
    arrs = [np.ascontiguousarray(it[k], np.int32) for k in ("input_ids", "position_ids", "segment_ids", "opt_start", "opt_end")]
    P = lambda a: a.ctypes.data_as(ctypes.c_void_p)
    for T in (0.0, -0.5):
        lg = np.zeros(it["k"], np.float32)
        pr = np.zeros(it["k"], np.float64)
        r = f(ctypes.c_void_p(m.m), P(arrs[0]), P(arrs[1]), P(arrs[2]), L_(it["n"]), L_(it["q_start"]), L_(it["q_end"]),
              P(arrs[3]), P(arrs[4]), L_(it["k"]), ctypes.c_double(T), P(lg), P(pr))
        print(f"P5    mayaz_decide_ids temperature {T}: returned {r}, probs {np.round(pr, 4).tolist()}")
    m.close()


def threads():
    print("==== one handle, two threads (ctypes drops the GIL inside the call)")
    a, b = items["synthetic/017"], items["synthetic/018"]
    ref = {k: np.asarray(items[k]["logits"]) for k in ("synthetic/017", "synthetic/018")}
    n = 60
    # control: the same calls alternating on one thread
    m = cc.model()
    seq_bad = 0
    for _ in range(n):
        for it in (a, b):
            z = m.logits(it)
            seq_bad += int(not np.isfinite(z).all() or np.abs(z - ref[it["id"]]).max() > 1e-4)
    m.close()
    for handles in ("shared", "separate"):
        bad = {"synthetic/017": [0, 0], "synthetic/018": [0, 0]}   # [non-finite, finite but off by > 1e-4]
        shared = cc.model() if handles == "shared" else None

        def loop(it):
            mm = shared or cc.model()
            for _ in range(n):
                z = mm.logits(it)
                if not np.isfinite(z).all():
                    bad[it["id"]][0] += 1
                elif np.abs(z - ref[it["id"]]).max() > 1e-4:
                    bad[it["id"]][1] += 1
            if not shared:
                mm.close()
        ts = [threading.Thread(target=loop, args=(x,)) for x in (a, b)]
        for t in ts:
            t.start()
        for t in ts:
            t.join()
        if shared:
            shared.close()
        print(f"T1    two threads, {handles} handle(s), {n} calls each: [NaN, finite-but-wrong] {bad} "
              f"(control, one thread alternating on one handle: {seq_bad} wrong)")


if __name__ == "__main__":
    validation()
    accepted_vs_onnx()
    page_guard()
    python_boundary()
    threads()
