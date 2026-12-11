#!/usr/bin/env python3
"""The Neural Engine on a DFT-as-matmul, measured (run on cake with proto/.venv-coreml's python; never on gold).

A 1D transform along one axis of a 3D field is a matrix product F[N,N] @ X[N, N*N]. This builds that product as a Core ML program with fp16
compute, runs it on CPU+ANE and on CPU only, and compares both with float64, plain and with the hi/lo split (x = hi + lo, both fp16, three
products) that recovers fp32-like accuracy if the engine accumulates in fp32.
    python npu_probe.py [N]"""
import sys, time
import numpy as np
import coremltools as ct
from coremltools.converters.mil import Builder as mb

N = int(sys.argv[1]) if len(sys.argv) > 1 else 64
M = N * N
rng = np.random.default_rng(0)
k = np.fft.fftfreq(N, 1 / N)
# a field of columns with a steep spectrum, so that the small scales are 1e-4 .. 1e-6 of the largest, as in the runs
X = np.fft.ifft(np.fft.fft(rng.standard_normal((N, M)), axis=0) / (1 + k[:, None] ** 2) ** 1.5, axis=0).real
X /= X.std()
F = np.cos(2 * np.pi * np.outer(np.arange(N), np.arange(N)) / N)          # the real part of the DFT matrix: enough to measure the product


def build(W, units):
    @mb.program(input_specs=[mb.TensorSpec(shape=(N, M))])
    def p(x):
        return mb.matmul(x=W.astype(np.float32), y=x)
    m = ct.convert(p, convert_to="mlprogram", compute_precision=ct.precision.FLOAT16, compute_units=units, minimum_deployment_target=ct.target.macOS14)
    return m


def run(m, x, reps=20):
    inp = list(m.get_spec().description.input)[0].name
    out = None
    for _ in range(3):
        out = m.predict({inp: x.astype(np.float16)})
    t0 = time.perf_counter()
    for _ in range(reps):
        out = m.predict({inp: x.astype(np.float16)})
    return list(out.values())[0].astype(np.float64), (time.perf_counter() - t0) / reps * 1e3


ref = F @ X
sc = np.abs(ref).max()
small = np.abs(ref) < 1e-3 * sc                                            # the part of the spectrum that is 1e-3 of the peak or less
res = {}
for name, units in (("ANE", ct.ComputeUnit.CPU_AND_NE), ("CPU", ct.ComputeUnit.CPU_ONLY)):
    m = build(F, units)
    got, ms = run(m, X)
    Fh = F.astype(np.float16).astype(np.float64)
    hi = X.astype(np.float16).astype(np.float64)
    lo = (X - hi).astype(np.float16).astype(np.float64)
    g1, _ = run(m, hi)                                                      # hi part through the engine
    g2, _ = run(m, lo)                                                      # lo part
    Fl = (F - Fh).astype(np.float16)
    ml = build(Fl.astype(np.float64), units)
    g3, _ = run(ml, hi)
    split = g1 + g2 + g3
    res[name] = (ms, float(np.abs(got - ref).max() / sc), float(np.abs(got - ref)[small].max() / sc), float(np.abs(split - ref).max() / sc))
    print(f"{name}: {ms:.3f} ms per [{N}x{N}]@[{N}x{M}]  plain fp16 error {res[name][1]:.1e} of peak ({res[name][2]:.1e} on the small-scale half)  hi/lo split (3 products) {res[name][3]:.1e}", flush=True)
