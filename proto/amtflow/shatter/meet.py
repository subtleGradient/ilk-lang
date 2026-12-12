"""MEET: intact rest through first geometric separation. Diagnostic only."""
import itertools
import json
import sys

import numpy as np
from material_faces import Material
from material_sample import ALPHA, archive, frame

I = np.eye(3)
T = lambda a: a.swapaxes(-1,-2)


def cube(n):
    grid = np.arange((n+1)**3).reshape((n+1,)*3)
    vertices = list(np.indices(grid.shape).reshape(3,-1).T/n)
    cells, centers, potential = [], {}, {}
    for base in itertools.product(range(n),repeat=3):
        for axes in itertools.permutations(range(3)):
            path = base+np.cumsum(np.vstack((np.zeros(3,int),np.eye(3,dtype=int)[list(axes)])),axis=0)
            tet = list(grid[tuple(path.T)])
            if np.linalg.det(path[1:]-path[0])<0:
                tet[1],tet[2] = tet[2],tet[1]
            center = len(vertices)
            vertices.append(np.mean([vertices[j] for j in tet],axis=0))
            for i in range(4):
                child = tet.copy()
                child[i] = center
                face = tuple(sorted(set(tet)-{tet[i]}))
                points = np.array([vertices[j] for j in face])
                if np.any(np.all(points==0,axis=0)|np.all(points==1,axis=0)):
                    cells.append(child)
                    continue
                if face not in centers:
                    centers[face] = len(vertices)
                    vertices.append(points.mean(axis=0))
                c = centers[face]
                for j in range(4):
                    if i==j:
                        continue
                    sub = child.copy()
                    sub[j] = c
                    tri = tuple(sorted(set(sub)-{center}))
                    potential.setdefault(c,{}).setdefault(tri,[]).append(len(cells))
                    cells.append(sub)
    return Material(vertices,cells), potential


def kick(x, seed):
    rng = np.random.default_rng(seed)
    k = rng.integers(-2,3,(8,3))
    k = 2*np.pi*k[np.any(k,axis=1)]
    phase = x@k.T+rng.uniform(0,2*np.pi,len(k))
    s = np.sin(np.pi*x)**2
    grad = np.pi*np.sin(2*np.pi*x)*np.roll(s,1,axis=-1)*np.roll(s,2,axis=-1)
    return grad*np.cos(phase).sum(axis=-1,keepdims=True)-s.prod(axis=-1,keepdims=True)*(np.sin(phase)@k)


def dev(a):
    return a-np.trace(a,axis1=-1,axis2=-2)[:,None,None]*I/3


def run(seed,rms,dt,allow=True,save=False,work=False,follow=False):
    mesh, candidates = cube(4)
    ref = mesh.x.copy()
    vol = mesh.volumes()
    grad = T(np.linalg.inv(ref[:,1:]-ref[:,:1]))
    grad = np.concatenate((-grad.sum(axis=1,keepdims=True),grad),axis=1)
    fixed = np.any((ref==0)|(ref==1),axis=2)
    weight = np.broadcast_to(vol[:,None]/4,mesh.cells.shape)
    group = mesh.cells
    if save:
        rest = frame(mesh,ref,-dt,np.broadcast_to(I,(len(vol),3,3)),np.zeros(len(vol)),
                     np.broadcast_to(-.5*I,(len(vol),3,3)),np.full(len(vol),.5),
                     (np.ones(len(vol)),np.zeros((len(vol),3)),np.zeros((len(vol),3))))
    mesh.v[:] = kick(ref,seed)
    mesh.v[fixed] = 0
    mesh.v *= rms/np.sqrt(np.sum(weight[...,None]*mesh.v**2))
    ids = np.array([list(f.values()) for f in candidates.values()])
    # Owner order need not agree between triangles. Orient each independently.
    faces = [tri for f in candidates.values() for tri in f]
    owners = ids.reshape(-1,2)
    corners = np.array([[mesh.corners(c,tri) for c in pair] for pair,tri in zip(owners,faces)])
    seen = np.zeros(len(vol),bool)
    heat,frames = 0.,[rest] if save else []
    result = dict(seed=seed,rms=rms,dt=dt,allow=allow,work=work,peak=0.,error=0.,released=0,
                  peak_rate=0.,min_pressure=.5,max_min_traction=None,rate_ready=0)

    def fields():
        F = I+T(mesh.x-ref)@grad
        J = mesh.volumes()/vol
        strain = dev((T(F)@F-I)/2)
        p = .5-np.log(J)
        return F,J,strain,p

    def evaluate():
        F,J,strain,p = fields()
        elastic = strain-mesh.memory
        inv = np.linalg.inv(F)
        P = -(p*J)[:,None,None]*T(inv)+2*ALPHA*(F@elastic)
        stress = P@T(F)/J[:,None,None]
        L = T(mesh.v)@grad@inv
        rate = np.sqrt(2*np.sum(dev((L+T(L))/2)**2,axis=(1,2)))
        energy = vol@(-.5*(J-1)+J*np.log(J)-J+1+ALPHA*np.sum(elastic**2,axis=(1,2)))
        return P,stress,rate,energy,F,p

    def accel(P):
        f = -vol[:,None,None]*(grad@T(P))
        keys = group.ravel()
        mass = np.bincount(keys,weight.ravel())
        a = np.stack([np.bincount(keys,z.ravel())[group] for z in np.moveaxis(f,2,0)],axis=-1)
        a /= mass[group,None]
        a[fixed] = 0
        return a

    def relax(strain):
        nonlocal heat
        diff = strain-mesh.memory
        heat += -np.expm1(-dt)*ALPHA*(vol@np.sum(diff**2,axis=(1,2)))
        mesh.memory[:] -= np.expm1(-dt/2)*diff

    def normals():
        xyz = mesh.x.reshape(-1,3)[corners[:,0]]
        normal = np.cross(xyz[:,1]-xyz[:,0],xyz[:,2]-xyz[:,0])
        area = np.linalg.norm(normal,axis=1)/2
        normal /= 2*area[:,None]
        direction = mesh.x[owners[:,1]].mean(axis=1)-xyz[:,0]
        normal[np.sum(normal*direction,axis=1)<0] *= -1
        return normal,area

    P,stress,rate,energy,F,p = evaluate()
    end = round((.070 if follow else .25)/dt)
    triggered = False
    for step in range(end+1):
        time = step*dt
        speed = np.linalg.norm(mesh.v,axis=2).max()
        total = energy+mesh.book()[-1]+heat
        if not np.isfinite([total,speed,rate.max()]).all():
            raise ArithmeticError((seed,step,total,speed))
        result.update(time=time,peak=max(result["peak"],float(speed)),heat=float(heat))
        if rms:
            result["error"] = max(result["error"],float(abs(total/(.5*rms*rms)-1)))
        if speed>=1 or result["error"]>=.001:
            result["stop"] = "speed" if speed>=1 else "energy"
            break
        if save and (step%round((.01 if follow else .05)/dt)==0 or
                     (mesh.seams and (not follow or step%round(.001/dt)==0))):
            frames.append(frame(mesh,ref,time,F,rate,stress,p))
        if triggered:
            delta = mesh.x.reshape(-1,3)[corners[active,1]]-mesh.x.reshape(-1,3)[corners[active,0]]
            widths = np.einsum("ij,ij->i",delta.mean(axis=1),normals()[0][active])
            gap = float(vol.sum()-mesh.volumes().sum())
            positive = widths.min()>0 and gap>0
            result.update(min_jump=float(widths.min()),max_jump=float(widths.max()),gap=gap,
                          stop=("separated" if positive else "contact_unresolved") if allow else "tied")
            if follow:
                result["trace"].append([time,gap,float(widths.min()),float(widths.max())])
            if not follow or step==end or (allow and not positive):
                break
        if step==end:
            result["stop"] = "end"
            break
        seen |= rate>=1
        normal,area = normals()
        traction = np.einsum("ij,ibjk,ik->ib",normal,stress[owners],normal)
        tensile = traction>0
        best = float(traction.reshape(-1,6).min(axis=1).max())
        result.update(peak_rate=max(result["peak_rate"],float(rate.max())),
                      min_pressure=min(result["min_pressure"],float(p.min())),
                      max_min_traction=best if step==0 else max(result["max_min_traction"],best),
                      rate_ready=int(np.all(seen[owners].reshape(-1,6),axis=1).sum()))
        ready = np.all((seen[owners]&tensile).reshape(-1,6),axis=1)
        if save and ready.any() and not triggered and float(frames[-1]["time"])!=time:
            frames.append(frame(mesh,ref,time,F,rate,stress,p))
        relax(fields()[2])
        P = evaluate()[0]
        if work:
            # Within each face the first parent tetrahedron emits all of its
            # children before the second parent. Owners are thus aligned.
            weighted = (traction*area[:,None]).reshape(-1,3,2).sum(axis=1)
            ready = (weighted>0).all(axis=1)&seen[owners].reshape(-1,6).all(axis=1)
            for i in np.flatnonzero(ready):
                cells = ids[i]
                center = list(candidates)[i]
                local = (mesh.cells[cells]==center).argmax(axis=-1)
                axes = grad[cells,local]
                nodal = -vol[cells,None]*(P[cells]@axes[...,None])[...,0]
                acc = nodal.sum(axis=0)/(vol[cells].sum(axis=0)[:,None]/4)
                ready[i] = np.all(normal[3*i:3*i+3]@(acc[1]-acc[0])>0)
        if ready.any() and not triggered:
            triggered = True
            result.update(trigger=time,released=int(ready.sum()) if allow else 0)
            if follow:
                result.update(trace=[],centers=np.array(list(candidates))[ready].tolist())
            active = np.repeat(ready,3)
            if allow:
                mesh.release([tri for tri,on in zip(faces,active) if on])
                group = mesh.groups()
        mesh.v += .5*dt*accel(P)
        mesh.x += dt*mesh.v
        P,stress,rate,energy,F,p = evaluate()
        mesh.v += .5*dt*accel(P)
        relax(fields()[2])
        P,stress,rate,energy,F,p = evaluate()
        if ready.any() and not allow and not follow:
            result.update(stop="tied",gap=float(vol.sum()-mesh.volumes().sum()),
                          time=time+dt,heat=float(heat),peak=max(result["peak"],float(np.linalg.norm(mesh.v,axis=2).max())),
                          error_after=float(abs((energy+mesh.book()[-1]+heat)/(.5*rms*rms)-1)))
            break
    if save and frames:
        archive("meet-history.npz",frames)
    return result


if __name__=="__main__":
    if "--follow" in sys.argv:
        for dt in (.0005,.00025,.000125):
            for allow in (True,False):
                print(json.dumps(run(12102,.2,dt,allow=allow,follow=True,
                                     save=allow and dt==.00025)),flush=True)
        sys.exit()
    work = "--work" in sys.argv
    print(json.dumps(run(12101,0,.0005)),flush=True)
    for seed in range(12101,12105):
        for rms in (.1,.15 if work else .2):
            for dt in ((.0005,.00025) if seed==12101 else (.0005,)):
                result = run(seed,rms,dt,save=(seed,rms,dt)==(12101,.1,.0005),work=work)
                print(json.dumps(result),flush=True)
                if result["released"]:
                    print(json.dumps(run(seed,rms,dt,allow=False,work=work)),flush=True)
                    if work:
                        print(json.dumps(run(seed,rms,dt)),flush=True)
