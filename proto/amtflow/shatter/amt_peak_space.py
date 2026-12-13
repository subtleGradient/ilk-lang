"""Spatial dispersion audit of the archived seed-41 skew sample (PP 1847–73, 701)."""
import hashlib
from pathlib import Path
import sys

import numpy as np

import amt_record
import amt_skew_exact


N = 48
SITE = (42, 20, 37)
AXES = (1, 2, 3)
SHA = "7b0c3075c2b6f98e5f4c080ef0661fd6223696c684a8367ac79c4684f256dc11"
K = np.arange(-24, 25)


def lift(a):
    """Fourier series in signed order. Each alternating axis becomes a cosine."""
    f = np.fft.fftn(a, axes=AXES, norm="forward")
    for axis in AXES:
        f = f.take(K % N, axis=axis)
        np.moveaxis(f, axis, 0)[[0, -1]] *= .5
    return f


def real(a):
    np.testing.assert_allclose(a.imag, 0, atol=1e-13*np.max(abs(a)))
    return a.real.copy()


def sample(f):
    # Fold aliases only AFTER propagation; +/-24 can evolve differently.
    for axis in AXES:
        a = np.moveaxis(f, axis, 0)
        a = np.concatenate((a[:1]+a[-1:], a[1:-1]))
        f = np.moveaxis(a, 0, axis)
    return real(np.fft.ifftn(np.fft.ifftshift(f, axes=AXES), axes=AXES, norm="forward"))


def neighborhood(f, coarse):
    offsets = np.arange(-16, 17)/4
    for x in SITE:
        basis = np.exp(2j*np.pi/N*np.outer(x+offsets, K))
        f = np.tensordot(f, basis, axes=(1, 1))
    fine = real(f)
    np.testing.assert_allclose(fine[:, ::4, ::4, ::4], patch(coarse, 4), atol=1e-20)
    return fine


def operator(f, n):
    k = 2*np.pi*K/N
    if n:
        h = N/n
        k = np.sin(k*h)/h
        if n == N:
            k[[0, -1]] = 0
    q = np.stack(np.meshgrid(k, k, k, indexing="ij"))
    w = np.linalg.norm(q, axis=0)
    np.divide(q, w, out=q, where=w != 0)
    e, b = f[:3], f[3:]
    # Indexed lower planes: e'=-curl b, b'=curl e. Generator/w on w!=0.
    turn = 1j*np.concatenate((-np.cross(q, b, axis=0), np.cross(q, e, axis=0)))
    stationary = np.concatenate([q*np.sum(q*a, axis=0) for a in (e, b)])
    stationary[:, w == 0] = f[:, w == 0]

    def advance(ct):
        return stationary + np.cos(w*ct)*(f-stationary) + np.sin(w*ct)*turn

    return advance, stationary


def patch(a, r):
    return a[(slice(None), *(slice(x-r, x+r+1) for x in SITE))]


def peak(level, scale=1):
    pos = np.unravel_index(level.argmax(), level.shape)
    return round(float(level[pos]), 6), (np.array(pos)/scale).tolist()


def measure(a, ref):
    power = np.sum(a*a, axis=0)
    level = power/power.mean()
    x, y = patch(a, 2), patch(ref, 2)
    overlap = np.sum(x*y)/(np.linalg.norm(x)*np.linalg.norm(y))
    return (f"{level[SITE]:.6f} {overlap:.8f} {relative(a, ref):.8g}",
            peak(patch(level[None], 4)[0]), peak(level))


def relative(a, ref):
    return np.linalg.norm(a-ref)/np.linalg.norm(ref)


def main(path):
    with path.open("rb") as src:
        if hashlib.file_digest(src, "sha256").hexdigest() != SHA:
            raise ValueError("wrong seed-41 history")
    frames, spacing = amt_record.read(path, skew_only=True)
    if frames.shape != (61, 6, N, N, N) or spacing != (.8, 1.):
        raise ValueError("unexpected recording")
    initial = frames[0]
    f = lift(initial)
    np.testing.assert_allclose(sample(f), initial, atol=1e-21, rtol=0)
    print("numpy", np.__version__, "roundtrip", relative(sample(f), initial))
    mask = np.ones(f.shape[1:], bool)
    mask[1:-1, 1:-1, 1:-1] = False
    print("Nyquist fraction", (np.linalg.norm(f[:, mask])/np.linalg.norm(f))**2)
    continuum, fixed = operator(f, 0)
    print("ct n site cosine relL2 local(value,index from -4) global(value,site)")
    for j in (38, 42, 46):
        ct = j*spacing[0]
        limit = continuum(ct)
        ref = sample(limit)
        fine = neighborhood(limit, ref)
        print(ct, "limit", *measure(ref, ref), "quarter",
              peak(np.sum(fine**2, axis=0)/np.mean(np.sum(ref**2, axis=0)), 4))
        print(ct, "record", *measure(frames[j], ref))
        for n in (48, 96, 192, 384, 768, 1536):
            evolve, frozen = operator(f, n)
            if j == 38:
                print(n, "stationary fractions (grid symbol, limit)",
                      *((np.linalg.norm(a)/np.linalg.norm(f))**2 for a in (frozen, fixed)))
            result = evolve(ct)
            np.testing.assert_allclose(np.linalg.norm(result)/np.linalg.norm(f), 1,
                                       atol=1e-13, rtol=0)
            a = sample(result)
            if n == N:
                check = amt_skew_exact.evolve(initial, .05, 1., j*16)
                np.testing.assert_allclose(a, check, atol=1e-20, rtol=0)
                print(ct, "independent", relative(a, check), "time error", relative(frames[j], a))
            print(ct, n, *measure(a, ref), "series error", relative(result, limit))


if __name__ == "__main__":
    np.seterr(invalid="raise", divide="raise", over="raise")
    main(Path(sys.argv[1]))
