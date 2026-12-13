"""Pointwise PP §§2–3 load diagnostic on amt_sample's ten coordinates."""
from typing import NamedTuple

import numpy as np

import amt_sample


class FrameLoad(NamedTuple):
    known: np.ndarray
    charge: np.ma.MaskedArray
    margin: np.ma.MaskedArray


def frame_load(samples, alpha):
    """Return the S-frame slip deduction and 1-q minus that deduction.

    PP 145–156, 164–177, 190–203: the margin must accommodate ambient
    depletion, longitudinal and rotational costs together. Its sign is a
    necessary check only. No identification of frame speed with |dh|/c
    from the special shear-free example (425–435), no skew-only minimum.
    At q=1 S selects no frame; mask both readings, even for zero skew.
    """
    if np.ndim(alpha) or not np.isfinite(alpha) or alpha <= 0:
        raise ValueError("positive finite scalar modulus ratio required")
    a = np.asarray(samples)
    amt_sample.validate(a)
    known = a[0] < 1
    charge = np.ma.masked_all(a.shape[1:])
    margin = np.ma.masked_all(a.shape[1:])
    if np.any(known):
        with np.errstate(all="raise"):
            s = a[:, known]
            beta = amt_sample.frame_beta(s)
            speed = np.hypot.reduce(beta, axis=0)
            gamma = 1/np.sqrt((1-speed)*(1+speed))
            e, b = s[4:7], s[7:]
            # Evaluate lower A on the boosted time and spatial axes.
            # PP 701: e is A_0i, not A^0i; b is in yz,zx,xy order.
            mixed = gamma*(e-np.cross(beta, b, axis=0))
            mixed -= beta*(gamma**2/(gamma+1)*np.sum(beta*e, axis=0))
            cost = np.sum((mixed/np.float64(alpha))**2, axis=0)/alpha
            charge[known] = cost
            margin[known] = (1-s[0])-cost
    return FrameLoad(known, charge, margin)
