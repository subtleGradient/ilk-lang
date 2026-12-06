"""Pure scalar building blocks. Input energy in MeV; no target catalogue."""
from math import log, pi


def one_body_strength(moment):
    # M04:1167–1170, downward B in nuclear magnetons squared.
    return (2 * moment - 3 / 7)**2 / (2 * pi)


def reduced_to_strength(matrix_element):
    return matrix_element**2 / 2  # 2 J_initial + 1 for spin 1/2


def partial_half_life_fs(strength, photon_mev, proton_mass_mev, alpha, hbar_mev_s):
    if min(strength, photon_mev, proton_mass_mev, alpha, hbar_mev_s) <= 0:
        raise ValueError("positive inputs required")
    width_mev = (4*pi*alpha/9) * photon_mev**3 / proton_mass_mev**2 * strength
    return 1e15 * log(2) * hbar_mev_s / width_mev


if __name__ == "__main__":
    # Synthetic identities only. Doubling energy shortens the half-life eightfold.
    assert reduced_to_strength(4) == 8
    assert one_body_strength(3/14) == 0
    assert partial_half_life_fs(2, 1, 3, 1, 1) == 8*partial_half_life_fs(2, 2, 3, 1, 1)
