"""Local R1/Maxwell controls for AST-HEAT, freeze a126c32. η rest frame, c(χ)=χ."""
from fractions import Fraction as Q

import numpy as np

from ast_nonlinear_review import inverse, matmul, transpose
from law_finite import Jet
from sc1_relax_check import ALPHA, ETA, I, TAU, State, det, dev, inv, spatial


def vector(*xs):
    return np.array(list(map(Q, xs)), dtype=object)


def form(E, B):
    F = ETA*0
    for (i, j), x in zip(((0, 1), (0, 2), (0, 3), (2, 3), (3, 1), (1, 2)), (*E, *B)):
        F[i, j], F[j, i] = x, -x
    return F


class Parcel:
    def __init__(self, P, gamma, mass, heat, root, volume, E, B):
        s = self.body = State(spatial(P), gamma, mass, heat, root)
        self.P, self.V = P, volume
        self.F = form(E, B)
        self.H = P.T @ gamma @ P
        self.M = I+heat*self.H
        assert volume > 0 and volume**2 == det(self.M)
        g = self.g = ETA.copy()
        g[1:, 1:] = inv(self.M)
        raised = g @ self.F @ g
        invariant = np.sum(raised*self.F)/4
        # η-volume densitized field current, both indices upper.
        self.T = ALPHA*volume*(raised @ self.F.T @ g - invariant*g)
        self.total = s.T+self.T
        self.flux = ALPHA*volume*(g[1:, 1:] @ E)
        self.B = B
        self.J = heat*(s.psi @ self.T @ s.psi.T)/2
        self.U = np.trace(self.H @ self.T[1:, 1:])/2
        self.den = s.s-self.U
        self.force = dev(s.mu*s.Y/2+self.J @ gamma)

    def power(self, dg):
        return np.trace(self.force @ self.body.g @ dg)

    def rates(self):
        if self.den <= 0:
            raise ValueError("lost positive thermal response")
        s = self.body
        dg = 2*s.gamma @ self.force/(s.mu*TAU)
        return dg, self.power(dg)/self.den

    def fixed_flux_energy(self, dg, dx):
        """Derivative of material plus Maxwell Hamiltonian at fixed P, D and B."""
        s = self.body
        dM = self.H*dx+s.heat*(self.P.T @ dg @ self.P)
        Z = np.outer(self.flux, self.flux)/ALPHA+ALPHA*np.outer(self.B, self.B)
        W = np.trace(self.M @ Z)/(2*self.V)
        assert W == self.T[0, 0]
        dW = np.trace(dM @ Z)/(2*self.V)-W*np.trace(inv(self.M) @ dM)/2
        return s.jet(s.psi*0, dg, dx)[0][0, 0]+dW

    def field_jet(self, k, z, shift=True):
        """Direct label wave and four independent potential variations, before Gauss."""
        s = self.body
        x = [Jet(5, 0, [Q(i == j) for j in range(5)]) for i in range(5)]
        xi = s.heat*(self.g @ s.psi.T @ s.gamma @ z)
        a = [x[i+1]+x[0]*v for i, v in enumerate(xi @ self.F)] if shift else x[1:]
        psi = [[s.psi[i, j]+x[0]*z[i]*k[j] for j in range(4)] for i in range(3)]
        pull = matmul(matmul(transpose(psi), s.gamma), psi)
        metric = [[ETA[i, j]+s.heat*pull[i][j] for j in range(4)] for i in range(4)]
        gi, determinant = inverse(metric)
        assert -determinant.c == self.V**2
        V = (-determinant/self.V**2).pow1(Q(1, 2))*self.V
        field = [[self.F[i, j]+k[i]*a[j]-k[j]*a[i] for j in range(4)] for i in range(4)]
        raised = matmul(matmul(gi, field), gi)
        L = -ALPHA*V*sum(field[i][j]*raised[i][j] for i in range(4) for j in range(4))/4
        return L

    def correction(self, k, z):
        s = self.body
        xi = s.heat*(s.psi.T @ s.gamma @ z)
        return (s.heat*(z @ s.gamma @ z)-xi @ self.g @ xi)*(k @ self.T @ k)
