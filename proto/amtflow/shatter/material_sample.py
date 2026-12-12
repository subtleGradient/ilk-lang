"""Material coordinates and PP §3.3 observables. Unknown channels stay absent."""
from pathlib import Path

import numpy as np

ALPHA = 1/137.035999084


def metric(q, slip, rotation):
    """q=alpha_s squared, slip=v_perp/c, rotation=t_p Omega in xyz order."""
    q, slip, rotation = (np.asarray(a, float) for a in (q, slip, rotation))
    if slip.shape != q.shape+(3,) or rotation.shape != slip.shape:
        raise ValueError("one pair of 3-vectors per q")
    if not all(np.isfinite(a).all() for a in (q, slip, rotation)) or (q <= 0).any():
        raise ValueError("no finite metric at this sample")
    u = np.zeros(q.shape+(4,4))
    with np.errstate(over="raise", divide="raise"):
        u[...,0,0] = -q
        for i in range(3):
            a,b = (i+1)%3+1, (i+2)%3+1
            u[...,i+1,i+1] = 1/q
            u[...,0,i+1] = -ALPHA*slip[...,i]
            u[...,i+1,0] = -u[...,0,i+1]
            u[...,a,b] = -ALPHA*rotation[...,i]
            u[...,b,a] = -u[...,a,b]
    return u


def frame(mesh, reference, time, F, rate, stress, pressure, channels=None):
    """A detached frame, including the sided traces needed after separation."""
    values = dict(time=time, cells=mesh.cells, reference=reference, mass=mesh.mass,
                  x=mesh.x, v=mesh.v, memory=mesh.memory, F=F, rate=rate,
                  stress=stress, pressure=pressure, pressure_ratio_proxy=pressure/.5,
                  seams=np.asarray(sorted(mesh.seams),dtype=int).reshape(-1,3))
    if channels is not None:
        q, slip, rotation = map(np.asarray,channels)
        if q.shape != mesh.mass.shape or (q<0).any():
            raise ValueError("expected nonnegative q per material element")
        valid = q>0
        metric(q[valid],slip[valid],rotation[valid])
        values.update(q=q,slip=slip,rotation=rotation,finite_metric=valid)
    if not all(np.isfinite(a).all() for a in values.values()):
        raise ArithmeticError("nonfinite sample")
    return {name:np.array(value,copy=True) for name,value in values.items()}


def archive(path, frames):
    times = [float(f["time"]) for f in frames]
    if not times or any(a>=b for a,b in zip(times,times[1:])):
        raise ValueError("expected increasing sample times")
    np.savez_compressed(Path(path), **{f"{i}/{k}":v for i,f in enumerate(frames)
                                     for k,v in f.items()})
