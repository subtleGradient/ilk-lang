"""E3/v1: one external impulse from intact periodic rest. No time evolution."""
from dataclasses import asdict, dataclass
from decimal import Context, Decimal, localcontext
from functools import lru_cache
from hashlib import sha256
from itertools import product
import json
import math

import numpy as np


VERSION = "E3/v1"
# Issue whole blocks only. No confirmation or holdout authority before freeze.
LEDGER = {0: ("development", tuple(range(8)))}
CONTROLS = ("main", "no-drive", "weak", "mirror", "no-break")


@dataclass(frozen=True)
class Recipe:
    family: str
    scale: float                 # ell / (c t_r)
    amplitude: float             # requested rms / c, before controls
    seed: int                    # global within VERSION; block = seed // 8
    n: int
    control: str = "main"
    purpose: str = "development"

    def validate(self):
        if type(self.seed) is not int or self.seed < 0:
            raise ValueError("seed")
        entry = LEDGER.get(self.seed // 8)
        if not entry or self.purpose != entry[0] or self.seed not in entry[1]:
            raise ValueError("seed custody")
        if self.family not in ("potential", "collision") or self.control not in CONTROLS:
            raise ValueError("family/control")
        if type(self.n) is not int or self.n < 1:
            raise ValueError("resolution")
        for value in (self.scale, self.amplitude):
            if type(value) not in (int, float) or not math.isfinite(value) or value <= 0:
                raise ValueError("positive finite scale and amplitude required")

    @property
    def rms(self):
        return self.amplitude * {"no-drive": 0., "weak": .1}.get(self.control, 1.)

    @property
    def length(self):
        return 6 * math.pi * self.scale


def rest(n):
    """Cell-centred xyz; positive-direction bonds include periodic neighbours."""
    def uniform(value, *tail):
        return np.broadcast_to(value, (n, n, n, *tail))

    return dict(density=uniform(1.), pressure=uniform(.5), occupied=uniform(True),
                bonded=uniform(True, 3), displacement=uniform(0., 3),
                velocity=uniform(0., 3), strain=uniform(0., 6), memory=uniform(0., 6))


def defect(state, n):
    """Exact zero v already excludes any ordinary vortex line, tube or link."""
    reference = rest(n)
    if state.keys() != reference.keys():
        return dict(channel="schema", difference=sorted(state.keys() ^ reference.keys()))
    for name, expected in reference.items():
        a = state[name]
        if not isinstance(a, np.ndarray) or a.shape != expected.shape or a.dtype != expected.dtype:
            return dict(channel=name, error="shape/type")
        bad = a != expected
        if bad.any():
            site = tuple(map(int, np.unravel_index(bad.argmax(), bad.shape)))
            return dict(channel=name, site=site, value=str(a[site]), finite=bool(np.isfinite(a[site])))
    return None


def _key(seed, tag):
    return sha256(f"{VERSION}/{seed}/{tag}".encode()).digest()


def _phase(seed, tag):
    # Uniform disk, half-offset coordinates: the origin is absent. No host RNG or trig.
    for trial in range(128):
        key = _key(seed, f"{tag}/{trial}")
        x, y = (2 * int.from_bytes(key[i:i+4], "big") + 1 - 2**32 for i in (0, 4))
        if x*x + y*y < 2**64:
            r = math.sqrt(x*x + y*y)
            return complex(x / r, y / r)
    raise ArithmeticError(f"phase stream exhausted at {tag}")


@lru_cache(None)
def _weight(m2):
    with localcontext(Context(prec=40)):
        return float((-Decimal(m2) / 9).exp())


def _norm(phi):
    return math.sqrt(math.fsum(sum(j*j for j in m) * (z.real*z.real + z.imag*z.imag)
                               for m, z in phi.items()))


def _random(seed, tag, axis=None):
    """Hermitian scalar coefficients; exclude pure carrier harmonics in a collision."""
    phi = {}
    for m in product(range(-9, 10), repeat=3):
        if m <= (0, 0, 0):
            continue
        m2 = sum(j*j for j in m)
        if m2 > 81 or (axis is not None and m2 == m[axis]**2):
            continue
        z = _phase(seed, f"{tag}/{m}") * _weight(m2)
        phi[m] = z
        phi[tuple(-j for j in m)] = z.conjugate()
    return phi


def _collision(seed):
    axis = _key(seed, "axis")[0] % 3
    e = tuple(int(i == axis) for i in range(3))
    p = _phase(seed, "carrier")
    # cos(theta) gives the opposed slab velocities -sin(theta). Multiply each
    # independent *potential* by (1 +/- sin(theta))/2 before differentiation.
    phi = {e: p/2, tuple(-j for j in e): p.conjugate()/2}
    for side in (-1, 1):
        noise = _random(seed, f"side/{side}", axis)
        scale = .5 / _norm(noise)
        for m, z in noise.items():
            a = z * scale
            for shift, factor in ((0, .5), (1, -side*1j*p/4), (-1, side*1j*p.conjugate()/4)):
                k = tuple(j + shift*d for j, d in zip(m, e))
                # Separate binary64 operations, including on hosts with fused multiply-add.
                term = complex(a.real*factor.real - a.imag*factor.imag,
                               a.real*factor.imag + a.imag*factor.real)
                phi[k] = phi.get(k, 0j) + term
    return phi


def modes(recipe):
    """Velocity = sum i*m*phi[m]*exp(i*m.x/(3 ell)), x in [0,L)^3."""
    recipe.validate()
    if recipe.rms == 0:
        return {}
    phi = (_random(recipe.seed, "potential") if recipe.family == "potential"
           else _collision(recipe.seed))
    # Reflected convolution sums can differ by a last bit in the two half spaces.
    for m in list(phi):
        if m > (0, 0, 0):
            phi[tuple(-i for i in m)] = phi[m].conjugate()
    factor = recipe.rms / _norm(phi)
    if recipe.control == "mirror":
        phi = {(-i, j, k): z for (i, j, k), z in phi.items()}
    return {m: z * factor for m, z in sorted(phi.items())}


def mode_id(recipe, phi):
    """Hash actual physical modes, independent of grid, host byte order and solver."""
    h = sha256(recipe.length.hex().encode())
    for m, z in phi.items():
        h.update(f"\n{m}:{z.real.hex()}:{z.imag.hex()}".encode())
    return h.hexdigest()


def _sample(phi, n):
    if not phi:
        return np.zeros((n, n, n, 3))
    m = np.array(list(phi))
    shifted = np.array(list(phi.values())) * np.exp(1j * math.pi / n * m.sum(axis=1))
    spectrum = np.zeros((n, n, n, 3), complex)
    spectrum[tuple(m.T)] = 1j * m * shifted[:, None]
    v = np.fft.ifftn(spectrum, axes=(0, 1, 2), norm="forward")
    if np.max(np.abs(v.imag)) > 1e-12 * _norm(phi):
        raise ArithmeticError("non-real synthesis")
    return v.real.copy()


def _budget(v, length):
    n = len(v)
    x = ((np.arange(n) + .5)/n - .5)*length
    speed2 = np.sum(v*v, axis=-1)
    site = tuple(map(int, np.unravel_index(speed2.argmax(), speed2.shape)))
    # Integrate r cross v about the box centre; average over transverse axes first.
    moment = np.array([x @ v.mean(axis=axes) / n for axes in ((1, 2), (0, 2), (0, 1))])
    angular = moment - moment.T
    mass = length**3
    return dict(peak=math.sqrt(speed2[site]), site=site, rms=math.sqrt(speed2.mean()),
                work=float(.5 * mass * speed2.mean()),
                impulse=(mass * v.mean(axis=(0, 1, 2))).tolist(),
                angular_impulse=(mass * angular[[1, 2, 0], [2, 0, 1]]).tolist())


def launch(recipe, state, *, break_enabled):
    """Return (T0 attempt, new velocity or None). Never mutate the supplied rest state."""
    row = dict(version=VERSION, recipe=asdict(recipe), time=0, step=0)

    def stop(status, reason, **details):
        return dict(row, status=status, reason=reason, **details), None

    try:
        recipe.validate()
    except ValueError as exc:
        for key, value in row["recipe"].items():
            if isinstance(value, float) and not math.isfinite(value):
                row["recipe"][key] = str(value)
        return stop("rejected", str(exc))
    row.update(block=recipe.seed // 8, break_enabled=break_enabled)
    if break_enabled is not (recipe.control != "no-break"):
        return stop("rejected", "break policy")
    problem = defect(state, recipe.n)
    if problem:
        if not problem.get("finite", True):
            return stop("unresolved", "nonfinite rest", defect=problem)
        return stop("rejected", "not intact rest", defect=problem)
    radius = 9 if recipe.family == "potential" else 10
    if recipe.n <= 2*radius:
        return stop("unresolved", "Nyquist")
    try:
        with np.errstate(all="raise"):
            if not math.isfinite(recipe.length) or recipe.length**3 == 0:
                return stop("unresolved", "box scale")
            if recipe.control != "no-drive" and recipe.rms == 0:
                return stop("unresolved", "drive underflow")
            phi = modes(recipe)
            row.update(modes=mode_id(recipe, phi))
            v = _sample(phi, recipe.n)
            budget = _budget(v, recipe.length)
            json.dumps(budget, allow_nan=False)
            row.update(proposed=budget)
            if not math.isclose(budget["rms"], recipe.rms, rel_tol=1e-12):
                return stop("unresolved", "rms mismatch")
            if budget["peak"] >= 1:
                return stop("rejected", "speed")
            # Bernstein + Taylor from the continuous speed maximum to its
            # nearest node. If the sample does not certify the bound, refine.
            if phi and budget["peak"] >= 1 - 1.5*(math.pi*radius/recipe.n)**2:
                return stop("unresolved", "intersample speed")
    except (ArithmeticError, ValueError) as exc:
        return stop("unresolved", str(exc))
    return dict(row, status="ready"), v
