"""F1 manufactured domain only: periodic cell averages, unit affine knots."""
import itertools
import numpy as np


def delta(x):
    return (x + 8) % 16 - 8


def connected(mask):
    n = len(mask)
    remaining = set(zip(*mask.nonzero()))
    todo = [remaining.pop()]
    while todo:
        p = todo.pop()
        for a, sign in itertools.product(range(3), (-1, 1)):
            q = list(p)
            q[a] = (q[a] + sign) % n
            q = tuple(q)
            if q in remaining:
                remaining.remove(q)
                todo.append(q)
    return not remaining


def classify(mask, h):
    if mask.sum() * h**3 > 320:
        return "wide"
    return "one" if connected(mask) else "branch"


def assess(times, density, velocity, order):
    h = 16 / len(density[0])
    m = density * h**3
    total = m.sum(axis=(1, 2, 3))
    if not np.isfinite(m).all() or (m < 0).any() or (total <= 0).any():
        raise ValueError("outside F1 energy domain")
    support = m > 0
    classes = [classify(s, h) for s in support]
    volume = total**2 * h**3 / (m*m).sum(axis=(1, 2, 3))
    winding = []
    for a in range(3):
        line = np.moveaxis(order, a, 0)[:, 0, 0]
        angles = np.angle(np.roll(line, -1) * line.conj())
        winding.append(round(float(angles.sum() / (2*np.pi))))
    out = dict(classes=classes, winding=winding, mass_error=float(abs(total-1).max()),
               volume=volume.tolist(), radius=np.cbrt(3*volume/(4*np.pi)).tolist(),
               raw=[False, False], decisions=["?", "?"])
    if classes[0] != "one":
        return out

    # Compact, non-wrapping in a lift around any occupied site in F1.
    def centre(i):
        idx = np.argwhere(support[i])
        x = (idx + .5)*h
        return (x[0] + np.average(delta(x-x[0]), axis=0, weights=m[i][support[i]])) % 16

    origin = centre(0)
    x = (np.indices(support[0].shape) + .5)*h
    r = np.linalg.norm(delta(x - origin[:, None, None, None]), axis=0)
    half = np.sqrt(3)*h/2
    low, mid, high = [m[:, r <= b].sum(axis=1) for b in (4-half, 4, 4+half)]
    out.update(origin=origin.tolist(), net=(mid[0]-mid).tolist(),
               lower=(low[0]-high).tolist(), upper=(high[0]-low).tolist())
    if classes[-1] != "one":
        return out
    shift = velocity*(times[-1]-times[0])/h
    if not np.array_equal(shift, shift.astype(int)):
        raise ValueError("non-grid material displacement")
    advected = np.roll(support[0], shift.astype(int), axis=(0, 1, 2))
    out["retained"] = float((advected & support[-1]).sum()/advected.sum())
    if all(c == "one" for c in classes):
        hops = delta(np.diff([centre(i) for i in range(len(m))], axis=0))
        overlap = np.minimum(m[1:], m[:-1]).sum(axis=(1, 2, 3))
        out["raw"] = [bool(np.all(overlap >= .25)),
                      bool(np.all(np.linalg.norm(hops, axis=1) <= 3))]
        out["displacement"] = hops.sum(axis=0).tolist()
    if tuple(times) != tuple(range(9)) or "branch" in classes:
        return out
    if "wide" in classes:
        out["decisions"] = ["break"]*2
    elif all(classify(a | b, h) == "one" for a, b in zip(support, support[1:])):
        out["decisions"] = ["link" if p else "?" for p in out["raw"]]
    return out
