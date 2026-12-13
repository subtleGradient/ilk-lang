"""Fixed-step numerical balance for amt_transverse, not physical energy.

PP §13.1 (1847–1873) supplies the weak transverse equations. PP 701
distinguishes the signed contraction from the positive sum of squares.
Neither supplies the step-dependent correction below.
"""
import numpy as np

from amt_transverse import curl


def invariant(skew, dct, dx) -> float:
    """Sum over independent lower entries, counting each plane once.

    Let e = A_0i, b = (A_23,A_31,A_12), h = dct, C = centered curl.
    C is self-adjoint: periodic differences and the component cross
    matrices are both skew-adjoint and commute. With bars denoting
    endpoint averages and D denoting final minus initial, the split gives

        Db = h C e_bar,    b_half = b_bar - (h/4) C De,
        (I - h² C²/4) De = -h C b_bar.

    Pair the first and last equations with 2 b_bar and 2 e_bar respectively.
    Their right sides cancel, so D(||b||² + ||e||² - h²||Ce||²/4) = 0.
    The curl symbol has norm at most sqrt(3)/dx, hence this quadratic
    is positive definite inside step's stability interval.
    """
    if (skew.ndim != 4 or skew.shape[0] != 6 or min(skew.shape[1:]) < 3
            or skew.dtype != np.float64 or not np.isfinite(skew).all()):
        raise ValueError("expected six finite float64 skew tensor planes on a 3D grid")
    if not (np.isfinite(dx) and dx > 0 and np.isfinite(dct) and abs(dct)*np.sqrt(3) < 2*dx):
        raise ValueError("outside the periodic centered curl stability interval")
    with np.errstate(over="raise", divide="raise", invalid="raise"):
        kick = (.5*dct)*curl(skew[:3], dx)
        return float(np.sum(skew*skew) - np.sum(kick*kick))
