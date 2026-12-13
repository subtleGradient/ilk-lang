"""Exact-time spatial budget on the seed-41 signed series; see PEAK-BUDGET.md."""
import hashlib
from pathlib import Path
import sys

import numpy as np

import amt_record
from amt_peak_oracle import CT, N, SHA, SITE, norm, rotate


GRIDS = range(48, 1537, 48)
WEIGHTS = {2: (1.,), 4: (4/3, -1/6), 6: (3/2, -3/10, 1/30)}
TOL = .01


def symbol(m, n, order):
    angle = m * (2*np.pi/n)
    q = sum(w*np.sin(j*angle) for j, w in enumerate(WEIGHTS[order], 1))
    q[2*abs(m) == n] = 0
    return q * (n/N)


def rotations(z, q):
    """Cache the two time-independent terms of Rodrigues' formula."""
    speed = norm(q, axis=1, keepdims=True)
    axis = np.divide(q, speed, where=speed != 0, out=np.zeros_like(q))
    first = np.cross(z, axis)
    second = np.cross(first, axis)

    def at(ct):
        angle = speed*ct
        return z + np.sin(angle)*first + (1-np.cos(angle))*second

    np.testing.assert_allclose(at(CT), rotate(z, q), rtol=0, atol=1e-13*norm(z))
    return at


def main(path):
    with path.open("rb") as src:
        if hashlib.file_digest(src, "sha256").hexdigest() != SHA:
            raise ValueError("wrong seed-41 history")
    frames, spacing = amt_record.read(path, skew_only=True)
    if frames.shape != (61, 6, N, N, N) or spacing != (.8, 1.):
        raise ValueError("unexpected recording")
    times = np.arange(len(frames))*spacing[0]
    initial = frames[0, :3] + 1j*frames[0, 3:]
    f = np.fft.fftn(initial, axes=(1, 2, 3), norm="forward").reshape(3, -1).T
    m = np.indices((N+1,)*3).reshape(3, -1).T - N//2
    bins = np.ravel_multi_index(tuple(m.T), (N,)*3, mode="wrap")
    z = f[bins] / np.bincount(bins)[bins, None]
    phase = np.exp(2j*np.pi*((m @ SITE) % N)/N)

    def fold(series):
        grid = np.zeros_like(f)
        np.add.at(grid, bins, series)
        return grid

    def concentration(series):
        return (norm(phase @ series)/norm(fold(series)))**2

    ref = rotations(z, m*(2*np.pi/N))
    peak = concentration(ref(CT))
    end = fold(ref(times[-1]))
    print("numpy", np.__version__, "limit", peak)
    print("order n endpoint_L2 peak peak_error [max_L2 ct]")
    for order in WEIGHTS:
        for n in GRIDS:
            at = rotations(z, symbol(m, n, order))
            final = norm(fold(at(times[-1]))-end)/norm(end)
            site = concentration(at(CT))
            error = abs(site/peak-1)
            print(order, n, final, site, error, end=" ")
            if max(final, error) >= TOL:
                print("reject")
                continue
            worst = (final, times[-1])
            for ct in times[:-1]:
                target = fold(ref(ct))
                worst = max(worst, (norm(fold(at(ct))-target)/norm(target), ct))
            print(*worst)
            if worst[0] < TOL:
                break
        else:
            print(order, "no passing candidate")


if __name__ == "__main__":
    np.seterr(invalid="raise", divide="raise", over="raise")
    main(Path(sys.argv[1]))
