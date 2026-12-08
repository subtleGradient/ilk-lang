"""Signed LOCV radial bank and pair action for the frozen state variants."""
from itertools import combinations
from pathlib import Path
import sys

import numpy as np

from m05final_common import ROOT
from trinucleon_ff_locv import F_M04, SHA_M04, ff


VARIANTS = ("V-local", "state-load", "packet-load", "coordinate-load",
            "J1-local", "D-identity", "S-column")
IDENTITY = np.eye(4)
SINGLET = np.outer([0, 1, -1, 0], [0, 1, -1, 0]) / 2
TRIPLET = IDENTITY - SINGLET


def tensor(direction):
    """S12 / sqrt(8), in the |up up>, |up down>, |down up>, |down down> basis."""
    x, y, z = direction.T
    sigma = np.stack([z, x-1j*y, x+1j*y, -z], axis=-1).reshape(-1, 2, 2)
    product = np.einsum("nij,nkl->nikjl", sigma, sigma).reshape(-1, 4, 4)
    return (3*product - (TRIPLET - 3*SINGLET)) / np.sqrt(8)


class Radials:
    """Capture locals on return from the pinned solver; no second eigenproblem."""

    def __init__(self):
        path = Path(ROOT) / "repos/asymmetric-tensor/Nuclear Geometry" / F_M04
        self.m04 = ff.load(path, "m04", SHA_M04)
        self.tables = {}

        def capture(frame, event, result):
            if event != "return" or frame.f_code.co_filename != str(path):
                return
            v = frame.f_locals
            if frame.f_code.co_name == "solve_neumann_even" and frame.f_back.f_code.co_name == "__init__":
                key = v["ch_c"]
                self.tables.setdefault(key, []).append((v["rc"], v["gs"], v["gd"]))
            if frame.f_code.co_name == "solve_odd":
                self.tables[v["ch_od"]] = [(v["rc"], v["gp"], np.zeros_like(v["gp"]))]

        previous = sys.getprofile()
        sys.setprofile(capture)
        try:
            self.eng = self.m04.MultiWidthGCMEngine()
        finally:
            sys.setprofile(previous)
        assert len(self.tables) == 8
        for key, rows in self.tables.items():
            assert len(rows) == (13 if key.endswith("ev") else 1)
            for radius, scalar, d_wave in rows:
                np.testing.assert_allclose([scalar[-1], d_wave[-1]], [1, 0], atol=1e-14)
                assert np.all(np.diff(radius) > 0)

    def at(self, key, radius, load):
        rows = self.tables[key]
        index = np.broadcast_to(np.clip(load / 0.3, 0, len(rows)-1), radius.shape)
        lo = index.astype(int)
        hi = np.minimum(lo + 1, len(rows)-1)
        central, d = np.zeros_like(radius), np.zeros_like(radius)
        for indices, weights in ((lo, 1-(index-lo)), (hi, index-lo)):
            for j in np.unique(indices[weights > 0]):
                mask = (indices == j) & (weights > 0)
                r = radius[mask]
                grid, s, t = rows[j]
                central[mask] += weights[mask] * np.interp(r, grid, s, right=1)
                d[mask] += weights[mask] * np.interp(r, grid, t, right=0) * np.minimum(1, (r/grid[0])**2)
        return central, d

    def midpoint_load(self, coords, i, j, z):
        mid = (coords[:, i] + coords[:, j])/2
        load = np.zeros(len(mid))
        for k in range(coords.shape[1]):
            if k in (i, j):
                continue
            weights = sum(self.eng.fits["s_"+species(v, k, z)] for v in (i, j))/2
            d2 = np.sum((mid-coords[:, k])**2, axis=1)
            load += np.exp(-d2[:, None]*self.eng.al5) @ weights
        return np.maximum(load, 0)

    def packet_load(self, config):
        from gt_matrix_locv import unpack
        cfg = self.eng.prep_config(unpack(config["zp"]), config["bp"], unpack(config["spp"]),
                                   unpack(config["zn"]), config["bn"], unpack(config["spn"]))
        loads = np.r_[cfg[8], cfg[9]]
        pair = np.block([[cfg[10], cfg[12]], [cfg[12].T, cfg[11]]])
        values = {}
        for i, j in combinations(range(len(loads)), 2):
            values.setdefault(species(i, j, len(cfg[0])), []).append((loads[i]+loads[j])/2-pair[i, j])
        return {key: max(0, np.mean(v)) for key, v in values.items()}


def species(i, j, z):
    return "pp" if max(i, j) < z else "nn" if min(i, j) >= z else "pn"


def pair_terms(bank, coords, i, j, pair, load, variant, incoming):
    """Kernels on the direct, coordinate-interchanged and angle-averaged ket.

    The last integral uses unit solid-angle measure at fixed midpoint/radius.
    Its incoming direction is sampled independently of the outgoing one.
    """
    difference = coords[:, i]-coords[:, j]
    radius = np.linalg.norm(difference, axis=1)
    direction = difference / np.maximum(radius[:, None], 1e-100)
    singlet, _ = bank.at(f"V0_{pair}_ev", radius, load)
    even = singlet[:, None, None]*SINGLET
    if pair != "pn":
        triplet, _ = bank.at(f"V1_{pair}_od", radius, 0)
        even = even + TRIPLET
        odd = triplet[:, None, None]*TRIPLET + SINGLET
        angular = None
    else:
        central, d = bank.at("VC_pn_ev", radius, load)
        s_odd, _ = bank.at("V0_pn_od", radius, 0)
        t_odd, _ = bank.at("VC_pn_od", radius, 0)
        odd = s_odd[:, None, None]*SINGLET + t_odd[:, None, None]*TRIPLET
        a, b = (central-1)[:, None, None], d[:, None, None]
        out = tensor(direction)
        angular = None
        if variant in ("S-column", "J1-local"):
            even = even + TRIPLET
            angular = a*TRIPLET + b*out
            if variant == "J1-local":
                inc = tensor(incoming)
                angular = angular + b*inc + (a-b/np.sqrt(2))*(out @ inc)
        else:
            even = even + central[:, None, None]*TRIPLET + b*out
            if variant == "D-identity":
                angular = (-a+b/np.sqrt(2))*(out @ tensor(incoming))
    return (even+odd)/2, (even-odd)/2, angular
