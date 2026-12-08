"""Double-projected packet kernels and symmetry diagnostics for the M04 state export."""
from itertools import permutations
import json
from pathlib import Path

import numpy as np

from gt_matrix_locv import EXPORT_SHA, quadrature, rotated, unpack
from m05final_common import ROOT
import trinucleon_ff as ff
import trinucleon_ff_locv as ff_locv


SPATIAL_PERMS = tuple(
    (list(perm), (-1)**sum(perm[i] > perm[j] for i in range(3) for j in range(i + 1, 3)))
    for perm in permutations(range(3))
)


def like_swap(proton):
    return [1, 0, 2] if proton.sum() == 2 else [0, 2, 1]


def cross_z(a, b):
    return a[..., 0] * b[..., 1] - a[..., 1] * b[..., 0]


def kernel(left, right, weight, mass_fraction, shift=0.0):
    """Integrate overlap, spin-z per species, and intrinsic and lab orbital-z."""
    zl, bl, sl, proton, cl = left
    zr, br, sr, _, cr = right
    zl, zr = zl + shift, zr + shift
    result = np.zeros(7, complex)
    for perm, sign in (([0, 1, 2], 1), (like_swap(proton), -1)):
        center_r, width_r, spin_r = zr[:, perm], br[perm], sr[:, perm]
        width = bl**2 + width_r**2
        delta = zl - center_r
        mean = center_r + width_r[:, None]**2 / width[:, None] * delta
        p_mean = 1j * delta / width[:, None]
        mean_intrinsic = mean - (mass_fraction @ mean)[:, None]
        p_intrinsic = p_mean - mass_fraction[:, None] * p_mean.sum(axis=1)[:, None]
        space = np.prod((2*bl*width_r / width)**1.5 *
                        np.exp(-np.sum(delta**2, axis=-1) / (2*width)), axis=1)
        spin = np.sum(sl.conj() * spin_r, axis=-1)
        spin_z = np.sum(sl.conj() * spin_r * [0.5, -0.5], axis=-1)
        spin_overlap = spin.prod(axis=1)
        spectators = spin[:, [1, 2, 0]] * spin[:, [2, 0, 1]]
        # Isotropic position/derivative covariance cannot contribute to a cross product.
        orbital_intrinsic = cross_z(mean_intrinsic, p_intrinsic) * spin_overlap[:, None]
        orbital_lab = cross_z(mean, p_mean) * spin_overlap[:, None]
        channels = [spin_overlap]
        for one_body in (spin_z * spectators, orbital_intrinsic, orbital_lab):
            channels.extend([one_body[:, proton].sum(axis=1), one_body[:, ~proton].sum(axis=1)])
        result += sign * ((weight * space) @ np.array(channels).T)
    return cl.conjugate() * cr * result


def scalar_symmetry(cfgs, coef, norm, order):
    """Use pair parity to extract the lab L=0 orbital wavefunction exactly."""
    x, w = np.polynomial.legendre.leggauss(order)
    w *= 0.5
    packets = []
    for cfg in cfgs:
        centers = np.concatenate([unpack(cfg["zp"]), unpack(cfg["zn"])]).real
        widths = np.r_[cfg["bp"], cfg["bn"]]
        proton = np.arange(3) < len(cfg["bp"])
        swap = like_swap(proton)
        np.testing.assert_array_equal(centers[swap], -centers)
        np.testing.assert_array_equal(widths[swap], widths)
        np.testing.assert_array_equal(centers[:, :2], 0)
        np.testing.assert_array_equal(unpack(cfg["spp"]), np.eye(2)[:proton.sum()])
        np.testing.assert_array_equal(unpack(cfg["spn"]), np.eye(2)[:(~proton).sum()])
        canon = np.linalg.det(unpack(cfg["cp"])) * np.linalg.det(unpack(cfg["cn"]))
        packets.append((centers[:, 2], widths, canon))

    scalar = np.zeros(3, complex)
    for c_l, (zl, bl, cl) in zip(coef, packets):
        for c_r, (zr, br, cr) in zip(coef, packets):
            for perm, sign in SPATIAL_PERMS:
                width = bl**2 + br[perm]**2
                delta2 = zl**2 + zr[perm]**2 - 2*x[:, None]*zl*zr[perm]
                overlap = w @ np.prod((2*bl*br[perm] / width)**1.5 *
                                       np.exp(-delta2 / (2*width)), axis=1)
                # Pair symmetrization contributes (identity + swap)/2 to the
                # norm. The full symmetric projector already includes that pair.
                scalar += (c_l * cl).conjugate() * (c_r * cr) * overlap * np.array(
                    [0.5 * (perm == [0, 1, 2] or perm == swap), 1/6, sign/6])
    np.testing.assert_allclose(scalar.imag, 0, atol=1e-8, rtol=0)
    norm_error = abs(scalar[0] - norm)
    np.testing.assert_allclose(scalar[0], norm, atol=1e-8, rtol=0)
    s, a = scalar[1:].real / norm
    return {"S": s, "S_prime": 1 - s - a, "S_antisymmetric": a, "D": 0.0}, norm_error


def evaluate_isotope(m04, iso, order, g_spin, moment, probabilities):
    angles_l, angles_r, weight = quadrature(order)
    state = iso["state"]
    bra = [rotated(m04, cfg, angles_l) for cfg in state["cfgs"]]
    ket = [rotated(m04, cfg, angles_r) for cfg in state["cfgs"]]
    coef = unpack(state["c_gs"])
    proton = bra[0][3]
    fractions = np.where(proton, m04.M_P, m04.M_N)
    fractions /= fractions.sum()
    matrix = np.array([[kernel(l, r, weight, fractions) for r in ket] for l in bra])
    hermitian_error = abs(matrix - matrix.swapaxes(0, 1).conj()).max()
    np.testing.assert_array_less(hermitian_error, 1e-8)
    shifted = np.array([[kernel(l, r, weight, fractions, np.array([1.7, -0.9, 2.3]))
                         for r in ket] for l in bra])
    shift_error = abs(shifted[:, :, 3:5] - matrix[:, :, 3:5]).max()
    np.testing.assert_array_less(shift_error, 1e-10)
    overlap_error = abs(matrix[:, :, 0]/2 - unpack(state["mats"]["N"])).max()
    np.testing.assert_array_less(overlap_error, 1e-6)
    expectation = np.einsum("i,ijk,j->k", coef.conj(), matrix, coef)
    np.testing.assert_allclose(expectation.imag, 0, atol=1e-8, rtol=0)
    norm = expectation[0].real
    obs = expectation.real / norm
    pure_s = matrix[0, 0].real / matrix[0, 0, 0].real
    fixture_mu = moment(pure_s[1:3], pure_s[3:5])["mu_mu_N"]
    odd_spin = np.array([0.5, 0.0] if proton.sum() == 1 else [0.0, 0.5])
    np.testing.assert_allclose(fixture_mu, g_spin @ odd_spin, atol=1e-8, rtol=0)
    jz = obs[1:3].sum() + obs[5:7].sum()
    np.testing.assert_allclose(jz, 0.5, atol=1e-7, rtol=0)
    np.testing.assert_allclose(obs[1:3], odd_spin, atol=1e-8, rtol=0)
    prob, scalar_error = scalar_symmetry(state["cfgs"], coef, norm, order)
    return dict(moment(obs[1:3], obs[3:5]), probabilities=probabilities(prob), J_z_lab=jz,
                energy_MeV=iso["E_m04"], norm=norm, overlap_export_max_error=overlap_error,
                scalar_norm_error=scalar_error, hermiticity_max_error=hermitian_error,
                intrinsic_shift_max_error=shift_error, L_z_lab_pn=obs[5:7].tolist(),
                pure_S_fixture_mu_mu_N=fixture_mu)


def evaluate(ng, g_spin, moment, probabilities):
    path = Path(ROOT) / "nuclear/theory/results/trinucleon-ff-locv-model.json"
    if ff.sha256(path) != EXPORT_SHA:
        raise ValueError("M04 state export differs from commit 0156457")
    states = json.loads(path.read_text())["isotopes"]
    m04 = ff.load(ng / ff_locv.F_M04, "m04", ff_locv.SHA_M04)
    coarse, fine = [{name: evaluate_isotope(m04, iso, order, g_spin, moment, probabilities)
                     for name, iso in states.items()} for order in (6, 12)]
    for name, result in fine.items():
        check = coarse[name]
        deltas = [abs(check["mu_mu_N"] - result["mu_mu_N"])]
        deltas.extend(abs(check["probabilities"][key] - value)
                      for key, value in result["probabilities"].items())
        result["convergence_max_delta"] = max(deltas)
        np.testing.assert_array_less(max(deltas), 1e-5)
    return {"pin": ff_locv.PIN, "source_sha256": ff_locv.SHA_M04,
            "state_export_sha256": EXPORT_SHA, "beta_orders": [6, 12]}, fine
