#!/usr/bin/env python3
"""The generic ensemble of COLLIDER-PLAN section 2, in a periodic plane. Nothing particle-like is put in: no void, no swirl about a chosen
point. A cell is (family, Mach M, scale s, seed); the flow's own length is l = s c t_r and the box is 8 l on a side.

  G1 random swirl     solenoidal, random phases, E(k) ~ k^4 exp(-2 k^2/k0^2), k0 = 2 pi / l, rms speed M, uniform density
  G2 random compression   the same spectrum as a potential flow; G12 half and half
  G3 colliding jets   two opposed jets along x, Gaussian profile of width l, speed M; offset 0, 1/2 or 1 width; noise 1e-3
  G4 impact           two slabs at +-M along x (a periodic box has two interfaces: one closing, one opening), interface width l/4, noise 1e-3
  G5 shear layer      a periodic double layer tanh(y/(l/4)), speed difference M, noise 1e-3 in v
  G6 pressure pulse   a Gaussian change of pressure dP/P_c of width l, at the centre (cylindrical); rest

`generic(run)` is the check at t = 0 (COLLIDER-PLAN section 1): no void. Medium already past its breaking load is allowed: being pushed past
it is what the ensemble is for. A G6 under-pressure deep enough to open a void at t = 0 fails the check and is reported, not run."""
from __future__ import annotations

import math

import numpy as np

FAMILIES = ("G1", "G2", "G12", "G3", "G4", "G5", "G6")


def _spectral(N, L, k0, rng, kind):
    k = np.fft.fftfreq(N, L / N) * 2 * math.pi
    KX, KY = np.meshgrid(k, k, indexing="ij"); K = np.hypot(KX, KY)
    amp = np.where(K > 0, K ** 1.5 * np.exp(-K ** 2 / k0 ** 2), 0.0)                # |u_k|^2 ~ E(k)/k in 2D
    ph = np.exp(2j * math.pi * rng.random((N, N)))
    a = amp * ph
    if kind == "sol":                                                                  # u = curl(psi z): u_k = i (ky, -kx) psi_k / |k|
        ux = np.real(np.fft.ifft2(1j * KY / np.where(K > 0, K, 1) * a)); uy = np.real(np.fft.ifft2(-1j * KX / np.where(K > 0, K, 1) * a))
    else:                                                                              # u = grad(phi)
        ux = np.real(np.fft.ifft2(1j * KX / np.where(K > 0, K, 1) * a)); uy = np.real(np.fft.ifft2(1j * KY / np.where(K > 0, K, 1) * a))
    ux -= ux.mean(); uy -= uy.mean()
    return ux, uy


def make(family, M, s, seed, N, law, offset=0.0, dP=0.3, strict=None):
    """-> rho, u, v, L. strict has no default, like planar2d.Run and core1d.Run (Tom's rule, proto/amtflow/AGENTS.md): every call site
    says which path it took. strict=True: no clamp on a G6 pulse; a start with P <= 0 anywhere is outside the law's domain and raises
    planar2d.Unresolved. strict=False: the historical clamp, P >= 1e-12 P_c, for replay; diagnostic only"""
    if strict not in (True, False):
        raise TypeError("choose strict=True (no regularization; evidence) or strict=False (the historical clamped start; diagnostic only)")
    l = s; L = 8.0 * l
    rng = np.random.default_rng([2026, 1211, FAMILIES.index(family), int(round(M * 1000)), int(round(math.log10(s) * 1000)) + 10 ** 6, seed])
    x = (np.arange(N) + 0.5) * L / N; X, Y = np.meshgrid(x, x, indexing="ij")
    rho = np.ones((N, N)); u = np.zeros((N, N)); v = np.zeros((N, N))
    if family in ("G1", "G2", "G12"):
        k0 = 2 * math.pi / l
        if family == "G12":
            a, b = _spectral(N, L, k0, rng, "sol"); c, d = _spectral(N, L, k0, rng, "pot")
            u, v = a / math.sqrt((a ** 2 + b ** 2).mean()) + c / math.sqrt((c ** 2 + d ** 2).mean()), b / math.sqrt((a ** 2 + b ** 2).mean()) + d / math.sqrt((c ** 2 + d ** 2).mean())
        else:
            u, v = _spectral(N, L, k0, rng, "sol" if family == "G1" else "pot")
        rms = math.sqrt((u ** 2 + v ** 2).mean()); u, v = u * M / rms, v * M / rms
    elif family == "G3":
        prof = lambda yc: np.exp(-((((Y - yc) + L / 2) % L - L / 2) / l) ** 2)  # noqa: E731
        u = M * (prof(L / 2 - offset * l / 2) * (X < L / 2) - prof(L / 2 + offset * l / 2) * (X >= L / 2))
        u += 1e-3 * M * rng.standard_normal((N, N)); u -= (rho * u).mean()
    elif family == "G4":
        w = l / 4
        sgn = np.tanh((X - L / 4) / w) - np.tanh((X - 3 * L / 4) / w) - 1              # -1, +1, -1 across the box: opens at L/4, closes at 3L/4
        u = M * sgn * (1 + 1e-3 * rng.standard_normal((N, N))); u -= u.mean()
    elif family == "G5":
        w = l / 4
        u = 0.5 * M * (np.tanh((Y - L / 4) / w) - np.tanh((Y - 3 * L / 4) / w) - 1)
        v = 1e-3 * M * rng.standard_normal((N, N)); u -= u.mean(); v -= v.mean()
    elif family == "G6":
        r2 = (X - L / 2) ** 2 + (Y - L / 2) ** 2
        P = law.pc * (1 + dP * np.exp(-r2 / l ** 2))
        rho = _rho_of_P(P, law, strict)
    else:
        raise ValueError(family)
    return rho, u, v, L


def _rho_of_P(P, law, strict):
    if strict:
        if (P <= 0).any():
            import planar2d
            raise planar2d.Unresolved("start outside the law's domain: the pulse asks for P <= 0", quantity="P", value=float(P.min()), cells=int((P <= 0).sum()))
        return np.exp(P - law.pc) if law.press == "K" else (P - law.pc + 1.0 if law.press == "S" else (P / law.pc) ** law.pc)
    P = np.maximum(P, 1e-12 * law.pc)
    if law.press == "K":
        return np.exp(P - law.pc)
    if law.press == "S":
        return np.maximum(P - law.pc + 1.0, 1e-9)
    return (P / law.pc) ** law.pc


def generic(run):
    """the genericity check of COLLIDER-PLAN section 1 at t = 0, in 2D: no void"""
    return not run.void_mask().any()
