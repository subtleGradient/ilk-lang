"""Attack 1: every t8103 cell outside its \\ev domain but inside its stated \\cap preconditions.

Each test prints:  <id> <cell> <input> | law/c99 vs t8103 | verdict.
Run: ../.venv-ref/bin/python -I attack_cells.py [test-name ...]
     (a test that is expected to crash runs in a child process)
"""
import ctypes
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import counsel_common as cc
from counsel_common import Arr

L_ = ctypes.c_long
lib = cc.lib()
NS = cc.law_ns()
rng = np.random.default_rng(20261205)


def fn(name, tier):
    f = getattr(lib, f"ilk_{name}__{tier}")
    f.restype = None
    return f


def report(tid, cell, inp, detail, verdict):
    print(f"{tid:5s} {cell:8s} {inp}\n      {detail}\n      => {verdict}")


# ------------------------------------------------------------------------------------------ expneg / gelu n = 0
def t_unary_n0():
    # y and x point one past the end of 4-float buffers, so a zero-length call has nothing it may touch
    for name in ("expneg", "gelu"):
        for tier in ("t8103", "c99"):
            y, x = Arr((4,), fill=7.0), Arr((4,), fill=-1.0)
            fn(name, tier)(ctypes.c_void_p(y.a.ctypes.data + 16), ctypes.c_void_p(x.a.ctypes.data + 16), L_(0))
            lo, hi = y.guards()
            report("U0", f"{name}", f"{tier}: n=0 (a multiple of 4, inside 'pre (t8103): n a multiple of 4'); y, x = end of buffer",
                   f"guard floats after y overwritten: {hi} (values {y.full[y.GUARD + 4: y.GUARD + 8].tolist()})",
                   "out-of-bounds write" if (lo or hi) else "ok")


# ------------------------------------------------------------------------------------------ gelu: huge x
def t_gelu_huge():
    xs = np.array([1.6e38, 1.7e38, 1.71e38, 3.0e38, np.finfo(np.float32).max, -3.0e38, np.inf, -np.inf], np.float32)
    want = NS["gelu"](xs.astype(np.float64))
    for tier in ("t8103", "c99"):
        y, x = Arr((8,), fill=0.0), Arr((8,), fill=xs)
        fn("gelu", tier)(y.ptr(), x.ptr(), L_(8))
        got = y.a.astype(np.float64)
        bad = [(float(xs[i]), float(got[i]), float(want[i])) for i in range(8)
               if not (got[i] == want[i] or abs(got[i] - want[i]) <= 1e-6 + 1e-6 * abs(want[i])
                       or (np.isnan(got[i]) and np.isnan(want[i])))]
        report("G1", "gelu", f"{tier}: x = {xs.tolist()}",
               f"(x, got, law) outside tol abs 1e-6 rel 1e-6: {bad}", "wrong-result" if bad else "ok")


# ------------------------------------------------------------------------------------------ ln
def run_ln(tier, x, g, b, L, ld, guard=True):
    D = 256
    xa = Arr((D, ld), fill=0.0); xa.a[...] = x
    ya = Arr((D, ld), fill=np.nan)
    ga = Arr((D,), fill=g)
    ba = None if b is None else Arr((D,), fill=b)
    fn("ln", tier)(ya.ptr(), xa.ptr(), ga.ptr(), ba.ptr() if ba else ctypes.c_void_p(0), L_(L), L_(ld))
    return ya, xa


def ln_law(x, g, b, L):
    return NS["ln0"](x[:, :L].astype(np.float64), g.astype(np.float64), None if b is None else b.astype(np.float64))


def t_ln():
    D = 256
    g = rng.uniform(0.5, 1.5, D).astype(np.float32)
    # L1: ld = L = 3 (no stated precondition ties ld to L)
    L, ld = 3, 3
    x = rng.normal(0.5, 3, (D, ld)).astype(np.float32)
    for tier in ("t8103", "c99"):
        y, xa = run_ln(tier, x, g, None, L, ld)
        err = np.abs(y.a[:, :L] - ln_law(x, g, None, L)).max()
        report("L1", "ln", f"{tier}: L=3 ld=3", f"guards after y overwritten: {y.guards()[1]} floats; "
               f"max err {err:.3g}", "out-of-bounds write" if not y.guards_ok() else ("ok" if err < 1e-5 else "wrong-result"))
    # L2: L = 1, ld = 64: columns written beyond L
    L, ld = 1, 64
    x = rng.normal(0.5, 3, (D, ld)).astype(np.float32)
    y, _ = run_ln("t8103", x, g, None, L, ld)
    touched = int((~np.isnan(y.a[:, L:])).any(0).sum())
    report("L2", "ln", "t8103: L=1 ld=64 (y prefilled NaN)", f"columns of y beyond L written: {touched} (cols 1..{touched})",
           "unstated-precondition (writes y[:, L:ceil8(L)])" if touched else "ok")
    # L3: large magnitude
    for scale in (1e18, 1e20, 1e30):
        L, ld = 8, 32
        x = (rng.normal(0, 1, (D, ld)) * scale).astype(np.float32)
        want = ln_law(x, g, None, L)
        for tier in ("t8103", "c99"):
            y, _ = run_ln(tier, x, g, None, L, ld)
            err = np.abs(y.a[:, :L] - want)
            report("L3", "ln", f"{tier}: x ~ N(0, {scale:g}) L=8 ld=32", f"max err {np.nanmax(err) if np.isfinite(err).any() else np.nan:.3g}; "
                   f"nonfinite {int((~np.isfinite(y.a[:, :L])).sum())}; got[0:3,0] {y.a[:3, 0].tolist()} law {want[:3, 0].tolist()}",
                   "wrong-result" if not (err <= 4e-6 + 4e-6 * np.abs(want)).all() else "ok")
    # L4: constant column (variance 0): law gives exactly 0
    L, ld = 8, 32
    for c in (0.1, 3.3, 1000.1):
        x = np.full((D, ld), c, np.float32)
        for tier in ("t8103", "c99"):
            y, _ = run_ln(tier, x, g, None, L, ld)
            err = float(np.abs(y.a[:, :L]).max())
            report("L4", "ln", f"{tier}: constant column x = {c} (var 0)", f"law 0, max |got| {err:.3g} (tol abs 4e-6)",
                   "wrong-result" if err > 4e-6 else "ok")
    # L5: mean offset, small spread
    for mu, sd in ((100, 1), (1000, 1), (1000, 30)):
        L, ld = 64, 96
        x = rng.normal(mu, sd, (D, ld)).astype(np.float32)
        want = ln_law(x, g, None, L)
        for tier in ("t8103", "c99"):
            y, _ = run_ln(tier, x, g, None, L, ld)
            err = np.abs(y.a[:, :L] - want)
            exc = float((err - (4e-6 + 4e-6 * np.abs(want))).max())
            report("L5", "ln", f"{tier}: x ~ N({mu}, {sd}) L=64 ld=96", f"max err {err.max():.3g}, worst excess over tol {exc:+.3g}",
                   "wrong-result" if exc > 0 else "ok")
    # L6: L = 0
    y, _ = run_ln("t8103", np.zeros((D, 32), np.float32), g, None, 0, 32)
    touched = int((~np.isnan(y.a)).any(0).sum())
    report("L6", "ln", "t8103: L=0 ld=32", f"columns written: {touched}", "unstated-precondition (L >= 1)" if touched else "ok")


# ------------------------------------------------------------------------------------------ softmax
def t_softmax():
    # S1: ld = L = 4 (rows overlap the 8-wide column group)
    M, L, ld = 5, 4, 4
    s = rng.normal(0, 4, (M, ld)).astype(np.float32)
    want = NS["softmax0"](s[:, :L].astype(np.float64))
    for tier in ("t8103", "c99"):
        a = Arr((M, ld), fill=s)
        fn("softmax", tier)(a.ptr(), L_(M), L_(L), L_(ld))
        err = float(np.abs(a.a[:, :L] - want).max())
        report("S1", "softmax", f"{tier}: M=5 L=4 ld=4", f"guards after s overwritten: {a.guards()[1]}; max err {err:.3g}",
               "out-of-bounds write" if not a.guards_ok() else ("wrong-result" if err > 1e-6 else "ok"))
    # S2: L = 1, ld = 64: columns beyond L are rewritten (s is io)
    M, L, ld = 6, 1, 64
    s = rng.normal(0, 4, (M, ld)).astype(np.float32)
    a = Arr((M, ld), fill=s)
    fn("softmax", "t8103")(a.ptr(), L_(M), L_(L), L_(ld))
    changed = int((a.a[:, L:] != s[:, L:]).any(0).sum())
    report("S2", "softmax", "t8103: M=6 L=1 ld=64 (io)", f"columns beyond L modified: {changed}",
           "unstated-precondition (rewrites s[:, L:ceil8(L)])" if changed else "ok")
    # S3: masked entries get exp(-87.33654) not 0
    M, L, ld = 4, 8, 32
    s = np.zeros((M, ld), np.float32); s[1:] = -np.inf
    a = Arr((M, ld), fill=s)
    fn("softmax", "t8103")(a.ptr(), L_(M), L_(L), L_(ld))
    report("S3", "softmax", "t8103: column [0, -inf, -inf, -inf]", f"law [1, 0, 0, 0]; got {a.a[:, 0].tolist()}",
           "none (inside abs tol 1e-7; approximation not labeled in softmax \\cap)")
    # S4: L = 0
    a = Arr((4, 32), fill=1.0)
    fn("softmax", "t8103")(a.ptr(), L_(4), L_(0), L_(32))
    changed = int((a.a != 1.0).any(0).sum())
    report("S4", "softmax", "t8103: M=4 L=0 ld=32 (law: nothing to do)", f"columns modified: {changed}",
           "unstated-precondition (L >= 1)" if changed else "ok")
    # S5: M = 0 crashes (child process)
    code = ("import sys,ctypes;sys.path.insert(0,'.');import counsel_common as cc;from counsel_common import Arr;"
            "a=Arr((1,32),fill=0.0);f=cc.lib().ilk_softmax__t8103;f.restype=None;"
            "f(a.ptr(),ctypes.c_long(0),ctypes.c_long(8),ctypes.c_long(32));print('returned')")
    r = subprocess.run([sys.executable, "-I", "-c", "import os;os.chdir(%r);" % str(cc.COUNSEL) + code],
                       capture_output=True, text=True, timeout=60)
    report("S5", "softmax", "t8103: M=0 L=8 ld=32", f"child exit {r.returncode} ({'SIGSEGV' if r.returncode == -11 else r.stdout.strip()})",
           "crash" if r.returncode < 0 else "ok")
    code_c = code.replace("__t8103", "__c99")
    r = subprocess.run([sys.executable, "-I", "-c", "import os;os.chdir(%r);" % str(cc.COUNSEL) + code_c],
                       capture_output=True, text=True, timeout=60)
    report("S5c", "softmax", "c99: M=0 L=8 ld=32", f"child exit {r.returncode} {r.stdout.strip()}", "crash" if r.returncode < 0 else "ok")


# ------------------------------------------------------------------------------------------ rope
def t_rope():
    L, ld = 5, 5
    x = rng.normal(0, 1, (512, ld)).astype(np.float32)
    cs = rng.uniform(-1, 1, (32, ld)).astype(np.float32)
    sn = rng.uniform(-1, 1, (32, ld)).astype(np.float32)
    want = NS["rope_rows"](x[:, :L].astype(np.float64), cs[:, :L].astype(np.float64), sn[:, :L].astype(np.float64), 8)
    for tier in ("t8103", "c99"):
        xa, ca, sa = Arr((512, ld), fill=x), Arr((32, ld), fill=cs), Arr((32, ld), fill=sn)
        fn("rope", tier)(xa.ptr(), ca.ptr(), sa.ptr(), L_(L), L_(ld))
        err = float(np.abs(xa.a[:, :L] - want).max())
        report("R1", "rope", f"{tier}: L=5 ld=5", f"guards after x overwritten: {xa.guards()[1]}; max err {err:.3g}",
               "out-of-bounds write" if not xa.guards_ok() else ("wrong-result" if err > 1e-5 else "ok"))
    L, ld = 1, 32
    x = rng.normal(0, 1, (512, ld)).astype(np.float32)
    xa = Arr((512, ld), fill=x)
    ca, sa = Arr((32, ld), fill=0.5), Arr((32, ld), fill=0.5)
    fn("rope", "t8103")(xa.ptr(), ca.ptr(), sa.ptr(), L_(L), L_(ld))
    changed = int((xa.a[:, L:] != x[:, L:]).any(0).sum())
    report("R2", "rope", "t8103: L=1 ld=32 (io)", f"columns beyond L modified: {changed}",
           "unstated-precondition (rewrites x[:, L:ceil8(L)])" if changed else "ok")


# ------------------------------------------------------------------------------------------ geglu
def t_geglu():
    L, ld = 7, 7
    gu = rng.normal(0, 3, (768, ld)).astype(np.float32)
    want = NS["gelu"](gu[:384, :L].astype(np.float64)) * gu[384:, :L]
    for tier in ("t8103", "c99"):
        g, ga = Arr((384, ld), fill=np.nan), Arr((768, ld), fill=gu)
        fn("geglu", tier)(g.ptr(), ga.ptr(), L_(L), L_(ld))
        err = float(np.abs(g.a[:, :L] - want).max())
        report("E1", "geglu", f"{tier}: L=7 ld=7", f"guards after g overwritten: {g.guards()[1]}; max err {err:.3g}",
               "out-of-bounds write" if not g.guards_ok() else ("wrong-result" if err > 1e-5 else "ok"))
    for sd in (3, 10, 30):
        L, ld = 96, 96
        gu = rng.normal(0, sd, (768, ld)).astype(np.float32)
        want = NS["gelu"](gu[:384, :L].astype(np.float64)) * gu[384:, :L].astype(np.float64)
        for tier in ("t8103", "c99"):
            g, ga = Arr((384, ld), fill=np.nan), Arr((768, ld), fill=gu)
            fn("geglu", tier)(g.ptr(), ga.ptr(), L_(L), L_(ld))
            err = np.abs(g.a[:, :L] - want)
            exc = err - (3e-6 + 3e-6 * np.abs(want))
            i = np.unravel_index(int(np.argmax(exc)), exc.shape)
            report("E2", "geglu", f"{tier}: gu ~ N(0, {sd}) L=96", f"max err {err.max():.3g}; worst excess over tol {exc.max():+.3g} "
                   f"at gate {gu[i[0], i[1]]:.4g}, up {gu[384 + i[0], i[1]]:.4g}; {int((exc > 0).sum())} of {exc.size} out of tol",
                   "wrong-result" if exc.max() > 0 else "ok")


# ------------------------------------------------------------------------------------------ bias
def t_bias():
    for L, Lp in ((5, 5), (3, 6)):
        pos = np.arange(L, dtype=np.int32)
        seg = np.zeros(L, np.int32)
        want_g = NS["mask_bias"](pos.astype(np.int64), seg.astype(np.int64), L, Lp, False)
        for tier in ("t8103", "c99"):
            bg, bl = Arr((Lp, Lp), fill=np.nan), Arr((Lp, Lp), fill=np.nan)
            pa, sa = Arr((L,), np.int32, fill=pos), Arr((L,), np.int32, fill=seg)
            fn("bias", tier)(bg.ptr(), bl.ptr(), pa.ptr(), sa.ptr(), L_(L), L_(Lp))
            ok = np.array_equal(bg.a, want_g)
            report("B1", "bias", f"{tier}: L={L} Lp={Lp}", f"guards after bg/bl overwritten: {bg.guards()[1]}/{bl.guards()[1]}; bg == law: {ok}",
                   "out-of-bounds write" if not (bg.guards_ok() and bl.guards_ok()) else ("ok" if ok else "wrong-result"))
    # extreme positions: 32-bit wrap in |pos_m - pos_l|
    pos = np.array([2**31 - 10, -2**31 + 10, -2**31, 0], np.int32)
    seg = np.zeros(4, np.int32)
    L, Lp = 4, 32
    want_l = NS["mask_bias"](pos.astype(np.int64), seg.astype(np.int64), L, Lp, True)
    for tier in ("t8103", "c99"):
        bg, bl = Arr((Lp, Lp), fill=np.nan), Arr((Lp, Lp), fill=np.nan)
        pa, sa = Arr((L,), np.int32, fill=pos), Arr((L,), np.int32, fill=seg)
        fn("bias", tier)(bg.ptr(), bl.ptr(), pa.ptr(), sa.ptr(), L_(L), L_(Lp))
        diff = np.argwhere(bl.a != want_l)
        report("B2", "bias", f"{tier}: pos = [2^31-10, -2^31+10, -2^31, 0], seg 0", f"bl entries differing from law: {len(diff)} "
               f"{[(int(m), int(l), float(bl.a[m, l]), float(want_l[m, l])) for m, l in diff[:4]]}",
               "wrong-result" if len(diff) else "ok")


# ------------------------------------------------------------------------------------------ gemm
def run_gemm(tier, C, Z0, P, Q, I, J, K, ldc, ldz, ldp, ldq):
    f = fn("gemm", tier)
    f(C.ptr(), Z0.ptr() if Z0 is not None else ctypes.c_void_p(0), P.ptr(), Q.ptr(), L_(I), L_(J), L_(K),
      L_(ldc), L_(ldz), L_(ldp), L_(ldq))


def t_gemm():
    # M1: decide's biggest shapes: scores with a -inf mask, K = 64, I = J = 1536; and s·v with K = 1536
    I = J = 1536
    for (K, masked) in ((64, True), (1536, False)):
        P = Arr((K, I), fill=rng.normal(0, 1, (K, I)).astype(np.float32))
        Q = Arr((K, J), fill=rng.normal(0, 1, (K, J)).astype(np.float32))
        Z = None
        if masked:
            z = np.where(rng.uniform(0, 1, (J, I)) < 0.5, -np.inf, 0.0).astype(np.float32)
            Z = Arr((J, I), fill=z)
        want = (Z.a.astype(np.float64) if Z is not None else 0.0) + Q.a.astype(np.float64).T @ P.a.astype(np.float64)
        for tier in ("t8103", "c99") if K == 64 else ("t8103",):
            C = Arr((J, I), fill=np.nan)
            run_gemm(tier, C, Z, P, Q, I, J, K, I, I, I, J)
            got = C.a.astype(np.float64)
            with np.errstate(invalid="ignore"):
                err = np.where(np.isinf(want) & (got == want), 0.0, np.abs(got - want))
                exc = float((err - (2e-4 + 2e-5 * np.where(np.isfinite(want), np.abs(want), 0))).max())
            report("M1", "gemm", f"{tier}: I=J=1536 K={K} Z0={'-inf/0 mask' if masked else 'null'}",
                   f"worst excess over tol {exc:+.3g}; guards ok {C.guards_ok()}", "wrong-result" if exc > 0 else "ok")
    # M2: C aliases P (in place, as a caller might do for a square update); no \cap pre forbids it
    I, J, K = 32, 64, 32
    p = rng.normal(0, 1, (K, I)).astype(np.float32)
    q = rng.normal(0, 1, (K, J)).astype(np.float32)
    want = q.astype(np.float64).T @ p.astype(np.float64)
    for tier in ("t8103", "c99"):
        buf = Arr((max(J, K), I), fill=0.0)
        buf.a[:K] = p
        Q = Arr((K, J), fill=q)
        run_gemm(tier, buf, None, buf, Q, I, J, K, I, I, I, J)
        err = float(np.abs(buf.a[:J] - want).max())
        report("M2", "gemm", f"{tier}: C == P (I=32, J=64, K=32)", f"max err {err:.3g}",
               "unstated-precondition (C must not alias P/Q)" if err > 1e-3 else "ok")
    # M3: subnormal products (AMX flush-to-zero?)
    I = J = 32
    K = 4
    P = Arr((K, I), fill=np.float32(1e-20))
    Q = Arr((K, J), fill=np.float32(1e-20))
    for tier in ("t8103", "c99"):
        C = Arr((J, I), fill=np.nan)
        run_gemm(tier, C, None, P, Q, I, J, K, I, I, I, J)
        report("M3", "gemm", f"{tier}: P = Q = 1e-20 (products 1e-40, subnormal), K=4",
               f"law 4e-40; got {float(C.a[0, 0]):.4g}", "none (inside abs tol 2e-4)" if C.a[0, 0] != np.float32(4e-40) else "ok (exact)")


TESTS = {"unary_n0": t_unary_n0, "gelu_huge": t_gelu_huge, "ln": t_ln, "softmax": t_softmax, "rope": t_rope,
         "geglu": t_geglu, "bias": t_bias, "gemm": t_gemm}

if __name__ == "__main__":
    for name in sys.argv[1:] or TESTS:
        print(f"==== {name}")
        TESTS[name]()
