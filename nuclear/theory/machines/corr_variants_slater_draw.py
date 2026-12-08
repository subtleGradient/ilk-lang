"""Independent continuous-space draws from a mixture of normalized packet determinants."""
from itertools import product
from math import factorial

import numpy as np

from corr_variants_sampling import gauss_log, row_value


class Orbitals:
    def __init__(self, packet, sl):
        self.centers = packet.centers[sl]
        self.spin = packet.spin[sl]
        self.widths = packet.widths[sl]
        self.m = len(self.widths)
        w = self.widths
        denom = w[:, None]**2 + w**2
        diff = self.centers.conj()[:, None] - self.centers
        gram = ((2*w[:, None]*w/denom)**1.5 * np.exp(-(diff**2).sum(axis=2)/(2*denom))
                * (self.spin.conj() @ self.spin.T))
        ev, v = np.linalg.eigh(gram)
        if ev[0] <= 1e-10:
            raise ValueError("singular canonical packet")
        self.c = v / np.sqrt(ev)
        self.det_gram = np.prod(ev)
        self.t = gram.diagonal().real.copy()
        # Draw an orbital uniformly, then its normalized |phi_i(x,s)|².
        # ||phi C P||² <= M q(x,s) for every remaining projector P.
        bound = self.c.conj().T @ ((self.m*self.t)[:, None]*self.c)
        self.bound = np.linalg.eigvalsh(bound)[-1]*(1+1e-12)
        self.p_down = abs(self.spin[:, 1])**2 / (abs(self.spin)**2).sum(axis=1)

    def draw(self, n, rng):
        coords = np.empty((n, self.m, 3))
        spins = np.empty((n, self.m), int)
        projector = np.tile(np.eye(self.m, dtype=complex), (n, 1, 1))
        for j in range(self.m):
            live = np.arange(n)
            while len(live):
                # Multiple proposals for each still-empty slot. Keep only its
                # first success; oversampling does not alter the conditional law.
                tries = max(1, min(96, int(self.bound/(self.m-j))))
                k = rng.integers(self.m, size=(len(live), tries))
                x = self.centers.real[k] + rng.normal(size=(*k.shape, 3))*self.widths[k, None]/np.sqrt(2)
                s = (rng.random(k.shape) < self.p_down[k]).astype(int)
                raw = row_value(x, s, self.centers, self.spin, self.widths)
                q = (abs(raw)**2 / self.t).mean(axis=-1)
                v = (raw @ self.c) @ projector[live]
                norm = (abs(v)**2).sum(axis=-1)
                if np.any(norm > (1+1e-9)*self.bound*q):
                    raise ArithmeticError("invalid proposal bound")
                accept = rng.random(k.shape)*self.bound*q < norm
                done = accept.any(axis=1)
                rows = np.where(done)[0]
                it = accept[rows].argmax(axis=1)
                selected = live[rows]
                coords[selected, j], spins[selected, j] = x[rows, it], s[rows, it]
                unit = v[rows, it] / np.sqrt(norm[rows, it, None])
                projector[selected] -= unit.conj()[:, :, None]*unit[:, None, :]
                live = live[~done]
        return coords, spins

    def density(self, x, s):
        if s is not None:
            mat = row_value(x, s, self.centers, self.spin, self.widths)
            density = abs(np.linalg.det(mat))**2
        else:
            if self.m != 3:
                raise ValueError("only the lithium estimator sums all output spins")
            up = row_value(x, np.zeros(x.shape[:2], int), self.centers, self.spin, self.widths)
            down = row_value(x, np.ones(x.shape[:2], int), self.centers, self.spin, self.widths)
            density = np.zeros(len(x))
            for bits in product((False, True), repeat=self.m):
                mat = np.where(np.array(bits)[None, :, None], down, up)
                density += abs(np.linalg.det(mat))**2
        return density / (self.det_gram * factorial(self.m))


class DirectMixture:
    def __init__(self, state):
        self.z = state.z
        self.a = state.a
        self.sigma = 1.48
        self.orbitals = [(Orbitals(p, slice(None, self.z)), Orbitals(p, slice(self.z, None)))
                         for p in state.packets]
        for p, (protons, neutrons) in zip(state.packets, self.orbitals):
            np.testing.assert_allclose(abs(p.canonical)**2 * protons.det_gram * neutrons.det_gram,
                                       1, atol=3e-9, rtol=0)

    def draw(self, n, rng, sum_spin=False):
        x = rng.normal(0, self.sigma, (n, self.a, 3))
        s = rng.integers(2, size=(n, self.a))
        groups = np.array_split(rng.permutation(n), len(self.orbitals)+1)
        for rows, (p, nn) in zip(groups, self.orbitals):
            x[rows, :self.z], s[rows, :self.z] = p.draw(len(rows), rng)
            x[rows, self.z:], s[rows, self.z:] = nn.draw(len(rows), rng)
        density = len(groups[-1])*np.exp(gauss_log(x, self.sigma).sum(axis=1))
        if sum_spin:
            density *= 2**self.a
        for rows, (p, nn) in zip(groups, self.orbitals):
            density += len(rows) * p.density(x[:, :self.z], None if sum_spin else s[:, :self.z]) * (
                nn.density(x[:, self.z:], None if sum_spin else s[:, self.z:]))
        return x, s, n / density
