"""Called by replay.sh inside the disposable ILK package root."""
import ctypes as ct
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import statistics
import struct
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, str(Path("proto/hatom.ilk").resolve()))
from hooks import counts, reference

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/"ilk"))
import ilk

FIXTURES = [(2, 750, 50), (2, 6000, 50)] + [(n, 30000, 50) for n in (1000, 4000, 16000, 64000)]
PRICES = (1, 1, 4, 1, 1)
REPEATS = 20


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def bind(lib, name, restype, *argtypes):
    fn = getattr(lib, name)
    fn.argtypes, fn.restype = argtypes, restype
    return fn


def audit(lib, fixture):
    n, rq, b = fixture
    i32p = ct.POINTER(ct.c_int32)
    dims = [ct.c_long]*3
    Words, Gas = ct.c_int32*3, ct.c_int32*10
    plain, metered, diagnostic = Words(), Words(), Words()
    gas, tracegas = Gas(), Gas()
    capacity = (b+2)*(n+1)
    buf = (ct.c_uint8*capacity)()
    bind(lib, "ilk_h_fd__c99", None, i32p, *dims)(plain, *fixture)
    bind(lib, "ilk_h_fd_gas__c99", None, i32p, i32p, *dims)(metered, gas, *fixture)
    trace_fn = bind(lib, "hatom_trace", ct.c_long, i32p, i32p, *dims, ct.POINTER(ct.c_uint8))
    size = trace_fn(diagnostic, tracegas, *fixture, buf)
    want, path = reference(*fixture)
    require(tuple(plain) == tuple(metered) == tuple(diagnostic) == want, f"{fixture}: output words")
    observed_path = bytes(memoryview(buf)[:size])
    require(size == len(path) and observed_path == path, f"{fixture}: ordered trace")
    rows = [gas[:5], gas[5:]]
    status = plain[0]
    require(tracegas[:] == gas[:] and rows == counts(n, b, status), f"{fixture}: gas classes")
    costs = [sum(v*p for v, p in zip(row, PRICES)) for row in rows]
    solve = 2*(9*n-5)+2 if status else (b+2)*(9*n-5)+3*b+4
    require(costs == [6*n+16, solve], f"{fixture}: priced gas")
    require(status == int(rq == 750), f"{fixture}: expected bracket outcome")
    energy = struct.unpack("<d", struct.pack("<ii", *plain[1:]))[0]
    if rq == 750:
        require(plain[:] == [1, 0, 0] and costs == [28, 28], "tiny NO_LEVEL regression")
    if rq == 6000:
        require(abs(energy + (1+math.sqrt(2))/8) <= 2**-49, "two-point eigenvalue")
        # 2*N endpoint pivots, 2 endpoint decisions, first midpoint's N pivots
        # then its decision (move lo); next midpoint is -0.25, first pivot clamped.
        require(path[8:10] == bytes([5, 3]) and costs == [28, 830], "two-point guard regression")
    return dict(N=n, Rq=rq, B=b, plain_words=plain[:], metered_words=metered[:],
                trace_bytes=size, trace_sha256=hashlib.sha256(observed_path).hexdigest(),
                counts=rows, setup_gas=costs[0], solve_gas=costs[1], total_gas=sum(costs),
                hartree=None if status else energy,
                relative_error=abs(energy+0.5)/0.5 if rq == 30000 else None)


def stats(samples):
    return dict(samples_ns=samples, min_ns=min(samples), median_ns=statistics.median(samples))


def timings(fixture, words):
    result = {}
    for split, phases in enumerate([["whole"], ["setup", "solve"]]):
        cmd = ["./timer", *map(str, fixture), str(split)]

        def parse(line):
            fields = list(map(int, line.split()))
            require(len(fields) == 5 and fields[:3] == words, f"timer words {fixture}: {line!r}")
            return fields[-len(phases):]

        cold, launches = [], []
        for _ in range(REPEATS):
            start = time.perf_counter_ns()
            with subprocess.Popen(cmd + ["1"], stdout=subprocess.PIPE) as proc:
                line = proc.stdout.readline()
                launches.append(time.perf_counter_ns() - start)
                require(proc.wait() == 0, f"timer launch {fixture}")
            cold.append(parse(line))
        warm = [parse(line) for line in subprocess.check_output(cmd + [str(REPEATS+1)]).splitlines()]
        require(len(warm) == REPEATS+1, f"warm repeats {fixture}")
        mode = "split" if split else "whole"
        result[mode] = {"process_cold_to_answer": stats(launches)}
        for label, rows in [("cold", cold), ("warm", warm[1:])]:
            result[mode][label] = {key: stats(list(series)) for key, series in zip(phases, zip(*rows))}
    return result


def main(host):
    proto = Path("proto")
    ext = "dylib" if sys.platform == "darwin" else "so"
    library = (proto/f"build/hatom/scratch/libhatom.{ext}").resolve()
    lib = ct.CDLL(str(library))
    ledger = json.loads((proto/"ledger.json").read_text())
    cells = ledger["cells"]
    require(len(cells) == 2 and all(c["cases"] == 6 and c["status"] == "pass" for c in cells.values()),
            "expected fresh six-case ILK passes for both C99 columns")
    pin = ledger["toolchains"][ledger["history"][-1]["toolchain"]]
    require(pin["ilk.py"] == hashlib.sha256(Path(ilk.__file__).read_bytes()).hexdigest()[:16],
            "check used a different ILK revision than this worktree")
    rows = []
    for fixture in FIXTURES:
        row = audit(lib, fixture)
        row["timing"] = timings(fixture, row["plain_words"])
        rows.append(row)
    passing = [r for r in rows if r["Rq"] == 30000 and r["relative_error"] <= 1e-6]
    cheapest = min(passing, key=lambda r: r["total_gas"], default=None)
    report = dict(schedule="W0/v1-UNRATIFIED", host=host, hostname=platform.node(),
                  platform=platform.platform(), backend="c99", precision="binary64", threads=1,
                  library_sha256=hashlib.sha256(library.read_bytes()).hexdigest(),
                  ilk_cells=cells, toolchains=ledger["toolchains"],
                  cflags=ilk.cflags(),
                  price_classes=["fadd_sub", "fmul", "fdiv", "fcmp", "integer_data"],
                  prices=PRICES, count_rows=["setup", "solve"], fixtures=rows,
                  timing_protocol="20 process-cold launches per mode; warm = one discarded + 20, "
                                  "single native calls. Whole and split are independent runs. "
                                  "Launch includes loader, printing and pipe delivery; no cache flush "
                                  "or clock-overhead subtraction. Power and frequency uncontrolled.",
                  calibration=dict(label="retrospective numerical calibration only", Rq=30000,
                                   continuum_hartree=-0.5, relative_tolerance=1e-6,
                                   cheapest_passing_N=cheapest["N"] if cheapest else None))
    dest = Path(__file__).resolve().parent/"results"/f"{host}.json"
    dest.parent.mkdir(exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=dest.parent, delete=False) as f:
        json.dump(report, f, indent=2, allow_nan=False)
        f.write("\n")
    os.replace(f.name, dest)
    print(dest)


if __name__ == "__main__":
    main(sys.argv[1])
