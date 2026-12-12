"""Reverse path: prescribed fields and an independent stored-frame check."""
from tempfile import TemporaryDirectory
from pathlib import Path
import numpy as np
from material_sample import ALPHA, archive, frame, metric
from meet import cube


def check():
    mesh, faces = cube(2)
    assert len(faces)>0 and np.isclose(mesh.mass.sum(),1)
    ref = mesh.x.copy()
    count = len(mesh.mass)
    zero = np.zeros((count,3))
    frames = []
    for time in (0., .5, 1.):
        # A constructed PP channel sample, not a moving-medium solution.
        slip = zero+time*np.array([.01,.02,.03])
        omega = zero+time*np.array([.03,.01,.02])
        q = 1-(np.sum(slip**2,axis=1)+np.sum(omega**2,axis=1))/ALPHA
        u = metric(q,slip,omega)
        assert np.allclose(u[:,0,0]*u[:,3,3],-1)
        assert np.allclose((u+u.swapaxes(-1,-2))[:,0,1:],0)
        assert np.allclose(u[:,0,1:],-ALPHA*slip)
        assert np.allclose(u[:,[2,3,1],[3,1,2]],-ALPHA*omega)
        frames.append(frame(mesh,ref,time,np.tile(np.eye(3),(count,1,1)),
                            np.zeros(count),np.tile(-.5*np.eye(3),(count,1,1)),
                            np.full(count,.5),(q,slip,omega)))
    mesh.x *= 2
    assert np.array_equal(frames[0]["x"],ref)
    with TemporaryDirectory() as d:
        path = Path(d)/"test.npz"
        archive(path,frames)
        with np.load(path,allow_pickle=False) as data:
            assert np.array_equal(metric(data["2/q"],data["2/slip"],data["2/rotation"]),u)
    try:
        metric(np.zeros(count),zero,zero)
    except ValueError:
        pass
    else:
        raise AssertionError("singular samples must not yield finite tensors")
    print("PASS: PP signs, reciprocity, singular rejection, detached history and round trip")


if __name__=="__main__":
    check()
