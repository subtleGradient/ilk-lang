"""Unmetered, single-cell forward paths; never open a binding reference."""
import ctypes as ct
import json
import math
import sys
import time
from pathlib import Path

from sources import require, sha

GRIDS = ((36, 50), (48, 50), (48, 100), (48, 200))  # (fm, inverse step in fm^-1)


def synthetic(n):
    import numpy as np
    a = np.zeros((3, n))
    a[0] = 5
    a[0, :3] = 1
    for d in (1, 2):
        j = np.arange(n-d)
        a[d, :n-d] = -(j//3 == (j+d)//3).astype(float)
    return a


def av_assemble(libpath, grid):
    import numpy as np
    from ctypes import POINTER, byref, c_double, c_int
    lib = ct.CDLL(str(libpath.resolve()))
    lib.dbd_abi_ok.argtypes = []
    lib.dbd_abi_ok.restype = c_int
    require(ct.sizeof(c_double)==8 and ct.sizeof(c_int)==4 and lib.dbd_abi_ok()==1, "unexpected Fortran ABI")
    consts = lib.consts_
    consts.argtypes = [POINTER(c_int)] + [POINTER(c_double)] * 8
    consts.restype = None
    out = [c_double(math.nan) for _ in range(8)]
    ints = [c_int(i) for i in (1, 0, 1, 1, 0, 1, -1)]
    consts(byref(ints[0]), *(byref(x) for x in out))
    values = tuple(x.value for x in out)
    require(values == (197.327053, 134.9739, 139.5675, 938.27231, 939.56563,
                       1./137.035989, 2.7928474, -1.9130427), "consts(1) binary64/ABI mismatch")
    hc, _, _, p, n, *_ = values
    k = hc**2/(2*(p*n/(p+n)))
    R, den = grid
    h = 1./den
    size = R*den-1
    a = np.zeros((3, 2*size))
    step = k/h**2
    a[2, :-2] = -step
    pw = lib.av18pw_
    pw.argtypes = [POINTER(c_int)] * 7 + [POINTER(c_double)] * 2
    pw.restype = None
    args = [byref(x) for x in ints]
    for i in range(size):
        r = (i+1)*h
        v = (c_double*4)(*[math.nan]*4)
        pw(*args, byref(c_double(r)), v)
        require(v[1] == v[2], "asymmetric/nonfinite mixing")
        a[0, 2*i] = 2*step + v[0]
        a[0, 2*i+1] = 2*step + 6*k/r**2 + v[3]
        a[1, 2*i] = v[1]
    return a


def rounding():
    require(sys.float_info.mant_dig == 53 and sys.float_info.radix == 2 and
            sys.float_info.rounds == 1 and ct.CDLL(None).fegetround() == 0,
            "round-to-nearest binary64 required")


def solve(method, scratch, index=3, n=19198):
    from scipy.linalg import eig_banded
    rounding()
    start = time.monotonic_ns()
    if method == "T":
        scope = {}
        exec((scratch/"extracted.py").read_text(), scope)
        assemble = scope["assemble"]
    elif method == "C":
        assemble = lambda: av_assemble(scratch/"av18.so", GRIDS[index])
    elif method == "P":
        assemble = lambda: synthetic(n)
    else:
        raise ValueError("unknown forward path")
    a = assemble()
    energy = float(eig_banded(a, lower=True, eigvals_only=True, select="i", select_range=(0, 0))[0])
    elapsed = time.monotonic_ns()-start
    require(math.isfinite(energy), "nonfinite forward energy")
    raw = a.astype("<f8", copy=False).tobytes(order="C")
    return dict(E_MeV=energy, E_hex=energy.hex(), matrix_sha256=sha(raw), n=a.shape[1],
                elapsed_ns=elapsed), raw


if __name__ == "__main__":
    method, directory, index, label = sys.argv[1:]
    scratch = Path(directory)
    for trial in (("cold","warm1","warm2","warm3") if label=="trials" else (label,)):
        result, raw = solve(method, scratch, int(index))
        if trial == "cold":
            (scratch/"band.bin").write_bytes(raw)
        print(json.dumps(dict(trial=trial, **result), allow_nan=False), flush=True)
