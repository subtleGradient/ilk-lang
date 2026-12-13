"""Offline AMTGRID1 spatial q/2 Lie rate for conditional X=(1,W)."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

if __package__:
    from . import amt_axial_history, amt_record, amt_sample
else:
    import amt_axial_history
    import amt_record
    import amt_sample


def rates(path, node, pair):
    """Signed first-minus-second normal rates in /m at an interior t,x,y,z."""
    history = amt_axial_history.rates(path, node)
    grid, _ = amt_record.read(path)
    center = np.array(grid[(node[0], slice(None), *node[1:])], dtype=np.float64)
    q = center[0]
    # Decode the symmetric sector alone: large skew must not erase small S.
    center[4:] = 0
    w = history["W"]
    pair = np.asarray(pair, dtype=np.float64)
    if pair.shape != (2, 3) or not np.isfinite(pair).all():
        raise ValueError("need two finite spatial vectors")
    with np.errstate(all="raise"):
        speed = np.hypot.reduce(w)
        tol = 32*np.finfo(float).eps
        # At loaded rest every supplied plane is transverse. A flat sample
        # has no resolved axis and was already rejected by the axial reader.
        if (np.max(abs(pair @ pair.T-np.eye(2))) > tol
                or (speed and np.max(abs(pair @ (w/speed))) > tol)):
            raise ValueError("need an orthonormal transverse pair")
        qs = q*amt_sample.lower(center)[1:, 1:]
        if np.max(abs(qs @ pair.T-pair.T)) > tol:
            raise ArithmeticError("transverse action of qS unresolved at float64 precision")
        d = history["sym_grad_W"]
        x, y, z = history["curl_W"]
        g = d + .5*np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
        slot = qs @ g
        slots = (slot+slot.T)/2
        transport = q*history["along_W_E"]
        matrices = dict(transport=transport, slots=slots, lie=transport+slots, sym_grad_W=d)
        a, b = pair
        delta = {key: a @ m @ a - b @ m @ b for key, m in matrices.items()}
        gap = delta["lie"]-delta["sym_grad_W"]
        if not np.isfinite([*delta.values(), gap]).all():
            raise ArithmeticError("nonfinite normal rate")
        return dict(q=q, W=w, pair=pair, **matrices, delta=delta, discrepancy=gap)


def check():
    """Frozen synthetic controls in LIE-HISTORY.md."""
    shape = (3,)*4
    node = (1,)*4
    ex, ey, b = np.eye(3)
    n, a = (3*ex+4*ey)/5, (4*ex-3*ey)/5

    def fixture(name, h, r, w, *, momentum=None):
        data = np.zeros((10, *shape))
        data[0] = 1/r
        k = (r-1/r)/(1-np.sum(w*w, axis=-1))
        data[1:4] = np.moveaxis(w*k[..., None], -1, 0)
        if momentum is not None:
            data[3, 1, 1, 1, 1] = momentum
        data[4:] = 2.**60
        path = Path(tmp)/name
        amt_record.write(path, data.swapaxes(0, 1), shape=shape, dct=h, dx=h)
        return path

    def close(actual, expected):
        np.testing.assert_allclose(actual, expected, rtol=0, atol=1e-14)

    with TemporaryDirectory() as tmp:
        t, x, _, z = np.indices(shape)-1
        for p in (-1/16, 1/16):
            path = fixture(f"affine{p}", .25, 2., b/4+p*x[..., None]*ex/4)
            out = rates(path, node, [ex, ey])
            close(out["transport"], 0)
            for key in ("slots", "lie", "sym_grad_W"):
                close(out[key], np.diag([p, 0, 0]))
                close(out["delta"][key], p)

        previous = None
        for h in (.25, .125, .0625, .03125):
            s = h*(t+x)
            w = n/4+a*s[..., None]/8+n*h*z[..., None]/16
            path = fixture(str(h), h, 2+s/4, w)
            out = rates(path, node, [a, b])
            gap = out["discrepancy"]
            print(f"h={h} Lie−gradient={gap:.12g}")
            g = np.outer(a, ex)/8+np.outer(n, b)/16
            d = (g+g.T)/2
            close(out["sym_grad_W"], d)
            close(out["slots"], d+(np.outer(n, b)+np.outer(b, n))/640)
            close(out["delta"]["sym_grad_W"], .1)
            rm, rp = 2-h/4, 2+h/4
            dk = (rp-1/rp-rm+1/rm)/(15/16-h*h/64)
            close(gap, 1.15*h*dk/512)
            close(out["delta"]["transport"], gap)
            if previous is not None and not 3.99 < previous/gap < 4.01:
                raise AssertionError("unexpected refinement ratio")
            previous = gap
        for pair in ([a, a], [a, n], [a, b*np.nan]):
            np.testing.assert_raises(ValueError, rates, path, node, pair)
        path = fixture("loaded-rest", .25, 2., x[..., None]*ex/64)
        out = rates(path, node, [a, b])
        close(out["delta"]["lie"], .04)  # (4/5)^2 / 16
        close(out["transport"], 0)
        path = fixture("flat", .25, 1., np.zeros_like(w))
        np.testing.assert_raises(ValueError, rates, path, node, [ex, ey])
        path = fixture("unresolved", .25, 2., w, momentum=2.**60)
        np.testing.assert_raises(ValueError, rates, path, node, [ex, ey])
    print("affine signs, oblique refinement, loaded rest and five guards passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True, dest="command")
    commands.add_parser("check")
    read = commands.add_parser("rates")
    read.add_argument("path")
    read.add_argument("node", nargs=4, type=int)
    read.add_argument("pair", nargs=6, type=float, help="ax ay az bx by bz")
    args = parser.parse_args()
    if args.command == "check":
        check()
    else:
        result = rates(args.path, args.node, np.reshape(args.pair, (2, 3)))
        print(json.dumps(result, default=np.ndarray.tolist, allow_nan=False))
