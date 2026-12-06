"""Alternative worker forward entry point. See README for registration gates."""
import ast
import base64
import ctypes as ct
import hashlib
import json
import math
from pathlib import Path
import sys
import time
import zlib

double_p = ct.POINTER(ct.c_double)
BANK_SHA = "3badc1f24c8b44eeef5b2770a6fdb28dffbc44be23ab2913b80d5f23531d6301"


def library(path):
    lib = ct.CDLL(str(path.resolve()))
    lib.strict_ready.argtypes = []
    lib.strict_t.argtypes = [double_p, double_p]
    lib.strict_lowest.argtypes = [ct.c_int, double_p, double_p]
    if sys.byteorder != "little" or not lib.strict_ready():
        raise ValueError("need little-endian binary64 RN with gradual underflow")
    return lib


def preflight(n):
    band = (ct.c_double * (3*n))()
    for j in range(n):
        band[j] = 1 if j < 3 else 5
        for d in (1, 2):
            if j+d < n:
                band[d*n+j] = -1. if j//3 == (j+d)//3 else -0.
    return band


def lowest(lib, band, n):
    energy = ct.c_double()
    if not lib.strict_lowest(n, band, ct.byref(energy)) or not math.isfinite(energy.value):
        raise ValueError("scalar band reduction/selection failed")
    return energy.value


def trials(method, scratch, index, label):
    lib = library(scratch/"primary.so")
    if method == "T":
        n = 1920
        tree = ast.parse((scratch/"extracted.py").read_text())
        encoded, = [ast.literal_eval(s.value) for s in tree.body if isinstance(s, ast.Assign)
                    and any(isinstance(t, ast.Name) and t.id == "STEP12_BANK_B85"
                            for t in s.targets)]
        def unpack():
            return zlib.decompress(base64.b85decode(encoded))
        prepared = (scratch/"bank.bin").read_bytes()
        if (len(prepared) != 385*8 or hashlib.sha256(prepared).hexdigest() != BANK_SHA
                or unpack() != prepared):
            raise ValueError("wrong M03 bank")

        def assemble():
            band = (ct.c_double * (3*n))()
            if not lib.strict_t((ct.c_double*385).from_buffer_copy(unpack()), band):
                raise ValueError("T assembly failed")
            return band
    elif method == "P":
        n = 19198
        def assemble():
            return preflight(n)
    elif method == "C":
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        from forward import GRIDS, av_assemble
        grid = GRIDS[index]
        n = 2*(grid[0]*grid[1]-1)
        def assemble():
            matrix = av_assemble(scratch/"av18.so", grid)
            return (ct.c_double*(3*n)).from_buffer(matrix)
    else:
        raise ValueError("unknown method")
    for trial in (("cold","warm1","warm2","warm3") if label == "trials" else (label,)):
        start = time.monotonic_ns()
        band = assemble()
        energy = lowest(lib, band, n)
        elapsed = time.monotonic_ns()-start
        raw_band = bytes(band)
        if trial == "cold":
            (scratch/"band.bin").write_bytes(raw_band)
        print(json.dumps(dict(trial=trial, E_MeV=energy, E_hex=energy.hex(),
                              matrix_sha256=hashlib.sha256(raw_band).hexdigest(),
                              n=n, elapsed_ns=elapsed), allow_nan=False), flush=True)


if __name__ == "__main__":
    method, scratch, index, label = sys.argv[1:]
    trials(method, Path(scratch), int(index), label)
