"""Compute validation matrix elements; does not load the target or comparator values."""
import argparse
from itertools import combinations
import json
from math import factorial
from pathlib import Path
import socket
import time

import numpy as np

from c14_gt import Packet, euler_grid, kernel
from corr_variants import Radials, VARIANTS
from corr_variants_dev import draw_ket, read
from corr_variants_gt import State, amplitude
from corr_variants_sampling import Ensemble
from gt_matrix_locv import unpack
from m05final_common import peak_rss_mib


def euler(rng,n):
    return (rng.uniform(0,2*np.pi,n),np.arccos(rng.uniform(-1,1,n)),
            rng.uniform(0,2*np.pi,n),rng.choice([-1,1],n))


def weights(j,angles,m04):
    a,b,g,_ = angles
    kv,d = m04.wigner_d_full(j,b)
    return (2*j+1)*np.exp(1j*a[:,None]*kv)[...,None]*d*np.exp(1j*g[:,None]*kv)[:,None,:]


class ValidationState:
    determinant = State.determinant

    def __init__(self,name,data,bank):
        self.cfgs = data["configs"]
        self.packets = [Packet.load(cfg) for cfg in self.cfgs]
        self.coef = unpack(data["c"])
        self.z = self.packets[0].z
        self.a = 2*self.z
        self.pairs = list(combinations(range(self.a),2))
        self.loads = [bank.packet_load(cfg) for cfg in self.cfgs]
        self.state_load = data["state_load"]
        self.mass = np.repeat([bank.m04.M_P,bank.m04.M_N],self.z)
        self.mass /= self.mass.sum()
        self.j = int(name=="6Li")
        self.coeffs_by_k = self.coef.reshape(len(self.cfgs),2*self.j+1)

    def reference_norm(self,m04,order):
        angles,w = euler_grid(order)
        W = w[:,None,None]*weights(self.j,angles,m04)
        ans = 0j
        for j,p in enumerate(self.packets):
            for start in range(0,len(w),128):
                sl = slice(start,start+128)
                cen,spin = p.rotate(m04,[v[sl] for v in angles])
                for i,left in enumerate(self.packets[:j+1]):
                    ov = kernel(left,p,cen,spin,"norm")
                    val = np.einsum("k,ekl,l,e->",self.coeffs_by_k[i].conj(),W[sl],
                                    self.coeffs_by_k[j],ov)
                    ans += val if i==j else 2*val.real
        return float(ans.real)


class LithiumKet:
    """One Haar orientation of P^1_{1K}; exact spinor and coherent K sum."""
    def __init__(self,state,bank,angle):
        self.a,self.z,self.loads,self.state_load,self.cfgs,self.pairs = (
            state.a,state.z,state.loads,state.state_load,state.cfgs,state.pairs)
        w = weights(1,angle,bank.m04)[:,0,:]
        self.packets = []
        self.bits = np.array(np.unravel_index(np.arange(8),(2,2,2))).T
        for p,c in zip(state.packets,state.coeffs_by_k):
            centers,spin = p.rotate(bank.m04,angle)
            sp = [np.where(self.bits[None,:,:,None],spin[:,None,None,sl,1],spin[:,None,None,sl,0])
                  for sl in (slice(0,3),slice(3,6))]
            self.packets.append((centers,p.widths,sp,(w@c)*p.canonical/factorial(3)))

    def wave(self,coords,indices):
        out = np.zeros((len(coords),8,8),complex)
        for k in indices:
            cen,width,spin,weight = self.packets[k]
            d = []
            for sl,s in zip((slice(0,3),slice(3,6)),spin):
                diff = coords[:,sl,None,:]-cen[:,None,sl,:]
                orb = (np.pi*width[sl]**2)**(-.75)*np.exp(-np.sum(diff**2,axis=-1)/(2*width[sl]**2))
                mat = orb[:,None]*s
                # Three rows: explicit scalar triple product in the complex
                # (bilinear) algebra of a determinant, not a Hermitian dot.
                d.append(np.sum(mat[:,:,0]*np.cross(mat[:,:,1],mat[:,:,2]),axis=-1))
            out += weight[:,None,None]*d[0][:,:,None]*d[1][:,None,:]
        return out.reshape(len(coords),64)


def li_draw(state,bank,variant,coords,rng,order):
    ket = LithiumKet(state,bank,euler(rng,len(coords[0])))
    if variant=="identity":
        return [ket.wave(x,range(len(ket.cfgs))) for x in coords]
    return draw_ket(ket,bank,variant,coords,rng,order)


def lithium(state,bank,variant,n,seed):
    rng = np.random.default_rng(seed)
    # Mixture of widths covers the alpha core and the extended deuteron tail.
    scales = [1.35,2.55]
    x = rng.normal(size=(n,6,3))*rng.choice(scales,n)[:,None,None]
    r2 = (x*x).sum(axis=(1,2))
    density = sum(np.exp(-r2/(2*s*s))/(np.sqrt(2*np.pi)*s)**18 for s in scales)/2
    rel = x-(state.mass@x)[:,None]
    shift = np.cross([0,0,1],rel)
    shift[:,3:] = 0
    shift -= (state.mass@shift)[:,None]
    h = 0.0003
    bra, = li_draw(state,bank,variant,[x],rng,rng.permutation(15))
    ket,plus,minus = li_draw(state,bank,variant,[x,x+h*shift,x-h*shift],rng,rng.permutation(15))
    spin = np.array(np.unravel_index(np.arange(64),(2,)*6)).T
    mu = (0.5-spin)@np.repeat([5.5856946893,-3.82608552],3)
    product = bra.conj()*ket
    norm = product.sum(axis=1)
    q = (3*rel[:,:3,2]**2-(rel[:,:3]**2).sum(axis=2)).sum(axis=1)
    orbital = (bra.conj()*(plus-minus)).sum(axis=1)/(2j*h)
    return np.mean(np.stack([norm,q*norm,product@mu+orbital])/density,axis=1)


def carbon(state,bank,variant,draw,seed,grid,ge):
    x,spin,inv = draw
    rng = np.random.default_rng(seed)
    bra = amplitude(state,bank,variant,x,spin,None,rng)
    ket = amplitude(state,bank,variant,x,spin,euler(rng,len(x)),rng)
    weight = inv*bra.conj()*ket
    radius = np.linalg.norm(x-(state.mass@x)[:,None],axis=2)
    j0 = np.sinc(radius[:,:,None]*grid/np.pi)
    f = (j0[:,:6].sum(axis=1)*ge[0]+j0[:,6:].sum(axis=1)*ge[1])/6
    return np.r_[weight.mean(),weight@f/len(x)]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("name",choices=("12C","6Li"))
    p.add_argument("out",type=Path)
    p.add_argument("--blocks",type=int,default=64)
    p.add_argument("--batch",type=int,default=256)
    args = p.parse_args()
    start = time.monotonic()
    bank = Radials()
    bank.max_radius = max(v[0][-1] for rows in bank.tables.values() for v in rows)
    data = read("corr-variants-states")["states"][args.name]
    state = ValidationState(args.name,data,bank)
    out = {"state":args.name,"blocks":args.blocks,"batch":args.batch,"host":socket.gethostname(),
           "reference_norm":[state.reference_norm(bank.m04,k) for k in (4,8)],"variants":{}}
    if args.name=="12C":
        grid = np.arange(121)*.025
        fold = read("he4-ff-model")["grid"]
        ge = [np.interp(grid**2,np.arange(fold["count"])*fold["q2_step_fm2"],fold[k])
              for k in ("GEp_free","GEn_free")]
        ensembles = [Ensemble(state.packets,args.batch,56000+k) for k in range(8)]
        draws = [ensembles[i%8].advance(4) for i in range(args.blocks)]
        out["q_fm_inverse"] = grid.tolist()
    for variant in ("identity",*VARIANTS):
        if args.name=="12C":
            values = np.array([carbon(state,bank,variant,d,71300+i,grid,ge) for i,d in enumerate(draws)])
        else:
            values = np.array([lithium(state,bank,variant,args.batch,89000+i) for i in range(args.blocks)])
        # Independent replicate means (interleaved chains on carbon). Keep
        # the covariance across numerator, denominator and all grid points.
        b = np.array([np.mean(values[k::8],axis=0) for k in range(8)])
        out["variants"][variant] = {"real":b.real.tolist(),"imag":b.imag.tolist()}
        out.update(wall_s=time.monotonic()-start,peak_rss_MiB=peak_rss_mib())
        args.out.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
        print(variant,round(out["wall_s"],2),flush=True)


if __name__=="__main__":
    main()
