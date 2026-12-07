"""Importance sample a mixture of unprojected, normalized Slater densities and a Gaussian."""
from math import factorial

import numpy as np


def gauss_log(coords, sigma):
    """Log proposal on coordinates and a uniformly sampled up/down spin."""
    return -np.sum(coords**2,axis=-1)/(2*sigma**2)-3*np.log(np.sqrt(2*np.pi)*sigma)-np.log(2)


def row_value(x, s, centers, spinors, widths):
    delta = x[...,None,:]-centers
    g = np.exp(-np.sum(delta*delta,axis=-1)/(2*widths**2))*(np.pi*widths**2)**(-.75)
    return g*np.where(s[...,None],spinors[:,1],spinors[:,0])


class Ensemble:
    """Independent chains in each packet; normalization of each determinant is known.

    A whole-label shuffle mixes like-particle spin assignments even for a
    determinant that fixes the number of up spins exactly.
    """
    def __init__(self, packets, n, seed, sigma=1.48):
        self.packets, self.sigma = packets, sigma
        self.rng = np.random.default_rng(seed)
        a = len(packets[0].widths)
        self.x = self.rng.normal(0,sigma,(n,a,3))
        self.s = self.rng.integers(0,2,(n,a))
        # Exactly the same proportions are used in the importance denominator.
        self.groups = np.array_split(self.rng.permutation(n),len(packets)+1)
        self.cache = []
        for group,p in zip(self.groups,packets):
            species = []
            for sl in (slice(None,p.z),slice(p.z,None)):
                cen, sp, width = p.centers[sl],p.spin[sl],p.widths[sl]
                nsp = len(width)
                # Start at a nonzero determinant. An aligned-spin valence
                # can make the nearest half-filled assignment exactly zero.
                spin = np.argmax(abs(sp),axis=1)
                self.s[group,sl] = spin
                mat = row_value(self.x[group,sl],self.s[group,sl],cen,sp,width)
                assert np.all(abs(np.linalg.det(mat))>0)
                species.append(mat)
            self.cache.append(species)
        self.advance(40)

    def advance(self,sweeps=2):
        rng = self.rng
        for _ in range(sweeps):
            for group,p,mats in zip(self.groups,self.packets,self.cache):
                for sl,mat in zip((slice(None,p.z),slice(p.z,None)),mats):
                    cen, sp, width = p.centers[sl],p.spin[sl],p.widths[sl]
                    absolute = np.arange(len(p.widths))[sl]
                    old_det = np.linalg.det(mat)
                    for j in rng.permutation(len(width)):
                        particle = absolute[j]
                        xs = rng.normal(0,self.sigma,(len(group),3))
                        spin = rng.integers(0,2,len(group))
                        new = row_value(xs,spin,cen,sp,width)
                        old = mat[:,j].copy()
                        mat[:,j] = new
                        det = np.linalg.det(mat)
                        log_ratio = gauss_log(self.x[group,particle],self.sigma)-gauss_log(xs,self.sigma)
                        accept = rng.random(len(group))*abs(old_det)**2 < abs(det)**2*np.exp(log_ratio)
                        self.x[group[accept],particle],self.s[group[accept],particle] = xs[accept],spin[accept]
                        old_det[accept] = det[accept]
                        mat[~accept,j] = old[~accept]
        # Random label permutations leave the determinant norm invariant.
        x,s = self.x.copy(),self.s.copy()
        for group,p in zip(self.groups,self.packets):
            for sl in (slice(None,p.z),slice(p.z,None)):
                perm = np.argsort(rng.random((len(group),len(p.widths[sl]))),axis=1)
                x[group,sl] = np.take_along_axis(self.x[group,sl],perm[:,:,None],axis=1)
                s[group,sl] = np.take_along_axis(self.s[group,sl],perm,axis=1)
        group = self.groups[-1]
        x[group] = rng.normal(0,self.sigma,x[group].shape)
        s[group] = rng.integers(0,2,s[group].shape)
        density = len(group)*np.exp(gauss_log(x,self.sigma).sum(axis=1))
        for group,p in zip(self.groups,self.packets):
            d = len(group)*abs(p.canonical)**2
            for sl in (slice(None,p.z),slice(p.z,None)):
                mat = row_value(x[:,sl],s[:,sl],p.centers[sl],p.spin[sl],p.widths[sl])
                d = d*abs(np.linalg.det(mat))**2/factorial(mat.shape[-1])
            density += d
        return x,s,len(x)/density
