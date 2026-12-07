"""Development-only quadrature of correlated A=3 and A=4 packet states."""
import argparse
from itertools import combinations
import json
from pathlib import Path
import socket
import time

import numpy as np
from scipy.special import ndtri
from scipy.stats import qmc

from corr_variants import Radials, VARIANTS, pair_terms, species
from gt_matrix_locv import unpack
from m05final_common import ROOT, peak_rss_mib


RESULTS = Path(ROOT) / "nuclear/theory/results"


def read(stem):
    return json.loads((RESULTS / (stem+".json")).read_text())


class LightState:
    def __init__(self, name, bank):
        if name == "4He":
            data = read("he4-ff-model")
            state, grid = data["state"], data["grid"]
            self.cfgs, self.coeff = [state["config"]], [1.]
            self.q2 = np.arange(0, 30.01, 0.25)
            rows = (self.q2/grid["q2_step_fm2"]).round().astype(int)
            self.gp, self.gn, self.free = [np.array(grid[k])[rows] for k in ("GEp_free","GEn_free","F_primary")]
            self.state_load = max(0, 2*state["i_lambda_m04"]/4)
        else:
            data = read("trinucleon-ff-locv-model")["isotopes"][name]
            self.cfgs, self.coeff = data["state"]["cfgs"], unpack(data["state"]["c_gs"])
            self.q2, self.gp, self.gn, self.free = [
                np.array([row[k] for row in data["rows"]])
                for k in ("q2_fm2", "GEp_free", "GEn_free", "F_primary")]
            self.state_load = max(0, 2*data["I_Lambda_m04"]/3)
        self.z = len(self.cfgs[0]["bp"])
        self.a = self.z + len(self.cfgs[0]["bn"])
        self.mass = np.array([bank.m04.M_P]*self.z + [bank.m04.M_N]*(self.a-self.z))
        self.mass /= self.mass.sum()
        self.spins = np.array(np.unravel_index(np.arange(2**self.a), (2,)*self.a)).T
        self.spin_mu = (0.5-self.spins) @ np.where(np.arange(self.a)<self.z, 5.5856946893, -3.82608552)
        self.base_spin = np.ones(2**self.a)
        self.orbitals, self.loads = [], []
        for indices in (list(range(self.z)), list(range(self.z,self.a))):
            if len(indices) == 2:
                self.base_spin *= (self.spins[:,indices[1]]-self.spins[:,indices[0]])/np.sqrt(2)
            else:
                self.base_spin *= 1-self.spins[:,indices[0]]
        for c, cfg in zip(self.coeff, self.cfgs):
            w = np.r_[cfg["bp"],cfg["bn"]]
            centers = np.concatenate([unpack(cfg[k]) for k in ("zp","zn")])
            np.testing.assert_equal(centers.imag, 0)
            np.testing.assert_equal(centers[:, :2], 0)
            centers = centers[:,2].real
            canon = np.linalg.det(unpack(cfg["cp"]))*np.linalg.det(unpack(cfg["cn"]))
            pref = c*canon*np.prod((np.pi*w**2)**(-0.75))*np.exp(-sum((centers/w)**2)/2)
            self.orbitals.append((pref, 1/(2*w*w), centers/(w*w)))
            self.loads.append(bank.packet_load(cfg))
        self.pairs = list(combinations(range(self.a), 2))

    def scalar(self, coords, idx):
        # Parity leaves a like-pair singlet; J projection of its axial
        # Gaussian is the exact spherical average exp(v.n) -> sinh(v)/v.
        r2 = np.sum(coords**2, axis=-1)
        ans = np.zeros(len(r2),complex)
        for k in idx:
            pref, inv, center = self.orbitals[k]
            arg = np.linalg.norm(np.einsum("nic,i->nc",coords,center),axis=1)
            sinc = np.ones_like(arg)
            np.divide(np.sinh(arg),arg,out=sinc,where=arg!=0)
            ans += pref*np.exp(-r2@inv)*sinc
        return ans

    def charge(self, coords):
        rel = coords-(self.mass @ coords)[:,None,:]
        j0 = np.sinc(np.linalg.norm(rel,axis=2)[:,:,None]*np.sqrt(self.q2)/np.pi)
        return (self.gp*j0[:,:self.z].sum(axis=1)+self.gn*j0[:,self.z:].sum(axis=1))/self.z

    def wave(self, coords, indices):
        return self.scalar(coords,indices)[:,None]*self.base_spin


def pair_apply(wave, mat, i, j, a):
    axes = (i+1,j+1)
    qubits = np.moveaxis(wave.reshape((len(wave),)+(2,)*a+wave.shape[2:]),axes,(-2,-1))
    result = np.einsum("nij,nkj->nki",mat,qubits.reshape(len(wave),-1,4))
    return np.moveaxis(result.reshape(qubits.shape),(-2,-1),axes).reshape(wave.shape)


def unit_vectors(random):
    z = 2*random[:,0]-1
    phi = random[:,1]*(2*np.pi)
    xy = np.sqrt(1-z*z)
    return np.column_stack([xy*np.cos(phi),xy*np.sin(phi),z])


def wave_path(state, bank, variant, points, pairs, random, indices):
    """Unbiased ket by sampling the action backwards, then applying its spin matrices.

    points[1:] are optional displaced evaluations for the orbital derivative.
    Hold event choices AND their proposal probabilities fixed across displacements.
    """
    points = [x.copy() for x in points]
    steps = []
    row = np.arange(len(points[0]))
    for step, (i,j) in enumerate(pairs):
        pair = species(i,j,state.z)
        u = random[:,step]
        incoming = unit_vectors(u[:,1:])
        matrices = []
        for k, coords in enumerate(points):
            if variant == "coordinate-load":
                load = bank.midpoint_load(coords,i,j,state.z)
            elif variant == "packet-load":
                load = state.loads[indices[0]][pair]
            elif variant == "state-load":
                load = state.state_load
            else:
                load = 0.
            direct, swap, angle = pair_terms(bank,coords,i,j,pair,load,variant,incoming)
            terms = [direct,swap] if angle is None else [direct,swap,angle]
            if k == 0:
                # Frobenius norms allocate samples; changing the law of the
                # path with position is fine for values but NOT derivatives.
                norm = np.stack([np.linalg.norm(t,axis=(1,2)) for t in terms],axis=1)
                prob = norm/norm.sum(axis=1,keepdims=True)
                choice = np.minimum((u[:,0,None]>=prob.cumsum(axis=1)).sum(axis=1),len(terms)-1)
                selected = prob[row,choice,None,None]
            mat = np.stack(terms,axis=1)[row,choice]/selected
            matrices.append(mat)
            inter = choice==1
            coords[inter,i],coords[inter,j] = coords[inter,j].copy(),coords[inter,i].copy()
            rot = choice==2
            if np.any(rot):
                mid = (coords[rot,i]+coords[rot,j])/2
                vec = incoming[rot]*np.linalg.norm(coords[rot,i]-mid,axis=1)[:,None]
                coords[rot,i],coords[rot,j] = mid+vec,mid-vec
        steps.append((i,j,matrices))
    out = [state.wave(coords,indices) for coords in points]
    for i,j,mats in reversed(steps):
        out = [pair_apply(w,m,i,j,state.a) for w,m in zip(out,mats)]
    return out


def draw_ket(state,bank,variant,points,rng,order):
    pairs = [state.pairs[k] for k in order]
    u = rng.random((len(points[0]),len(pairs),3))
    indices = list(range(len(state.cfgs)))
    if variant == "packet-load":
        return np.sum([wave_path(state,bank,variant,points,pairs,u,[k]) for k in indices],axis=0)
    return wave_path(state,bank,variant,points,pairs,u,indices)


def block(state,bank,variant,coords,rng,h):
    n,a,_ = coords.shape
    # Sampling width is in fm, varying it affects variance only.
    log_proposal = -0.5*np.sum(coords**2,axis=(1,2))/1.12**2 - 3*a*np.log(np.sqrt(2*np.pi)*1.12)
    inv = np.exp(-log_proposal)
    bare = np.abs(state.scalar(coords,range(len(state.cfgs))))**2
    bra, = draw_ket(state,bank,variant,[coords],rng,rng.permutation(len(state.pairs)))
    pts = [coords]
    if a == 3:
        rel = coords-(state.mass@coords)[:,None]
        shift = np.cross([0,0,1],rel)
        shift[:,state.z:] = 0
        shift -= (state.mass@shift)[:,None]
        pts += [coords+h*shift,coords-h*shift]
    ket, *displaced = draw_ket(state,bank,variant,pts,rng,rng.permutation(len(state.pairs)))
    product = bra.conj()*ket
    norm = product.sum(axis=1).real
    # Bare control variates: E[bare (O - O_bare)] = 0 analytically.
    charge_delta = ((norm-bare)*inv) @ (state.charge(coords)-state.free) / n
    moment_num = 0.
    if displaced:
        spin = product.real@state.spin_mu
        orbital = (bra.conj()*(displaced[0]-displaced[1])).sum(axis=1).imag/(2*h)
        moment_num = np.mean((spin+orbital)*inv)
    return np.r_[np.mean(norm*inv),moment_num,charge_delta]


def first_zero(q2, values):
    i = np.where(values[:-1]*values[1:]<0)[0]
    if not len(i):
        return None
    k = i[0]
    return q2[k]-(q2[k+1]-q2[k])*values[k]/(values[k+1]-values[k])


def summarize(state, blocks):
    b = np.array(blocks)
    avg = b.mean(axis=0)
    ratios = avg[1:]/avg[0]
    err = (b[:,1:]-b[:,0,None]*ratios).std(axis=0,ddof=1)/(np.sqrt(len(b))*abs(avg[0]))
    f = state.free+ratios[1:]
    out = {"norm":avg[0], "norm_se":b[:,0].std(ddof=1)/np.sqrt(len(b)),
           "q2_fm_minus2":state.q2.tolist(), "F":f.tolist(),"F_se":err[1:].tolist()}
    if state.a==4:
        out.update(zero=first_zero(state.q2,f), lower_curve_zero=first_zero(state.q2,f-2*err[1:]),
                   upper_curve_zero=first_zero(state.q2,f+2*err[1:]))
    else:
        out.update(mu=ratios[0],mu_se=err[0])
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--blocks",type=int,default=64)
    parser.add_argument("--power",type=int,default=9)
    parser.add_argument("--names",nargs="+",default=["3H","3He","4He"])
    parser.add_argument("--variants",nargs="+",choices=VARIANTS,default=VARIANTS)
    parser.add_argument("--out",type=Path,required=True)
    args = parser.parse_args()
    start = time.monotonic()
    bank = Radials()
    out = {"blocks":args.blocks,"points_per_block":2**args.power,"states":{},
           "host":socket.gethostname(),"d0_triplet":bank.eng.d0_3s1}
    for name in args.names:
        state = LightState(name,bank)
        for variant in args.variants:
            blocks = []
            for i in range(args.blocks):
                q = qmc.Sobol(3*state.a,scramble=True,seed=42000+i)
                coords = 1.12*ndtri(q.random_base2(args.power)).reshape(-1,state.a,3)
                blocks.append(block(state,bank,variant,coords,np.random.default_rng(87000+i),0.0003))
            out["states"].setdefault(name,{})[variant] = summarize(state,blocks)
            out.update(wall_s=time.monotonic()-start, peak_rss_MiB=peak_rss_mib())
            args.out.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
            print(name,variant,round(out["wall_s"],2),flush=True)


if __name__=="__main__":
    main()
