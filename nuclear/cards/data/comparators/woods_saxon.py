"""Tabulate Universal Woods–Saxon levels for observed conventional doubly magic cores."""
import argparse
from functools import lru_cache
import sys
from types import ModuleType
from unittest.mock import patch

import numpy as np

from common import DATA, HERE, NUCLEAR, read_csv, write_csv

SOURCE = "Dudek-1982-Universal-Schwierz-2007-table-III"
H_FM = 0.01
BOX_FM = 30.0
LETTERS = "spdfghij"
MAGIC = (2, 8, 20, 28, 50, 82, 126)
ADDED_SHELLS = {
    50: ("1p3/2", "0f5/2", "1p1/2", "0g9/2"),
    82: ("0g7/2", "1d5/2", "1d3/2", "2s1/2", "0h11/2"),
    126: ("0h9/2", "1f7/2", "1f5/2", "2p3/2", "2p1/2", "0i13/2"),
}


def negative_count(d, e, shifts):
    """Inertia of shifted tridiagonals via odd/even Schur elimination."""
    d = d[None, :] - shifts[:, None]
    e = np.broadcast_to(e, (len(shifts), len(e)))
    count = np.zeros(len(shifts), dtype=int)
    while d.shape[1] > 1:
        pivots = d[:, 1::2]
        count += np.count_nonzero(pivots <= 0, axis=1)
        safe = np.where(np.abs(pivots) < 1e-100, -1e-100, pivots)
        left = e[:, ::2]
        right = e[:, 1::2]
        kept = d[:, ::2].copy()
        kept[:, :left.shape[1]] -= left ** 2 / safe
        kept[:, 1:] -= right ** 2 / safe[:, :right.shape[1]]
        e = -left[:, :right.shape[1]] * right / safe[:, :right.shape[1]]
        d = kept
    return count + (d[:, 0] <= 0)


def selected_eigenvalues(d, e, *, eigvals_only, select, select_range):
    """Subset of scipy.linalg.eigh_tridiagonal used by the existing solver."""
    if not eigvals_only or select != "i":
        raise ValueError("expected eigenvalues by index")
    radius = np.pad(np.abs(e), (1, 0)) + np.pad(np.abs(e), (0, 1))
    ranks = np.arange(select_range[0], select_range[1] + 1)
    lower = np.full(len(ranks), np.min(d - radius))
    upper = np.full(len(ranks), np.max(d + radius))
    while np.max(upper - lower) > 5e-9:
        middle = (lower + upper) / 2
        below = negative_count(d, e, middle) <= ranks
        lower = np.where(below, middle, lower)
        upper = np.where(below, upper, middle)
    return (lower + upper) / 2


def load_solver():
    """Import the repo's Hamiltonian with its eigenvalue dependency supplied by NumPy."""
    sys.path.insert(0, str(NUCLEAR / "theory/machines"))
    scipy = ModuleType("scipy")
    linalg = ModuleType("scipy.linalg")
    linalg.eigh_tridiagonal = selected_eigenvalues
    try:
        with patch.dict(sys.modules, {"scipy": scipy, "scipy.linalg": linalg}):
            import odd_spins_ws
    finally:
        sys.path.pop(0)
    return odd_spins_ws


WS = load_solver()


def occupations(magic):
    if magic == 2:
        return {(0, 1): 1}
    if magic in WS.OCC:
        return WS.OCC[magic]
    prior = MAGIC[MAGIC.index(magic) - 1]
    occupied = occupations(prior).copy()
    for label in ADDED_SHELLS[magic]:
        l, j2 = LETTERS.index(label[1]), int(label[2:-2])
        nr = int(label[0])
        assert occupied.get((l, j2), 0) == nr, label
        occupied[l, j2] = nr + 1
    assert sum(count * (j2 + 1) for (_, j2), count in occupied.items()) == magic
    return occupied


@lru_cache
def spectrum(z, n, species, count, kind, h=H_FM, box=BOX_FM):
    filled = occupations(count)
    orbits = []
    for l, letter in enumerate(LETTERS):
        for j2 in ((2 * l + 1, 2 * l - 1) if l else (1,)):
            occupied = filled.get((l, j2), 0)
            if kind == "hole" and occupied == 0:
                continue
            energies = WS.channel_levels("universal", species, z, n, l, j2,
                                         h=h, rbox=box, n_lev=occupied + (kind == "particle"))
            indices = (occupied,) if kind == "particle" else range(occupied)
            orbits.extend((f"{nr}{letter}{j2}/2", nr, l, j2, energies[nr]) for nr in indices)
    return sorted(orbits, key=lambda row: row[-1], reverse=(kind == "hole"))


def neighbors():
    chart = {(int(row["Z"]), int(row["N"])): row for row in read_csv(DATA / "measured/nuclides.csv")
             if row["kind"] == "ground"}
    for z, n in sorted(chart):
        if chart[z, n]["existence"] != "observed" or z not in MAGIC or n not in MAGIC:
            continue
        for species, dz, dn, count in (("n", 0, 1, n), ("p", 1, 0, z)):
            for kind, direction in (("hole", -1), ("particle", 1)):
                za, na = z + direction * dz, n + direction * dn
                zh, nh = (za, na) if kind == "particle" else (z, n)
                existence = chart.get((za, na), {}).get("existence", "not_in_NUBASE2020")
                yield z, n, species, count, kind, za, na, zh, nh, existence


def rows():
    for z, n, species, count, kind, za, na, zh, nh, existence in neighbors():
        orbitals = spectrum(zh, nh, species, count, kind)
        reference = orbitals[0][-1]
        for rank, (label, nr, l, j2, energy) in enumerate(orbitals, 1):
            ground = rank == 1 and energy < 0
            ex = abs(energy - reference) if energy < 0 and reference < 0 else None
            yield (f"nuc-{z}-{n}", f"nuc-{za}-{na}", existence, za, na, zh, nh, species, kind, rank,
                   label, nr, l, WS.jp_label(l, j2), f"{energy:.6f}", "bound" if energy < 0 else "box",
                   f"{ex:.6f}" if ex is not None else "", int(ground), H_FM, BOX_FM, SOURCE)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    write_csv(
        HERE / "woods_saxon.csv",
        "core_id card_id nubase_existence Z N potential_Z potential_N species kind energy_rank "
        "orbital radial_nodes l Jpi epsilon_MeV root_kind excitation_MeV model_ground "
        "step_fm box_fm parameter_source",
        rows(),
    )


if __name__ == "__main__":
    main()
