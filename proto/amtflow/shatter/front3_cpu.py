"""Optional spatial backend. First call builds a process-local shared library."""
import ctypes as ct
from functools import lru_cache
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile

import numpy as np

if __package__:
    from . import front3
else:
    import front3


def flags(system):
    return ["-std=c99", "-O3", "-fno-fast-math", "-ffp-contract=off",
            "-fPIC", "-dynamiclib" if system == "Darwin" else "-shared"]


def sources():
    path = Path(__file__)
    return dict(wrapper_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                c_sha256=hashlib.sha256(path.with_suffix(".c").read_bytes()).hexdigest())


@lru_cache(maxsize=1)
def _kernel():
    with tempfile.TemporaryDirectory() as tmp:
        library = Path(tmp) / "front3.so"
        identity = sources()
        options = flags("Darwin" if sys.platform == "darwin" else "Linux")
        subprocess.run(["cc", *options, Path(__file__).with_suffix(".c"), "-o", library], check=True)
        identity.update(compiler=subprocess.check_output(["cc", "--version"], text=True).splitlines()[0],
                        flags=options, library_sha256=hashlib.sha256(library.read_bytes()).hexdigest())
        fn = ct.CDLL(str(library)).front3_acceleration
        array = np.ctypeslib.ndpointer(np.float64, ndim=4, flags=("C_CONTIGUOUS", "ALIGNED"))
        fn.argtypes = [array, array, ct.c_ssize_t, ct.c_double, ct.c_double]
        fn.restype = None
        return fn, identity


def build():
    return _kernel()[1].copy()


def acceleration(u, setup):
    """Return the float64 interior acceleration for a cubic xyz-component field."""
    n = setup.n
    if type(n) is not int or n < 3 or u.shape != (n, n, n, 3) or u.dtype != np.float64:
        raise ValueError("expected float64 displacement of shape (n,n,n,3)")
    u = np.require(u, requirements=["C", "A"])
    out = np.empty((n-2, n-2, n-2, 3))
    _kernel()[0](u, out, n, front3.ALPHA, setup.dx**2)
    front3.check_finite(out, "acceleration", interior=True)
    return out
