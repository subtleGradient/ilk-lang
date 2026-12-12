"""PROPOSED planar opening instrument, not evidence or an inception law.

Isentropic Euler, rho0 = c = 1, pc = 1/2. Assume that release stops at
P = 0 and that any excess separation opens empty space between material
surfaces. Sample solve("K", State(1, -1), State(1, 1)).sample(x/t), t > 0.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import exp, isfinite, log, sqrt


@dataclass(frozen=True)
class State:
    rho: float
    u: float | None


VACUUM = State(0, None)


def rho_cut(law):
    if law == "K":
        return exp(-0.5)
    if law == "S":
        return 0.5
    raise ValueError(f"unknown pressure law {law!r}")


def pressure(law, rho):
    cut = rho_cut(law)
    if rho == 0 or rho == cut:
        return 0.0
    if not isfinite(rho) or rho < cut:
        raise ValueError(f"outside {law} fluid domain: rho={rho}")
    return 0.5 + log(rho) if law == "K" else rho - 0.5


def _sound(law, rho):
    return 1 / sqrt(rho) if law == "K" else 1.0


def release(law, rho):
    """Available velocity change J(rho) = integral_cut^rho a(r) dr/r."""
    cut = rho_cut(law)
    if not isfinite(rho) or rho < cut:
        raise ValueError(f"outside {law} fluid domain: rho={rho}")
    if law == "K":
        return 2 * (_sound(law, cut) - _sound(law, rho))
    return log(rho) - log(cut)


@dataclass(frozen=True)
class Fan:
    outer: State
    inner: State
    head: float
    tail: float


@dataclass(frozen=True)
class Solution:
    law: str
    left: Fan
    right: Fan

    @property
    def gap(self):
        """Open interval in xi, or None for connected fluid (including equality)."""
        if self.left.inner.u < self.right.inner.u:
            return self.left.inner.u, self.right.inner.u
        return None

    def sample(self, xi):
        """Fluid trace at each material surface. No velocity in the open gap."""
        if not isfinite(xi):
            raise ValueError(f"nonfinite xi={xi}")
        for sign, fan in ((-1, self.left), (1, self.right)):
            if sign * xi >= sign * fan.head:
                return fan.outer
            if sign * xi > sign * fan.tail:
                # xi = u + sign*a. Anchor at the nearer endpoint to
                # avoid reconstructing a boundary density by cancellation.
                if abs(xi - fan.tail) < abs(xi - fan.head):
                    base, origin = fan.inner, fan.tail
                else:
                    base, origin = fan.outer, fan.head
                distance = sign * (xi - origin)
                if self.law == "K":
                    # a_base - a = distance, du = 2*(xi - origin).
                    ratio = 1 - distance / _sound(self.law, base.rho)
                    state = State(base.rho / ratio**2, base.u + 2 * (xi - origin))
                else:
                    state = State(base.rho * exp(distance), xi - sign)
                if not fan.inner.rho <= state.rho <= fan.outer.rho:
                    raise ArithmeticError(f"unresolved fan at xi={xi}: {state}, {fan}")
                return state
            if sign * xi >= sign * fan.inner.u:
                return fan.inner
        return VACUUM


def solve(law, left, right):
    """Two rarefactions only; a zero-strength fan is allowed."""
    for state in (left, right):
        if state.u is None or not isfinite(state.u):
            raise ValueError(f"expected initial fluid: {state}")
    jl, jr = release(law, left.rho), release(law, right.rho)
    jump = right.u - left.u
    if not isfinite(jump):
        raise ArithmeticError(f"unresolved velocity jump: {left}, {right}")
    if jump < abs(jl - jr):
        raise ValueError("not a two-rarefaction problem; shocks unsupported")

    cut = rho_cut(law)
    if jump > jl + jr:
        lstar, rstar = State(cut, left.u + jl), State(cut, right.u - jr)
        if not lstar.u < rstar.u:
            raise ArithmeticError(f"unresolved gap: {law}, {left}, {right}")
    elif jump == abs(jl - jr):
        lstar = rstar = left if jl <= jr else right
    else:
        # Matching velocities gives 2 J(star) = J(L) + J(R) - jump.
        j = (jl + jr - jump) / 2
        rho = cut
        if j > 0:
            rho = 1 / (_sound(law, cut) - j / 2)**2 if law == "K" else cut * exp(j)
        u = (left.u + right.u + (jl - jr)) / 2
        lstar = rstar = State(rho, u)

    def fan(sign, outer, inner):
        head = outer.u + sign * _sound(law, outer.rho)
        tail = inner.u + sign * _sound(law, inner.rho)
        if not (cut <= inner.rho <= outer.rho and sign * head >= sign * tail > sign * inner.u):
            raise ArithmeticError(f"unresolved {law} fan: {outer}, {inner}, head={head}, tail={tail}")
        return Fan(outer, inner, head, tail)

    return Solution(law, fan(-1, left, lstar), fan(1, right, rstar))
