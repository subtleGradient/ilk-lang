#!/usr/bin/env python3
"""Does anything we run map onto cake's Neural Engine at an accuracy the evidence accepts? The ANE multiplies fp16 matrices and convolves in fp16. Two
candidates, measured here in the best case for fp16 (inputs rounded to fp16, products accumulated in float32; the real engine can only be worse):

 1. the spectral solver's transforms as matrix products (DFT matrices, one per axis), the only matrix-shaped work in the 3D codes;
 2. the 1D shell code's differences (a convolution with [-1, 1]) on its own fields.
Reference: float64. Tolerances are amtflow.ilk's: rhs abs 2e-4 rel 1e-5, step abs 2e-5."""
import numpy as np

rng = np.random.default_rng(0)
h = lambda a: a.astype(np.float16).astype(np.float32)             # round to the ANE's number format


def dft_error(N):
    x = np.arange(N)
    F = np.exp(-2j * np.pi * np.outer(x, x) / N)
    # a smooth field with a spectrum like the runs' (energy ~ k^-4), unit rms
    k = np.fft.fftfreq(N, 1 / N)
    amp = 1 / (1 + k ** 2)
    f = np.fft.ifft(amp * np.exp(2j * np.pi * rng.random(N)) * N).real
    f /= f.std()
    ref = np.fft.fft(f)
    Fr, Fi = h(F.real), h(F.imag)
    got = (Fr @ h(f).astype(np.float32)) + 1j * (Fi @ h(f).astype(np.float32))
    return float(np.abs(got - ref).max() / np.abs(ref).max())


def diff_error():
    """a swirl L(r) on the shell grid, differenced in fp16 against float64: the relative error of dL/dm where L varies by a part in 1e3 per cell"""
    N = 800
    r = np.geomspace(0.21, 20, N)
    L = 0.0179 / (1 + (r / 0.7) ** 4) * (1 + 1e-3 * np.sin(r))
    d = np.diff(L)
    got = np.diff(h(L).astype(np.float16)).astype(np.float64)
    return float(np.abs(got - d).max() / np.abs(d).max())


for N in (16, 32, 64, 128):
    print(f"fp16 DFT matrix product, N={N}: worst error {dft_error(N):.1e} of the largest coefficient  (a 3D transform does three: about {3 * dft_error(N):.0e})")
print(f"fp16 first difference of a shell field varying 1e-3 per cell: worst error {diff_error():.1e} of the largest difference")
print("tolerance in the specs: 1e-5 relative (rhs), 1e-12 (lrun)")
