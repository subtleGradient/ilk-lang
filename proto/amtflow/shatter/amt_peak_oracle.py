"""Synthetic seed-41 site check. Run with 41-transverse.amt [reference.txt].

PP 1847–73: in defect-free weak load, raised divergence and lower closure
give a wave for solenoidal slip. Raising flips mixed entries only (701).
Our indexed lower-plane convention packs (01,02,03) + i (23,31,12) as Z.
Then Z' = -curl b + i curl e = i curl Z, hence -q cross Z in Fourier
space. Rotate this complex triple about -q; no six-plane inverse FFT.
The parallel mismatch is stationary in this extension of the curl pair.
Dropping it once from the initial series is a separate sensitivity control.
"""
import hashlib
from pathlib import Path
import sys

import numpy as np

import amt_record


SHA = "7b0c3075c2b6f98e5f4c080ef0661fd6223696c684a8367ac79c4684f256dc11"
N = 48
SITE = (42, 20, 37)
CT = 33.6
LEVELS = (48, 96, 192, 384, 768, 1536, "limit")
norm = np.linalg.norm


def rotate(z, q, project=False):
    speed = norm(q, axis=1)
    axis = np.zeros_like(q)
    moving = speed != 0
    axis[moving] = q[moving] / speed[moving, None]
    # At a null symbol there is no preferred direction; retain the mean.
    parallel = axis * np.sum(axis*z, axis=1, keepdims=True)
    start = z - parallel if project else z
    turn = np.cross(start, axis)
    angle = CT * speed[:, None]
    out = start + np.sin(angle)*turn + (1-np.cos(angle))*np.cross(turn, axis)
    np.testing.assert_allclose(norm(out)/norm(start), 1, atol=1e-13, rtol=0)
    return out


def main(path):
    with path.open("rb") as src:
        if hashlib.file_digest(src, "sha256").hexdigest() != SHA:
            raise ValueError("wrong seed-41 history")
    frames, spacing = amt_record.read(path, skew_only=True)
    if frames.shape != (61, 6, N, N, N) or spacing != (.8, 1.):
        raise ValueError("unexpected recording")
    initial = frames[0, :3] + 1j*frames[0, 3:]
    spectrum = np.fft.fftn(initial, axes=(1, 2, 3)).reshape(3, -1).T / N**3
    m = np.indices((N+1,)*3).reshape(3, -1).T - N//2
    bins = np.ravel_multi_index(tuple(m.T), (N,)*3, mode="wrap")
    # Equal shares of a DFT bin among its signed Nyquist representatives.
    z = spectrum[bins] / np.bincount(bins)[bins, None]
    k = m * (2*np.pi/N)
    phase = np.exp(2j*np.pi*((m @ SITE) % N)/N)
    np.testing.assert_allclose(phase @ z, initial[(slice(None), *SITE)],
                               rtol=0, atol=1e-13*norm(spectrum))

    def measure(series):
        # Direct site sum. Parseval on common nodes requires coherent aliases.
        folded = np.zeros_like(spectrum)
        np.add.at(folded, bins, series)
        return (norm(phase @ series)/norm(folded))**2, folded

    scores = {}
    for n in LEVELS:
        if n == "limit":
            q = k
        else:
            q = np.sin(2*np.pi*m/n)*(n/N)
            q[abs(m) == n//2] = 0
        scores[n], grid = measure(rotate(z, q))
        print(n, f"{scores[n]:.12f}")
        if n == N:
            coarse = grid
    projected, control = measure(rotate(z, k, project=True))
    print("projected", projected)
    for label, shift, total in (
        ("site", abs(projected-scores["limit"]), abs(scores[N]-scores["limit"])),
        ("relative L2", norm(control-grid)/norm(grid), norm(coarse-grid)/norm(grid)),
    ):
        ratio = shift/total
        print(label, "projection", shift, "total", total, "ratio", ratio,
              "small" if ratio < .1 else "not small")
    return scores


if __name__ == "__main__":
    np.seterr(invalid="raise", divide="raise", over="raise")
    scores = main(Path(sys.argv[1]))
    # Optional stdout from 4f64a7d, opened only after all predictions.
    if len(sys.argv) > 2:
        rows = [line.split() for line in Path(sys.argv[2]).read_text().splitlines()]
        ref = {r[1]: float(r[2]) for r in rows if len(r) >= 3 and r[0] == str(CT)}
        errors = [abs(scores[n]-ref[str(n)]) for n in LEVELS]
        print("max absolute difference vs printed reference", max(errors))
        np.testing.assert_array_less(errors, 0.5e-6)
