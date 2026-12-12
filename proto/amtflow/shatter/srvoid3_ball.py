"""Post-screen geometry audit, separate from the frozen detector.

Determine if an empty unit ball fits anywhere, even in an over-wide
component. Also find full occupied slabs across all three periodic axes.
"""
import json
from itertools import product
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree
from srvoid3_score import distances, flood, pad, xyz

masks={}


def certificate(pos,frame,key):
    d=distances(pos)
    seed=d.argmax()
    p=xyz([seed])[0]
    # Verify against all parcels without the raster/tree.
    delta=pos-p
    delta-=12*np.rint(delta/12)
    nearest=np.linalg.norm(delta,axis=1).min()
    assert abs(nearest-frame["d"])<1e-13
    possible=(d>=1-pad).reshape(96,96,96)
    masks[key+"_possible"]=np.packbits(possible)
    masks[key+"_witness"]=np.packbits(d>1+pad)
    cuts=[]
    for i in range(3):
        clear=np.flatnonzero(~possible.any(axis=tuple(j for j in range(3) if j!=i)))
        cuts.append(int(clear[0]) if len(clear) else None)
    inner,span=flood(d>1+pad,0)
    label=inner[seed]
    assert label
    part=np.flatnonzero(inner==label)
    result=dict(center=p.tolist(),radius=nearest-1,cuts=cuts,
                originDistance=np.linalg.norm(pos-6,axis=1).min(),
                witnessVolume=len(part)/512,outerWinding=frame["outerSpan"][0],
                width=None)
    if all(c is not None for c in cuts):
        result["width"]=((np.ptp((xyz(part)-(np.array(cuts)+.5)/8)%12,axis=0))+.125).tolist()
    return result


def refine(pos,upper):
    if upper<2:
        return False
    d=distances(pos)
    if d.max()>=2:
        return True
    # A child center is ±1/4 of the parent pitch away on each axis.
    # Never discard a cube whose nearest-distance upper bound reaches 2.
    todo=xyz(np.flatnonzero(d+pad>=2))
    offsets=np.array(list(product([-.25,.25],repeat=3)))
    tree=cKDTree(pos,boxsize=12)
    for depth in range(10):
        if not len(todo):
            return False
        if len(todo)>100000:
            return None
        test=(todo[:,None,:]+offsets/(8*2**depth)).reshape(-1,3)
        child=tree.query(test)[0]
        if child.max()>=2:
            return True
        todo=test[child+pad/2**(depth+1)>=2]
    return None if len(todo) else False


rows={}
for case,end in [("16-32-1",48),("16-64-1",24),("20-32-1",48)]:
    root=Path(case)
    series=json.loads((root/f"score{end}.json").read_text())["series"]
    frames=np.memmap(root/"frames",dtype="d",mode="r").reshape(len(series),-1,3)
    results=[refine(p,r["d"]+pad) for p,r in zip(frames,series)]
    peak=max(range(len(series)),key=lambda j:series[j]["d"])
    rows[case]=dict(unitBall=results,peakTime=peak/2,
                    peak=certificate(frames[peak],series[peak],case+"_peak"),
                    final=certificate(frames[-1],series[-1],case+"_final"))
    print(case,"true/false/unknown",results.count(True),results.count(False),results.count(None),
          peak/2,rows[case]["peak"],rows[case]["final"])
Path("srvoid3_ball.json").write_text(json.dumps(rows,indent=2)+"\n")
np.savez_compressed("srvoid3_masks.npz",**masks)
