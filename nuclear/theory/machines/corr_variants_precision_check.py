"""Synthetic covariance check for the single-relative-rotation moment estimator."""
from types import SimpleNamespace
import json
from pathlib import Path
import socket
import sys

import numpy as np
from scipy.spatial.transform import Rotation

from c14_gt import Packet
from corr_variants import Radials
from corr_variants_precision import lab_tensors, lithium
from corr_variants_validation import LithiumKet


class OneAxis:
    def __init__(self, axis):
        self.axis = axis

    def integers(self, _, size):
        return np.full(size, self.axis)


def main():
    rng = np.random.default_rng(52404)
    bank = Radials()
    packets = []
    for _ in range(2):
        spin = rng.normal(size=(6, 2)) + 1j*rng.normal(size=(6, 2))
        spin /= np.linalg.norm(spin, axis=1)[:, None]
        packets.append(Packet(rng.normal(size=(6, 3))+.1j*rng.normal(size=(6, 3)),
                              rng.uniform(.8, 1.4, 6), spin, 3, 1.))
    coef = rng.normal(size=(2, 3))+1j*rng.normal(size=(2, 3))
    state = SimpleNamespace(a=6, z=3, packets=packets, coeffs_by_k=coef, cfgs=[0, 1], pairs=[],
                            loads=[], state_load=0., mass=np.repeat([.16, 1/3-.16], 3))
    x = rng.normal(0, .9, (7, 6, 3))
    rel_rot = [.52, .83, 1.79]
    def angles(abc):
        return (*[np.full(len(x), v) for v in abc], np.ones(len(x)))
    body = sum(lithium(state, bank, "identity", (x, None, np.ones(len(x))), angles(rel_rot),
                       lab_tensors(bank.m04), OneAxis(i), False) for i in range(3))/3
    u, w = np.polynomial.legendre.leggauss(6)
    golden = np.zeros(3, complex)
    bits = np.array(np.unravel_index(np.arange(64), (2,)*6)).T
    spin_mu = (.5-bits) @ np.repeat([5.5856946893, -3.82608552], 3)
    for cos_beta, wb in zip(u, w):
        for gamma in np.arange(12)*np.pi/6:
            common = [.63, np.arccos(cos_beta), gamma]
            rot = Rotation.from_euler("ZYZ", common)
            total = (rot*Rotation.from_euler("ZYZ", rel_rot)).as_euler("ZYZ")
            lab = x @ rot.as_matrix().T
            rel = lab-(state.mass @ lab)[:, None]
            shift = np.cross([0, 0, 1], rel)
            shift[:, 3:] = 0
            shift -= (state.mass @ shift)[:, None]
            bra = LithiumKet(state, bank, angles(common)).wave(lab, [0, 1])
            rhs = LithiumKet(state, bank, angles(total))
            ket = rhs.wave(lab, [0, 1])
            orbital = (rhs.wave(lab+.0003*shift, [0, 1])-rhs.wave(lab-.0003*shift, [0, 1]))/.0006j
            product = bra.conj()*ket
            norm = product.sum(axis=1)
            charge = (3*rel[:, :3, 2]**2-(rel[:, :3]**2).sum(axis=2)).sum(axis=1)
            magnetic = product @ spin_mu + (bra.conj()*orbital).sum(axis=1)
            golden += wb/24*np.array([norm.mean(), (charge*norm).mean(), magnetic.mean()])
    errors = abs(body-golden)/abs(golden)
    np.testing.assert_array_less(errors, [1e-12, 1e-12, 1e-6])
    result = {"relative_errors_norm_Q_mu_synthetic": errors.tolist(), "host": socket.gethostname()}
    Path(sys.argv[1]).write_text(json.dumps(result, indent=2, allow_nan=False)+"\n")


if __name__ == "__main__":
    main()
