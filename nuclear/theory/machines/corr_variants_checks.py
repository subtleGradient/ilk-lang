"""Independent algebra, radial and bare-state checks for the correlated-state estimators."""
import json
from pathlib import Path
import socket
import sys
import time

import numpy as np
from scipy.special import ndtri
from scipy.stats import qmc

from corr_variants import Radials, TRIPLET, tensor
from corr_variants_dev import LightState, unit_vectors
from m05final_common import peak_rss_mib


def main():
    start = time.monotonic()
    bank = Radials()
    # A degree-four-exact sphere quadrature suffices for both tensor tests.
    z, w = np.polynomial.legendre.leggauss(5)
    u, az = np.meshgrid((z+1)/2,np.arange(10)/10)
    t = tensor(unit_vectors(np.stack([u.ravel(),az.ravel()],axis=1)))
    weights = np.tile(w/20,10)
    np.testing.assert_allclose(weights @ t.reshape(-1,16),0,atol=1e-14)
    np.testing.assert_allclose((weights @ (t@t).reshape(-1,16)).reshape(4,4),TRIPLET,atol=1e-14)
    np.testing.assert_allclose(t@t,TRIPLET-t/np.sqrt(2),atol=1e-14)
    grid, s, d = bank.tables["VC_pn_ev"][0]
    wound = np.sum(np.exp(-grid**2/(2*bank.eng.b_core**2))*grid**2*(s*s+d*d-1))*(grid[1]-grid[0])
    assert abs(wound)<1e-4
    out = {"vacuum_triplet_wound_fm3":wound,"signed_d_min":d.min(),"signed_d_max":d.max(),
           "vacuum_triplet_healing_fm":bank.eng.d0_3s1,"identity":{}}
    for name in ("3H","3He","4He"):
        state = LightState(name,bank)
        values = []
        for i in range(32):
            u = qmc.Sobol(3*state.a,scramble=True,seed=26000+i).random_base2(11)
            coords = 1.12*ndtri(u).reshape(-1,state.a,3)
            inv = (np.sqrt(2*np.pi)*1.12)**(3*state.a)*np.exp(np.sum(coords**2,axis=(1,2))/(2*1.12**2))
            prob = inv*abs(state.scalar(coords,range(len(state.cfgs))))**2
            values.append(np.r_[prob.mean(),prob@state.charge(coords)/len(coords)])
        mean = np.mean(values,axis=0)
        diff = mean[1:]/mean[0]-state.free
        se = np.std(np.array(values)[:,1:]-np.array(values)[:,:1]*state.free,axis=0,ddof=1)/(np.sqrt(32)*mean[0])
        max_dev = abs(diff).max()
        assert np.all(abs(diff)<5*se+1e-7), (name,max_dev)
        out["identity"][name] = {"norm":mean[0],"max_F_replay_error":max_dev,
                                 "bare_spin_mu":state.base_spin**2 @ state.spin_mu}
    out.update(wall_s=time.monotonic()-start,peak_rss_MiB=peak_rss_mib(),host=socket.gethostname())
    Path(sys.argv[1]).write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")


if __name__=="__main__":
    main()
