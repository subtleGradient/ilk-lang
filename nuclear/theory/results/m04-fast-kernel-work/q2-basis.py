#!/usr/bin/env python3
"""Does upstream q2_slater_batch depend on the choice of orthonormal orbitals?

Rotate the orbitals of bra and ket by random unitaries (as main()'s own U(N_q) check does for H) and compare the
three returned amplitudes (upstream Python): bare, sqrt-weighted and full-weighted.

Then the printed B(E2) values: main() once with the C kernels (checked equal to the Python elsewhere), keeping the
arguments of its B(E2) calls, then those calls again with every configuration's orbitals rotated by a random
determinant-1 unitary, which leaves the Slater determinants, and so the GCM matrices, unchanged.
"""
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "proto/m04core.ilk"))
import m04core  # noqa: E402

m04, calls = m04core.setup()
rng = np.random.default_rng(7)
for case, label in ((2, "12C pair"), (4, "6Li pair")):
    cu, cv, al, bt, gm, pr, nus = calls["q2"][case]

    def rotate(cfg):
        qp, _ = np.linalg.qr(rng.normal(size=cfg[6].shape) + 1j * rng.normal(size=cfg[6].shape))
        qn, _ = np.linalg.qr(rng.normal(size=cfg[7].shape) + 1j * rng.normal(size=cfg[7].shape))
        return (*cfg[:6], cfg[6] @ qp, cfg[7] @ qn, *cfg[8:]), np.linalg.det(qp) * np.linalg.det(qn)

    take = slice(0, 40)
    ref = m04.q2_slater_batch(cu, cv, al[take], bt[take], gm[take], pr[take], nus)
    (ru, du), (rv, dv) = rotate(cu), rotate(cv)
    new = m04.q2_slater_batch(ru, rv, al[take], bt[take], gm[take], pr[take], nus)
    phase = np.conj(du) * dv  # the determinant's overall phase under the rotation
    for i, name in enumerate(("bare", "sqrt(1+Sig)", "(1+Sig)")):
        num = max(np.max(np.abs(new[nu][i] / phase - ref[nu][i])) for nu in nus)
        den = max(np.max(np.abs(ref[nu][i])) for nu in nus)
        print(f"{label:9s} {name:12s} max change under orbital rotation / max amplitude = {num / den:.2e}")


def special_unitary(n):
    q, _ = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    return q * np.linalg.det(q) ** (-1.0 / n)


def printed():
    import contextlib
    import io
    full = m04core.load_upstream()
    m04core.install(full)
    kept = []
    for name in ("eval_be2_gcm", "eval_be2_full_k"):
        def keep(*args, _fn=getattr(full, name), **kw):
            res = _fn(*args, **kw)
            kept.append((_fn, args, kw, res))
            return res
        setattr(full, name, keep)
    with contextlib.redirect_stdout(io.StringIO()):
        full.main()
    prep = full.MultiWidthGCMEngine.prep_config
    labels = ("6Li 3+->1+", "6Li 1+->3+", "12C 0+->2+", "12C 2+->0+")
    for label, (fn, args, kw, ref) in zip(labels, kept):
        runs = []
        for _ in range(8):
            cache = {}

            def rotated(self, *a, _cache=cache):
                key = b"".join(np.asarray(x).tobytes() for x in a)
                if key not in _cache:
                    c = prep(self, *a)
                    _cache[key] = (*c[:6], c[6] @ special_unitary(len(c[0])), c[7] @ special_unitary(len(c[3])), *c[8:])
                return _cache[key]

            full.MultiWidthGCMEngine.prep_config = rotated
            runs.append(fn(*args, **kw))
            full.MultiWidthGCMEngine.prep_config = prep
        a = np.array(runs)
        # columns: e_i - e_f, Sig, B bare, B Plebanski, B sqrt-weighted (gcm also returns B full-weighted)
        for col, name in ((2, "bare"), (4, "sqrt(1+Sig)"), (5, "(1+Sig)")):
            if col < a.shape[1]:
                print(f"{label}  B(E2) {name:12s} printed basis {ref[col]:9.4f}   8 random bases: "
                      f"{a[:, col].min():9.4f} .. {a[:, col].max():9.4f} e^2 fm^4")


printed()
