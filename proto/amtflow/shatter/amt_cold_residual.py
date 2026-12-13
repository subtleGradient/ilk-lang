"""Pointwise AMTGRID1 stress and cyclic tests. See COLD-RESIDUAL.md."""
import argparse
from itertools import combinations, product
import json

import numpy as np

if __package__:
    from . import amt_affine, amt_record, amt_sample
else:
    import amt_affine, amt_record, amt_sample


ETA = np.diag([-1., 1., 1., 1.])
RAISE = np.outer(ETA.diagonal(), ETA.diagonal())


def _split(sample):
    """Lower symmetric deviation and skew. Do not subtract two full U matrices."""
    q, p, k = amt_sample._symmetric(sample)
    rank = np.outer(p, p/k) if k else np.zeros((3, 3))
    m = np.empty((4, 4))
    m[0, 0] = 1-q + np.trace(rank)
    m[0, 1:] = m[1:, 0] = -p
    m[1:, 1:] = np.triu(rank) + np.triu(rank, 1).T + np.eye(3)*((1-q)/q)
    a = np.zeros((4, 4))
    for (i, j), entry in zip(amt_sample.PLANES, sample[4:]):
        a[i, j], a[j, i] = entry, -entry
    return m, a


def _balances(delta, m, a, ds, da):
    s = ETA + m
    sym, skew = RAISE*m, RAISE*a
    partial = np.einsum("aab->b", RAISE*ds) + np.einsum("aab->b", RAISE*da)
    cyclic = da + da.transpose(1, 2, 0) + da.transpose(2, 0, 1)
    gradient = 2*(np.einsum("ij,rij->r", RAISE*s, ds)
                  + np.einsum("ij,rij->r", skew, da))

    def terms(gamma):
        trace = np.einsum("aal->l", gamma)

        def output(field):
            return np.einsum("bal,al->b", gamma, field)

        first = trace @ sym + trace @ skew
        second, twist = output(sym), output(skew)
        linear = partial + first + second + twist
        # ∇(Δ U↑↑) = Δ [∇Π + ∇η⁻¹] + (∂Δ) U↑↑. Γ need not preserve η.
        coefficient = (delta*(linear + trace @ ETA + output(ETA))
                       + gradient @ ETA + gradient @ sym + gradient @ skew)
        return dict(trace=first, output_sym=second, output_skew=twist,
                    linear=linear, hyper_coefficient=coefficient)

    # LC with its output lowered: L[k,i,j] = (∂i S_jk + ∂j S_ik − ∂k S_ij)/2.
    lowered = (ds.transpose(2, 0, 1) + ds.transpose(2, 1, 0) - ds)/2
    lc = np.linalg.solve(s, lowered.reshape(4, 16)).reshape(4, 4, 4)
    balances = {"partial": terms(np.zeros_like(lc)), "LC": terms(lc)}
    for lift, closure in product(("eta", "S"), ("half", "metric")):
        name = f"{lift}-{closure}"
        try:
            gamma = amt_affine.affine_split(s, a, ds, da, lift=lift, closure=closure)
        except np.linalg.LinAlgError as exc:
            raise ArithmeticError(f"{name} connection unresolved: {exc}") from exc
        balances[name] = terms(gamma)
    az = np.einsum("al,arl->r", skew, cyclic)
    if not (np.isfinite(az).all() and np.isfinite(gradient).all()
            and all(np.isfinite(value).all() for group in balances.values()
                    for value in group.values())):
        raise ArithmeticError("nonfinite stress or cyclic contraction")
    return dict(dI2=gradient, AZ_lower=az, balances=balances,
                Z={"".join(map(str, ijk)): cyclic[ijk] for ijk in combinations(range(4), 3)})


def _radius(values):
    """Componentwise radius for independent ± signs on four linear responses."""
    if isinstance(values[0], dict):
        return {key: _radius([v[key] for v in values]) for key in values[0]}
    return np.sum(np.abs(values), axis=0)


def residual(path, node, stride=1):
    """Evaluate all branches at a single interior node; coordinates are indices."""
    grid, (dct, dx) = amt_record.read(path)
    samples = grid.swapaxes(0, 1)
    if (type(stride) is not int or stride <= 0 or len(node) != 4
            or any(type(i) is not int or not stride <= i < n-stride
                   for i, n in zip(node, samples.shape[1:]))):
        raise ValueError(f"need a positive integer stride and complete stencil at {node}")

    def decode(index):
        sample = samples[(slice(None), *index)]
        try:
            return _split(sample)
        except (ValueError, ArithmeticError) as exc:
            raise ValueError(f"invalid sample {tuple(index)}: {exc}") from exc

    with np.errstate(all="raise"):
        m, a = decode(node)
        q = samples[(0, *node)]
        ds, da, spread_s, spread_a = np.empty((4, 4, 4, 4))
        for axis, step in enumerate((dct, dx, dx, dx)):
            lo, hi = list(node), list(node)
            lo[axis] -= stride
            hi[axis] += stride
            mm, am = decode(lo)
            mp, ap = decode(hi)
            ds[axis] = (mp-mm)*.5/stride/step
            da[axis] = (ap-am)*.5/stride/step
            spread_s[axis] = ((mp-m) - (m-mm))*.5/stride/step
            spread_a[axis] = ((ap-a) - (a-am))*.5/stride/step
        try:
            # Factor q² + 3/q² − 4. Mixed pairs change sign and count twice.
            delta = (1-q)*(1+q)*(3-q*q)/q**2 + np.sum(RAISE*a*a)
            out = _balances(delta, m, a, ds, da)
            # At fixed U each connection solve is linear in the derivative jet.
            variations = [_balances(delta, m, a, mask*spread_s, mask*spread_a)
                          for mask in np.eye(4)[:, :, None, None]]
            out["stencil_radius"] = _radius(variations)
            out["E"] = np.trace(m) + np.sum(a*a)/2
            out["I2_minus_4"] = delta
        except (ArithmeticError, np.linalg.LinAlgError) as exc:
            raise ArithmeticError(f"unresolved balance at {tuple(node)}: {exc}") from exc
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path")
    parser.add_argument("node", nargs=4, type=int, metavar="INDEX")
    parser.add_argument("--stride", type=int, default=1)
    args = parser.parse_args()
    print(json.dumps(residual(args.path, args.node, args.stride),
                     default=lambda a: a.tolist(), allow_nan=False))
