"""Sample the two correlated A=14 norms and the GT numerator, including identity replay."""
import argparse
from itertools import combinations
import json
from math import factorial
from pathlib import Path
import socket
import time

import numpy as np

from c14_gt import Packet
from corr_variants import Radials, VARIANTS, pair_terms, species
from corr_variants_dev import read, unit_vectors
from gt_matrix_locv import unpack
from m05final_common import peak_rss_mib


def source_grid(m, name, u, v):
    if name=="14N":
        az, gamma, n = [0,np.pi/3], [0], 5
    elif max(u,v)<3:
        az, gamma, n = np.arange(3)*2*np.pi/9, [0], 5
    else:
        az, gamma, n = np.arange(6)*np.pi/3, np.arange(6)*np.pi/3, 4
    beta, weight = m.clustered_beta_grid(n)
    a,k,g,p = [v.ravel() for v in np.meshgrid(az,np.arange(len(beta)),gamma,[-1,1],indexing="ij")]
    w = weight[k]/(4*len(az)*len(gamma))
    if name=="14N":
        w = w*np.exp(1j*a)*(1+np.cos(beta[k]))/2
    return (a,beta[k],g,p),w


class State:
    def __init__(self,name,data,bank):
        self.name = name
        self.packets = [Packet.load(cfg) for cfg in data["configs"]]
        self.coef = unpack(data["c"])
        self.z = self.packets[0].z
        self.pairs = list(combinations(range(14),2))
        self.loads = [bank.packet_load(cfg) for cfg in data["configs"]]
        # Supply the missing lab-radius expectation without replaying H.
        configs = [bank.eng.prep_config(unpack(cfg["zp"]),cfg["bp"],unpack(cfg["spp"]),
                                        unpack(cfg["zn"]),cfg["bn"],unpack(cfg["spn"]))
                   for cfg in data["configs"]]
        ilam = np.zeros((len(configs),len(configs)),complex)
        for i,l in enumerate(configs):
            for j in range(i,len(configs)):
                angles,w = source_grid(bank.m04,name,i,j)
                for k in range(0,len(w),48):
                    sl = slice(k,k+48)
                    _,val = bank.m04.r2_ilam_cov(bank.eng,l,configs[j],*[x[sl] for x in angles])
                    ilam[i,j] += w[sl] @ val
                ilam[j,i] = ilam[i,j].conjugate()
        self.state_load = max(0, (self.coef.conj() @ ilam @ self.coef).real/7)

    def determinant(self,m04,coords,spin,angles,indices):
        out = np.zeros(len(coords),complex)
        for k in indices:
            p = self.packets[k]
            if angles is None:
                cen,orbspin = p.centers[None,:,:],p.spin[None,:,:]
            else:
                cen,orbspin = p.rotate(m04,angles)
            result = np.full(len(out),self.coef[k]*p.canonical,complex)
            for sl in (slice(None,self.z),slice(self.z,None)):
                widths = p.widths[sl]
                diff = coords[:,sl,None,:]-cen[:,None,sl,:]
                g = np.exp(-np.sum(diff*diff,axis=-1)/(2*widths**2))*(np.pi*widths**2)**(-.75)
                orbital = np.where(spin[:,sl,None],orbspin[:,None,sl,1],orbspin[:,None,sl,0])
                result *= np.linalg.det(g*orbital)/np.sqrt(factorial(len(widths))*1.)
            out += result
        return out


def amplitude(state,bank,variant,coords,spin,angles,rng):
    """One spin path per walker. Sum all configuration amplitudes coherently."""
    if variant=="identity":
        return state.determinant(bank.m04,coords,spin,angles,range(len(state.coef)))
    pairs = [state.pairs[k] for k in rng.permutation(len(state.pairs))]
    n = len(coords)
    random = rng.random((len(pairs),n,3))
    row = np.arange(n)
    groups = [[k] for k in range(len(state.coef))] if variant=="packet-load" else [range(len(state.coef))]
    result = np.zeros(n,complex)
    for group in groups:
        x,s = coords.copy(),spin.copy()
        w = np.ones(n,complex)
        for (i,j),u in zip(pairs,random):
            # All even radii contract from their vacuum values; the odd radius
            # is fixed. No term at all when the outgoing pair has healed.
            near = np.linalg.norm(x[:,i]-x[:,j],axis=1) <= bank.max_radius
            if not near.any():
                continue
            r = row[near]
            incoming = unit_vectors(u[r,1:])
            pair = species(i,j,state.z)
            if variant=="state-load":
                load = state.state_load
            elif variant=="packet-load":
                load = state.loads[group[0]][pair]
            elif variant=="coordinate-load":
                load = bank.midpoint_load(x[r],i,j,state.z)
            else:
                load = 0.
            terms = pair_terms(bank,x[r],i,j,pair,load,variant,incoming)
            bits = 2*s[r,i]+s[r,j]
            vals = np.concatenate([t[np.arange(len(r)),bits] for t in terms if t is not None],axis=1)
            mag = abs(vals)
            total = mag.sum(axis=1)
            chosen = np.minimum((u[r,:1]*total[:,None]>=mag.cumsum(axis=1)).sum(axis=1),mag.shape[1]-1)
            entry = vals[np.arange(len(r)),chosen]
            phase = np.divide(entry,abs(entry),out=np.zeros_like(entry),where=abs(entry)!=0)
            w[r] *= total*phase
            s[r,i],s[r,j] = (chosen%4)//2, chosen%2
            flip = r[chosen//4==1]
            x[flip,i],x[flip,j] = x[flip,j].copy(),x[flip,i].copy()
            rot = r[chosen//4==2]
            if len(rot):
                mid = (x[rot,i]+x[rot,j])/2
                shift = incoming[chosen//4==2]*np.linalg.norm(x[rot,i]-mid,axis=1)[:,None]
                x[rot,i],x[rot,j] = mid+shift,mid-shift
        result += w*state.determinant(bank.m04,x,s,angles,group)
    return result


def sample(states,bank,variant,n,seed,draw=None):
    rng = np.random.default_rng(seed)
    sigma = 1.48
    if draw is None:
        x = rng.normal(0,sigma,(n,14,3))
        spin = rng.integers(0,2,(n,14))
        inv = 2**14 * (np.sqrt(2*np.pi)*sigma)**42*np.exp((x*x).sum(axis=(1,2))/(2*sigma*sigma))
    else:
        x,spin,inv = draw
    angles = (rng.uniform(0,2*np.pi,n),np.arccos(rng.uniform(-1,1,n)),
              rng.uniform(0,2*np.pi,n),rng.choice([-1,1],n))
    d11 = 1.5*np.exp(1j*(angles[0]+angles[2]))*(1+np.cos(angles[1]))
    # Norm and transition share a parent ket and daughter bra. The chosen
    # charge boundary is the last final proton AND the first initial neutron.
    c,nit = states
    kc = amplitude(c,bank,variant,x,spin,angles,rng)
    bc = amplitude(c,bank,variant,x,spin,None,rng)
    kn = amplitude(nit,bank,variant,x,spin,angles,rng)
    bn = amplitude(nit,bank,variant,x,spin,None,rng)
    down = spin[:,6]==1
    raised = spin.copy()
    raised[:,6] = 0
    bt = amplitude(nit,bank,variant,x,raised,None,rng)
    # sqrt(3) reduced matrix, spherical sigma+ = -sqrt(2) |up><down|,
    # sqrt(N_i Z_f) from normalised identical-particle assignments.
    gt = -np.sqrt(3*2*8*7)*down*bt.conj()*kc
    return np.array([np.mean(inv*bc.conj()*kc),np.mean(inv*bn.conj()*kn*d11),np.mean(inv*gt)])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--blocks",type=int,default=48)
    parser.add_argument("--batch",type=int,default=256)
    parser.add_argument("--slater",action="store_true")
    parser.add_argument("--out",type=Path,required=True)
    args = parser.parse_args()
    start = time.monotonic()
    bank = Radials()
    bank.max_radius = max(v[0][-1] for rows in bank.tables.values() for v in rows)
    data = read("c14-gt-states")["states"]
    states = [State(k,data[k],bank) for k in ("14C","14N")]
    draws = [None]*args.blocks
    if args.slater:
        from corr_variants_sampling import Ensemble
        packets = [p for state in states for p in state.packets]
        # Round-robin independent walkers; contiguous sets of eight blocks
        # are replicates across chains, not eight successive steps of one.
        ensembles = [Ensemble(packets,args.batch,41000+k) for k in range(8)]
        draws = [ensembles[i%8].advance(4) for i in range(args.blocks)]
    out = {"host":socket.gethostname(),"state_loads":[s.state_load for s in states],
           "blocks":args.blocks,"batch":args.batch,"slater_sampling":args.slater,"variants":{}}
    for variant in ("identity",*VARIANTS):
        b = np.array([sample(states,bank,variant,args.batch,23500+i,draw) for i,draw in enumerate(draws)])
        out["variants"][variant] = {"real":b.real.tolist(),"imag":b.imag.tolist()}
        out.update(wall_s=time.monotonic()-start, peak_rss_MiB=peak_rss_mib())
        args.out.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
        print(variant,round(out["wall_s"],2),flush=True)


if __name__=="__main__":
    main()
