"""Random longitudinal loading, exact linear mode evolution until a sampled gate."""
import json
from functools import lru_cache

import numpy as np
from scipy.fft import irfftn, rfftn
from scipy.linalg import expm

G = 1/137.035999084
H = 4*G/3
indices = np.indices((19,19,10)).reshape(3,-1).T - [9,9,0]
n2 = np.sum(indices**2,axis=1)
indices = indices[(n2>0)&(n2<=81)]
length = np.linalg.norm(indices,axis=1)
unit = indices/length[:,None]
mult = np.where(indices[:,2]==0,1,2)


@lru_cache(12)
def propagator(scale, samples):
    k, lookup = np.unique(length/(3*scale),return_inverse=True)
    return np.array([expm(np.array([[0,-w,-w*H],[w,0,0],[w,0,-1]])*scale/samples)
                     for w in k])[lookup]


def run(seed, scale, n, rms, refine=False):
    samples = 20 if n==32 else 40
    dt = scale/samples
    transform = propagator(scale,samples)
    phase = rfftn(np.random.default_rng(seed).standard_normal((32,)*3))[tuple(indices.T)]
    shape = length*np.exp(-length**2/9)
    modes = np.zeros((len(length),3),complex)
    modes[:,0] = rms*shape/np.sqrt(mult@(shape**2))*phase/abs(phase)
    buf = np.zeros((n,n,n//2+1),complex)

    def field(coeff):
        buf[tuple(indices.T)] = coeff
        return irfftn(buf,norm="forward")

    def contact(left):
        lo,hi = 0.,dt
        while hi-lo >= 1e-9*scale:
            mid = (hi+lo)/2
            trial = np.einsum("nij,nj->ni",propagator(scale,scale/mid),left)
            p = .5+field(trial[:,1])
            if p.min() <= .5*G**2:
                hi = mid
            else:
                lo = mid
        trial = np.einsum("nij,nj->ni",propagator(scale,scale/hi),left)
        p = .5+field(trial[:,1])
        site = np.unravel_index(p.argmin(),p.shape)
        assert abs(p[site]-.5*G**2)<1e-8
        def tensor(coeff):
            return np.array([[field(coeff*(unit[:,i]*unit[:,j]-(i==j)/3))[site]
                              for i in range(3)] for j in range(3)])
        stress = tensor(-2*G*trial[:,2])
        dev_rate = tensor(-length*trial[:,0]/(3*scale))
        return dict(time=(step-1)*dt+hi,site=site,pressure=p[site],
                    principal=np.linalg.eigvalsh(stress-p[site]*np.eye(3)).tolist(),
                    shear_energy=np.sum(stress**2)/(4*G),
                    rate=np.sqrt(2*np.sum(dev_rate**2)),prior=bool(history[site]))

    history = np.zeros((n,n,n),bool)
    record = dict(seed=seed,scale=scale,n=n,rms=rms,rate_first=None,
                  peak=0.,peak_rate=0.,lowest=.5,stop="end")
    previous = np.inf
    for step in range(3*samples+1):
        u,b,m = modes.T
        energy = float(mult@(abs(u)**2+abs(b)**2+H*abs(m)**2)/2)
        if not 0 <= energy <= previous*(1+1e-12):
            raise ArithmeticError((record,step,previous,energy))
        previous = energy
        speed2 = sum(field(1j*u*e)**2 for e in unit.T)
        rate2 = np.zeros_like(speed2)
        for i in range(3):
            for j in range(i+1):
                dev = unit[:,i]*unit[:,j] - (i==j)/3
                rate2 += (2 if i==j else 4)*field(-length*u*dev/(3*scale))**2
        pressure = .5+field(b)
        speed = float(np.sqrt(speed2.max()))
        rate = float(np.sqrt(rate2.max()))
        low = float(pressure.min())
        if not np.isfinite([low,speed,rate]).all():
            raise ArithmeticError((record,step,low,speed,rate))
        if step==0:
            np.testing.assert_allclose(speed2.mean(),rms**2,rtol=1e-12)
            assert low==.5 and not np.any(m)
            record.update(launch=speed, launch_rate=rate)
        record.update(peak=max(speed,record["peak"]),peak_rate=max(rate,record["peak_rate"]),
                      lowest=min(low,record["lowest"]),time=step*dt,energy=energy)
        if rate>=1 and record["rate_first"] is None:
            record["rate_first"] = step*dt
        if speed>=1:
            record.update(stop="speed",site=np.unravel_index(speed2.argmax(),speed2.shape))
            break
        if low<=.5*G**2:
            if refine:
                record["contact"] = contact(last)
            site = np.unravel_index(pressure.argmin(),pressure.shape)
            record.update(stop="state",prior_rate=bool(history[site]),site=site,
                          local_rate=float(np.sqrt(rate2[site])),sample_pressure=low)
            break
        history |= rate2>=1
        last = modes
        modes = np.einsum("nij,nj->ni",transform,modes)
    return record


if __name__=="__main__":
    import sys
    refine = "--contact" in sys.argv
    for n,seeds in [(32,8),(64,2)]:
        for seed in range(12001,12001+seeds):
            for scale in (.1,1.,10.):
                for rms in ((0.,.1,.2) if seed==12001 else (.1,.2)):
                    if refine and rms != .2:
                        continue
                    print(json.dumps(run(seed,scale,n,rms,refine),default=int,allow_nan=False),flush=True)
