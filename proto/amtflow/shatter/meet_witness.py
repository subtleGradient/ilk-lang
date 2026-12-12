"""Independent geometric audit of the first-hit history, no prescribed site."""
import json
import numpy as np
from material_sample import ALPHA, mechanics, read_frame


def work_check(ref,x,tip,axis,memory,stress):
    """Virtual work of translating one tip outward at fixed material memory."""
    use = np.all(x==tip,axis=2)
    rows = use.any(axis=1)
    def edges(a):
        return a[rows,1:]-a[rows,:1]
    D = edges(ref)
    V = np.linalg.det(D)/6
    motion = use[...,None]*axis
    gradient = np.linalg.solve(edges(x),edges(motion)).swapaxes(1,2)
    predicted = np.linalg.det(edges(x))@np.sum(stress[rows]*gradient,axis=(1,2))/6

    def stored(delta):
        F = np.linalg.solve(D,edges(x+delta*motion)).swapaxes(1,2)
        J = np.linalg.det(F)
        strain = (F.swapaxes(1,2)@F-np.eye(3))/2
        strain -= np.trace(strain,axis1=1,axis2=2)[:,None,None]*np.eye(3)/3
        return V@(-.5*(J-1)+J*np.log(J)-J+1+
                  ALPHA*np.sum((strain-memory[rows])**2,axis=(1,2)))

    measured = (stored(1e-7)-stored(-1e-7))/2e-7
    if not np.isclose(predicted,measured,rtol=1e-6,atol=1e-11):
        raise ArithmeticError((predicted,measured))
    return dict(outward_force=float(-predicted),work_error=float(abs(predicted-measured)))


def audit(path):
    frames = []
    with np.load(path,allow_pickle=False) as data:
        for k in sorted(int(key.split("/")[0]) for key in data if key.endswith("/time")):
            state = read_frame(data,k)
            x,cells,seams = state["x"],state["cells"],state["seams"]
            # Detect any tied-corner inconsistency before the first split.
            unique = np.empty((cells.max()+1,3))
            unique[cells] = x
            changed = np.unique(cells[(unique[cells]!=x).any(axis=-1)])
            if not len(seams):
                assert len(changed)==0
                continue
            assert len(changed)==1 and np.all((seams==changed[0]).any(axis=1))
            tips = np.unique(x[cells==changed[0]],axis=0)
            assert tips.shape==(2,3)
            point = tips.mean(axis=0)
            # For every tetrahedron, one separating face plane gives a
            # rigorous-in-exact-arithmetic lower bound on distance to it.
            inv = np.linalg.inv(x[:,1:]-x[:,:1])
            tail = np.einsum("bi,bij->bj",point-x[:,0],inv)
            bary = np.column_stack((1-tail.sum(axis=1),tail))
            grad = np.concatenate((-inv.sum(axis=2,keepdims=True),inv),axis=2)
            distances = -bary/np.linalg.norm(grad,axis=1)
            radius = float(distances.max(axis=1).min())
            assert radius>0 and np.all(point>radius) and np.all(point<1-radius)
            # Independent local volume from the two tips and common rim.
            rim = np.setdiff1d(seams,changed)
            assert len(rim)==3
            a,b,c = unique[rim]
            gap = abs(np.cross(b-a,c-a)@(tips[1]-tips[0]))/6
            missing = 1-np.linalg.det(x[:,1:]-x[:,:1]).sum()/6
            assert abs(missing-gap)<1e-12
            axis = np.cross(b-a,c-a)
            axis /= np.linalg.norm(axis)
            axis *= np.sign(axis@(tips[1]-tips[0]))
            ref,memory = state["reference"],state["memory"]
            stress = mechanics(ref,x,state["v"],memory)["stress"]
            loads = [work_check(ref,x,t,d,memory,stress)
                     for t,d in zip(tips,(-axis,axis))]
            frames.append(dict(t=float(state["time"]),point=point.tolist(),loads=loads,
                               radius=radius,gap=float(gap),tips=tips.tolist(),rim=unique[rim].tolist()))
    if not frames:
        raise ValueError("no released frames")
    return frames


if __name__=="__main__":
    print(json.dumps(audit("meet-history.npz"),indent=1,allow_nan=False))
