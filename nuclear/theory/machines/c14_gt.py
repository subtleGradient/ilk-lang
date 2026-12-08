#!/usr/bin/env python3
"""One-body GT between M04's fixed 0+ and 1+ ground-state mixtures."""
import argparse
from dataclasses import dataclass
import json
from pathlib import Path
import socket
import time

import numpy as np

from gt_matrix_locv import F_M04, ROOT, SHA_M04, ff, peak_rss_mib, unpack


@dataclass
class Packet:
    centers: np.ndarray
    widths: np.ndarray
    spin: np.ndarray
    z: int
    canonical: complex

    @classmethod
    def load(cls, cfg):
        return cls(np.vstack([unpack(cfg["zp"]), unpack(cfg["zn"])]),
                   np.r_[cfg["bp"], cfg["bn"]],
                   np.vstack([unpack(cfg["spp"]), unpack(cfg["spn"])]),
                   len(cfg["bp"]), np.linalg.det(unpack(cfg["cp"])) *
                   np.linalg.det(unpack(cfg["cn"])))

    def rotate(self, m04, angles):
        # batch_euler_states uses the same rotation on both species.
        p, n = slice(None, self.z), slice(self.z, None)
        zp, sp, zn, sn = m04.batch_euler_states(self.centers[p], self.spin[p],
                                                self.centers[n], self.spin[n], *angles)
        return np.concatenate([zp, zn], axis=1), np.concatenate([sp, sn], axis=1)

    def tilted(self, m04, gamma):
        angles = np.array([[0], [np.pi/2], [gamma], [1]])
        centers, spin = self.rotate(m04, angles)
        return Packet(centers[0], self.widths, spin[0], self.z, self.canonical)


def euler_grid(n):
    x, w = np.polynomial.legendre.leggauss(n)
    az = np.arange(2*n) * np.pi/n
    a, polar, g, parity = [v.ravel() for v in np.meshgrid(
        az, np.arange(n), az, (-1, 1), indexing="ij")]
    # Unit Haar measure times the positive parity projector.
    return (a, np.arccos(x[polar]), g, parity), w[polar] / (4*(2*n)**2)


def flip_cofactors(proton, neutron):
    """All allowed first minors of the singular cross-charge determinant.

    After deleting proton row i and neutron column j, the two remaining
    charge blocks are square. The cofactor sign uses global orbital indices.
    """
    nleft, nright = proton.shape[-2:]
    right_n = neutron.shape[-1]
    pmin = np.stack([np.linalg.det(np.delete(proton, i, axis=-2))
                     for i in range(nleft)], axis=-1)
    nmin = np.stack([np.linalg.det(np.delete(neutron, j, axis=-1))
                     for j in range(right_n)], axis=-1)
    sign = (-1)**(np.arange(nleft)[:, None] + nright + np.arange(right_n))
    return pmin[..., :, None] * nmin[..., None, :] * sign


def kernel(left, right, centers_r, spin_r, operator):
    # Complex-displaced packets: conjugate the bra center, then square
    # analytically (not modulus squared), as in M04 prep_config.
    width = left.widths[:, None]**2 + right.widths**2
    pref = (2*left.widths[:, None]*right.widths / width)**1.5
    delta = left.centers.conj()[:, None] - centers_r[:, None]
    spatial = pref * np.exp(-np.einsum("eijc,eijc->eij", delta, delta)/(2*width))
    overlap = spatial * (left.spin.conj() @ spin_r.swapaxes(-1, -2))
    p, n = left.z, right.z
    pp, nn = overlap[:, :p, :n], overlap[:, p:, n:]
    canon = left.canonical.conjugate() * right.canonical
    if operator == "norm":
        return canon * np.linalg.det(pp) * np.linalg.det(nn)
    sl, sr = left.spin[:p].conj(), spin_r[:, n:]
    if operator == "plus":
        spin = -np.sqrt(2) * sl[:, 0, None] * sr[:, None, :, 1]
    else:
        spin = (sl * [1, -1]) @ sr.swapaxes(-1, -2)
    return canon * np.einsum("eij,eij,eij->e", flip_cofactors(pp, nn), spatial[:, :p, n:], spin)


def integrate(m04, bra, ket, angles, weight, op):
    matrix = np.zeros((len(bra), len(ket)), dtype=complex)
    for j, r in enumerate(ket):
        for start in range(0, len(weight), 256):
            sl = slice(start, start+256)
            centers, spin = r.rotate(m04, [v[sl] for v in angles])
            for i, l in enumerate(bra):
                if op == "norm" and i > j:
                    continue
                matrix[i, j] += weight[sl] @ kernel(l, r, centers, spin, op)
    if op == "norm":
        matrix += np.triu(matrix, 1).conj().T
    return matrix


def source_norm_check(m04, states, exported):
    """Check our primitive overlap, canonical phases and basis order against source N."""
    def source_grid(az, polar_half_order, gamma):
        b, w = m04.clustered_beta_grid(polar_half_order)
        a, ib, g, parity = [v.ravel() for v in np.meshgrid(
            az, np.arange(len(b)), gamma, (-1, 1), indexing="ij")]
        return (a, b[ib], g, parity), 0.25*w[ib]/(len(az)*len(gamma))

    carbon, _ = states["14C"]
    nitrogen, _ = states["14N"]
    az = np.arange(6)*np.pi/3
    full = integrate(m04, carbon, carbon, *source_grid(az, 4, az), "norm")
    full[:3, :3] = integrate(m04, carbon[:3], carbon[:3],
                             *source_grid(np.arange(3)*2*np.pi/9, 5, [0]), "norm")
    angles, w = source_grid([0, np.pi/3], 5, [0])
    w1 = w * np.exp(1j*angles[0]) * m04.wigner_d1_11(angles[1])
    c3 = integrate(m04, nitrogen, nitrogen, angles, w1, "norm")
    errors = {}
    for name, norm in (("14C", full), ("14N", c3)):
        expected = unpack(exported[name]["N"])
        errors[name] = float(abs(norm-expected).max())
        np.testing.assert_allclose(norm, expected, atol=1e-7, rtol=0)
    return errors


def projected(m04, states, n):
    initial, ci = states["14C"]
    final, cf = states["14N"]
    angles, weight = euler_grid(n)
    a, b, g, _ = angles
    # P^J_KK=(2J+1) ∫D^J*_{KK} R. Coefficients retain their source phases.
    w1 = 3 * np.exp(1j*(a+g)) * (1 + np.cos(b))/2 * weight
    norms = [c.conj() @ integrate(m04, st, st, angles, w, "norm") @ c
             for st, c, w in ((initial, ci, weight), (final, cf, w1))]
    np.testing.assert_allclose(np.imag(norms), 0, atol=1e-7, rtol=0)
    norms = np.real(norms)
    if min(norms) <= 0:
        return {"polar_order": n, "norms": norms.tolist(), "valid": False}
    norm = np.sqrt(np.prod(norms))
    # O_+ P^0|i> is already pure J=M=1, so the final projector can
    # be removed in this component (its norm still requires P^1_11).
    plus = integrate(m04, final, initial, angles, weight, "plus")
    # Independent lab M=q=0 evaluation. After projecting the parent onto
    # zero, only the J=1 part of each tilted bra survives. Four Fourier
    # samples of gamma isolate K=1; d^1_01(pi/2)=+1/sqrt(2).
    zero = np.zeros_like(plus)
    for gamma in np.arange(4)*np.pi/2:
        tilted = [cfg.tilted(m04, gamma) for cfg in final]
        zero += (np.exp(-1j*gamma)*np.sqrt(2)/4 *
                 integrate(m04, tilted, initial, angles, weight, "zero"))
    terms = np.sqrt(3) * cf[:, None].conj() * plus * ci / norm
    mplus = terms.sum()
    mzero = np.sqrt(3) * (cf.conj() @ zero @ ci) / norm
    return {"polar_order": n, "azimuth_order": 2*n, "valid": True,
            "norms": norms.tolist(), "abs_M_plus": abs(mplus), "abs_M_zero": abs(mzero),
            "complex_component_difference": abs(mzero-mplus), "B_GT": abs(mplus)**2,
            "sum_abs_weighted_terms": abs(terms).sum(),
            "weighted_terms_real": terms.real.tolist(), "weighted_terms_imag": terms.imag.tolist()}


def controls(m04):
    # Arbitrary complex blocks exercise the signs for every 14-body first
    # minor and the independent sum over determinants with a replaced column.
    rng = np.random.default_rng(1407)
    make = lambda shape: (rng.normal(size=shape) + 1j*rng.normal(size=shape))/3
    p, n, op = make((7, 6)), make((7, 8)), make((7, 8))
    full = np.zeros((14, 14), complex)
    full[:7, :6], full[7:, 6:] = p, n
    cof = flip_cofactors(p, n)
    direct = np.array([[(-1)**(i+j) * np.linalg.det(np.delete(np.delete(full, i, 0), j, 1))
                        for j in range(6, 14)] for i in range(7)])
    replaced = 0j
    for j in range(8):
        mat = full.copy()
        mat[:, 6+j] = np.r_[op[:, j], np.zeros(7)]
        replaced += np.linalg.det(mat)
    np.testing.assert_allclose(cof, direct, atol=1e-12, rtol=1e-12)
    np.testing.assert_allclose((cof*op).sum(), replaced, atol=1e-12, rtol=1e-12)
    # 0s nn spin singlet -> 0s p-up n-up. Known reduced amplitude sqrt(6).
    singlet = Packet(np.zeros((2, 3)), np.ones(2), np.eye(2), 0, 1)
    triplet = Packet(np.zeros((2, 3)), np.ones(2), np.array([[1, 0], [1, 0]]), 1, 1)
    toy = projected(m04, {"14C": ([singlet], np.ones(1)), "14N": ([triplet], np.ones(1))}, 3)
    np.testing.assert_allclose([toy["abs_M_plus"], toy["abs_M_zero"]], np.sqrt(6), atol=1e-12)
    return {"max_cofactor_error": float(abs(cof-direct).max()),
            "column_replacement_error": abs((cof*op).sum()-replaced),
            "two_particle_control": toy}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--controls-only", action="store_true")
    args = parser.parse_args()
    start = time.monotonic()
    path = Path(ROOT) / "repos/asymmetric-tensor/Nuclear Geometry" / F_M04
    m04 = ff.load(path, "m04", SHA_M04)
    checks = controls(m04)
    if args.controls_only:
        print(json.dumps(checks))
        return
    results = Path(ROOT) / "nuclear/theory/results"
    source = results / "c14-gt-states.json"
    exported = json.loads(source.read_text())["states"]
    states = {k: ([Packet.load(cfg) for cfg in v["configs"]], unpack(v["c"]))
              for k, v in exported.items()}
    checks["source_norm_max_abs_error"] = source_norm_check(m04, states, exported)
    runs = []
    converged = False
    for n in (6, 12, 24):
        run = projected(m04, states, n)
        runs.append(run)
        if not run["valid"]:
            break
        if len(runs) >= 2:
            differences = [abs(run[key] - runs[-2][key]) for key in ("abs_M_plus", "abs_M_zero")]
            converged = bool(max(*differences, run["complex_component_difference"]) < 1e-4)
            if converged:
                break
    receipt = {"state_sha256": ff.sha256(source), "controls": checks, "runs": runs,
               "converged": converged, "host": socket.gethostname(), "wall_s": time.monotonic()-start,
               "peak_rss_MiB": peak_rss_mib()}
    (results / "c14-gt-raw.json").write_text(json.dumps(receipt, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
