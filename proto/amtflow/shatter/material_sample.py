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


def reference_gradient(reference):
    grad = np.linalg.inv(reference[:,1:]-reference[:,:1]).swapaxes(-1,-2)
    return np.concatenate((-grad.sum(axis=1,keepdims=True),grad),axis=1)


def dev(a):
    return a-np.trace(a,axis1=-1,axis2=-2)[:,None,None]*np.eye(3)/3


def deformation(x, reference, grad, J):
    F = np.eye(3)+(x-reference).swapaxes(-1,-2)@grad
    strain = dev((F.swapaxes(-1,-2)@F-np.eye(3))/2)
    return F,strain,.5-np.log(J)


def response(F, J, pressure, elastic, velocity, grad):
    inv = np.linalg.inv(F)
    P = -(pressure*J)[:,None,None]*inv.swapaxes(-1,-2)+2*ALPHA*(F@elastic)
    stress = P@F.swapaxes(-1,-2)/J[:,None,None]
    L = velocity.swapaxes(-1,-2)@grad@inv
    rate = np.sqrt(2*np.sum(dev((L+L.swapaxes(-1,-2))/2)**2,axis=(1,2)))
    return P,stress,rate


def mechanics(reference, x, v, memory):
    """Replay the MEET law, independent of any supplied PP channels."""
    def volumes(points):
        vol = np.linalg.det(points[:,1:]-points[:,:1])/6
        if not np.isfinite(vol).all() or (vol<=0).any():
            raise ArithmeticError("invalid signed volume in history")
        return vol
    grad = reference_gradient(reference)
    J = volumes(x)/volumes(reference)
    F,strain,p = deformation(x,reference,grad,J)
    _,stress,rate = response(F,J,p,strain-memory,v,grad)
    return dict(F=F,rate=rate,stress=stress,pressure=p,pressure_ratio_proxy=p/.5)


def frame(mesh, reference, time, channels=None):
    """A detached frame, including the sided traces needed after separation."""
    values = dict(time=time, cells=mesh.cells, reference=reference, mass=mesh.mass,
                  x=mesh.x, v=mesh.v, memory=mesh.memory,
                  seams=np.asarray(sorted(mesh.seams),dtype=int).reshape(-1,3))
    if channels is not None:
        q, slip, rotation = map(np.asarray,channels)
        if q.shape != mesh.mass.shape or (q<0).any() or slip.shape!=q.shape+(3,) or rotation.shape!=slip.shape:
            raise ValueError("expected nonnegative q per material element")
        values.update(q=q,slip=slip,rotation=rotation)
    if not all(np.isfinite(a).all() for a in values.values()):
        raise ArithmeticError("nonfinite sample")
    return {name:np.array(value,copy=True) for name,value in values.items()}


def archive(path, frames):
    times = [float(f["time"]) for f in frames]
    if not times or any(a>=b for a,b in zip(times,times[1:])):
        raise ValueError("expected increasing sample times")
    shared = {k:frames[0][k] for k in ("cells","reference","mass")}
    samples = {}
    for i,f in enumerate(frames):
        if any(not np.array_equal(f[k],v) for k,v in shared.items()):
            raise ValueError("start a new history after remeshing")
        for k in ("time","x","v","memory","seams","q","slip","rotation"):
            if k in f:
                samples[f"{i}/{k}"] = f[k]
    np.savez_compressed(Path(path), **shared, **samples)


def read_frame(data, i):
    """Read minimal inputs from current or original per-frame archives."""
    def get(k):
        return data[k] if k in data else data[f"{i}/{k}"]
    state = {k:get(k) for k in ("cells","reference","mass","time","x","v","memory","seams")}
    if f"{i}/q" in data:
        state.update({k:get(k) for k in ("q","slip","rotation")})
    return state
