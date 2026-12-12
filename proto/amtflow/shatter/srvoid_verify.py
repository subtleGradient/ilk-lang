"""Independent checks from emitted velocities, not the solver's q arrays."""
from pathlib import Path
import json
import numpy as np

rows=json.loads(Path("srvoid.json").read_text())
for r in rows:
    folder=Path(r["name"])
    box,n,mode,u,shift=folder.parent.name.split("-")
    box,n=int(box),int(n)
    size=n*n*7//6
    rho=np.exp(-.5) if r["name"].startswith("b/") else .46
    m=rho*box*box/size
    frames=np.memmap(folder/"frames",mode="r",dtype="d").reshape(-1,size,5)
    book=np.loadtxt(folder/"book")[::r["rate"]//8]
    assert len(frames)==len(book)
    if folder.name=="zero":
        # Compare the prescribed radial velocity rather than momentum.
        x=frames[0,:,:2]-box/2
        if int(shift):
            x-=[.093,.171]
        s=(x*x).sum(axis=1)/16
        inside=s<1
        expected=np.zeros_like(x)
        t=1-s[inside]
        expected[inside]=x[inside]*(float(u)*np.exp(-s[inside]/t)/(2*t*t))[:,None]
        assert np.max(abs(frames[0,:,2:4]-expected))<1e-13
    for j in range(0,len(frames),32):
        v=frames[j:j+32,:,2:4]
        v2=(v*v).sum(axis=2)
        assert (v2<1).all()
        gamma=1/np.sqrt(1-v2)
        block=book[j:j+32]
        assert np.max(abs(np.sqrt(v2.max(axis=1))-block[:,9]))<1e-14
        assert np.max(abs(m*(gamma-1).sum(axis=1)-block[:,1]))<1e-10
        assert np.max(abs(m*(gamma[:,:,None]*v).sum(axis=1)-block[:,5:7]))<1e-10
print("Matched initial velocity fields; all emitted frames reproduce K, canonical momentum and peak speed.")
