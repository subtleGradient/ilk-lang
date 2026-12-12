"""D1 on-demand diagnostics. Geometry alone supplies none of these fields."""
import numpy as np
from scipy.ndimage import map_coordinates

if __package__:
    from .detect3 import geometry, regions
else:
    from detect3 import geometry, regions


def circulation(part, velocity, sampled, points, background=None):
    """Two transverse loops in a sampled xy plane through a z-winding void."""
    if part.axes != (2,) or velocity.shape != (*sampled.shape, 3) or sampled.dtype != bool:
        raise ValueError("need an xy section of a z-winding component")
    xy = part.xyz[:, :2]
    center = xy.mean(0)
    radius = np.linalg.norm(xy-center, axis=1).max() + np.sqrt(2)/2
    t = np.arange(points)*(2*np.pi/points)
    unit = np.column_stack((np.cos(t), np.sin(t)))

    def integral(field, coord, tangent):
        values = np.column_stack([map_coordinates(field[..., k], coord.T, order=1,
                                                    mode="grid-wrap") for k in (0, 1)])
        if not np.isfinite(values).all():
            raise ValueError("nonfinite loop sample")
        return float((values*tangent).sum()*2*np.pi/points)

    results = []
    for r in (1.5*radius, 2*radius):
        coord = center + r*unit
        lo = np.floor(coord).astype(int)
        for delta in ((0, 0), (0, 1), (1, 0), (1, 1)):
            if not sampled[tuple(((lo+delta) % sampled.shape).T)].all():
                raise ValueError("loop leaves sampled material")
        tangent = part.dx*r*unit[:, ::-1]*[-1, 1]
        total = integral(velocity, coord, tangent)
        bg = None if background is None else integral(background, coord, tangent)
        results.append(dict(radius=part.dx*r, total=total, background=bg,
                            residual=None if bg is None else total-bg))
    return results


def tubes(vorticity, dx, cut, diagonal):
    """Candidates from supplied residual vorticity, independent of empty-volume geometry."""
    if (vorticity.ndim != 4 or vorticity.shape[-1] != 3 or not np.isfinite(vorticity).all()
            or not np.isfinite(cut) or cut <= 0):
        raise ValueError("invalid vorticity or magnitude cut")
    strength2 = np.einsum("...i,...i->...", vorticity, vorticity)
    parts, rejected = regions(strength2 >= cut**2, dx)
    found = []
    for part in parts:
        result = geometry(part, diagonal)
        if "spine" not in result:
            rejected.append(("no-spine", part))
            continue
        x = result["spine"]
        tangent = np.roll(x, -1, axis=0) - np.roll(x, 1, axis=0)
        w = vorticity[tuple((np.floor(x/dx).astype(int) % len(vorticity)).T)]
        norm = np.linalg.norm(w, axis=1)*np.linalg.norm(tangent, axis=1)
        if not (norm > 0).all():
            rejected.append(("undefined-direction", part))
            continue
        coherence = abs(np.mean(np.sum(tangent*w, axis=1)/norm))
        if coherence < .8:
            rejected.append(("incoherent", part))
            continue
        found.append(dict(result, coherence=coherence))
    return found, rejected


def mechanics(position, velocity, mass, current=None, volume=None):
    """Selected material parcels in one lift. Separate intrinsic from orbital angular momentum."""
    if (position.shape != velocity.shape or position.shape != (len(mass), 3)
            or mass.ndim != 1 or not mass.size or not (mass > 0).all()
            or not all(np.isfinite(x).all() for x in (position, velocity, mass))):
        raise ValueError("invalid parcel samples")
    momentum = mass[:, None]*velocity
    impulse = momentum.sum(0)
    center = np.average(position, axis=0, weights=mass)
    spin = np.cross(position-center, momentum).sum(0)
    charge_current = None
    if current is not None:
        if (volume is None or current.shape != position.shape or volume.shape != mass.shape
                or not (volume > 0).all() or not np.isfinite(current).all() or not np.isfinite(volume).all()):
            raise ValueError("need sampled current density and volumes")
        charge_current = (current*volume[:, None]).sum(0)
    return dict(kinetic=.5*(momentum*velocity).sum(), impulse=impulse, spin=spin,
                orbital=np.cross(center, impulse), integrated_current=charge_current)
