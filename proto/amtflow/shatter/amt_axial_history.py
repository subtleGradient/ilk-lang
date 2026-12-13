"""Offline fixed-chart frame and packing rates. No material velocity assumption."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

if __package__:
    from . import amt_record, amt_sample
else:
    import amt_record
    import amt_sample


def rates(path, node):
    """AMTGRID1 at zero-based (t,x,y,z). W is dimensionless; rates are /m."""
    grid, (dct, dx) = amt_record.read(path)
    samples = grid.swapaxes(0, 1)
    if len(node) != 4 or any(type(i) is not int or not 0 < i < n-1
                             for i, n in zip(node, samples.shape[1:])):
        raise ValueError("need an interior integer node in t,x,y,z")

    def decode(index):
        a = np.asarray(samples[(slice(None), *index)], dtype=np.float64)
        try:
            w = amt_sample.frame_beta(a)
            # S_ij = δ_ij/q + S^0i W_j. Keep skew out of the subtraction.
            rank = np.outer(a[1:4], w)
            e = ((1-a[0])/a[0]*np.eye(3) + np.triu(rank) + np.triu(rank, 1).T)/2
            return w, e
        except (ValueError, ArithmeticError) as exc:
            raise ValueError(f"unresolved sample {tuple(index)}: {exc}") from exc

    with np.errstate(all="raise"):
        w, _ = decode(node)
        grad = np.empty((3, 3))
        de = np.empty((4, 3, 3))
        for axis, step in enumerate((dct, dx, dx, dx)):
            lo, hi = list(node), list(node)
            lo[axis] -= 1
            hi[axis] += 1
            wm, em = decode(lo)
            wp, ep = decode(hi)
            de[axis] = (ep-em)*.5/step
            if axis:
                grad[:, axis-1] = (wp-wm)*.5/step
        spin = grad-grad.T
        transport = np.sum(w[:, None, None]*de[1:], axis=0)
        return dict(W=w, sym_grad_W=(grad+grad.T)/2,
                    curl_W=spin[[2, 0, 1], [1, 2, 0]], d0_E=de[0],
                    W_grad_E=transport, along_W_E=de[0]+transport)


def check():
    """Manufactured chart controls only; see AXIAL-HISTORY.md."""
    shape = (3,)*4
    center = (1,)*4
    t, x, y, z = (np.indices(shape)-1)*.25
    t *= 2
    g = .25

    def fixture(name, p=0., rotation=0., load=0.):
        a = np.zeros((10, *shape))
        q = a[0] = 1/(2.+load)
        w = np.array([p*x-rotation*y, rotation*x, np.full(shape, g)])
        a[1:4] = w*((1/q-q)/(1-np.sum(w*w, axis=0)))
        path = Path(tmp)/name
        amt_record.write(path, a.swapaxes(0, 1), shape=shape, dct=.5, dx=.25)
        return path

    def close(actual, expected):
        np.testing.assert_allclose(actual, expected, rtol=0, atol=2e-15)

    with TemporaryDirectory() as tmp:
        for p, r in ((-.0625, 0.), (.0625, 0.), (0., .125)):
            out = rates(fixture(str(p), p, r), center)
            close(out["W"], [0, 0, g])
            close(out["sym_grad_W"], np.diag([p, 0, 0]))
            close(out["curl_W"], [0, 0, 2*r])
            for key in ("d0_E", "W_grad_E", "along_W_E"):
                close(out[key], 0)
        # Both nonzero slopes move 1/q by ±1/8 at their endpoints.
        factor = 1+(1+1/(4-1/64))/15
        local = np.diag([1., 1., factor])/8
        for slope in (0., .5):
            path = fixture(f"load{slope}", load=t/4+slope*z)
            out = rates(path, center)
            close(out["sym_grad_W"], 0)
            close(out["curl_W"], 0)
            close(out["d0_E"], local)
            close(out["W_grad_E"], slope*local)
            close(out["along_W_E"], (1+slope)*local)

        data = np.memmap(path, dtype=amt_record.F64, mode="r+",
                         offset=amt_record.HEADER.size, shape=(3, 10, 3, 3, 3))
        for node in np.ndindex(shape):
            distance = sum(abs(i-1) for i in node)
            if distance == 1:
                np.testing.assert_raises(ValueError, rates, path, node)
            if distance <= 1:
                a = data[(node[0], slice(None), *node[1:])]
                saved = a.copy()
                a[:] = 0
                a[0] = 1
                np.testing.assert_raises(ValueError, rates, path, center)
                a[:] = saved
        data[1, 9, 1, 1, 2] = np.nan
        np.testing.assert_raises(ValueError, rates, path, center)
        with path.open("r+b") as file:
            file.write(b"UNKNOWN1")
        np.testing.assert_raises_regex(ValueError, "unknown tensor format", rates, path, center)
    print("5 rate controls, 9 flat samples, 8 edges, nonfinite skew and unknown format passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    command = parser.add_subparsers(required=True, dest="command")
    command.add_parser("check")
    read = command.add_parser("rates")
    read.add_argument("path")
    read.add_argument("node", nargs=4, type=int, help="t x y z indices")
    args = parser.parse_args()
    if args.command == "check":
        check()
    else:
        print(json.dumps(rates(args.path, args.node), default=np.ndarray.tolist, allow_nan=False))
