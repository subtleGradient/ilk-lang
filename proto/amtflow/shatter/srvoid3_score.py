"""Periodic all-volume detector and SRVOID3 branch summary."""
import ctypes as ct
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from scipy.spatial import cKDTree

lib=ct.CDLL("./near.so")
ptr=ct.c_void_p
lib.near3.argtypes=[ct.c_int,ptr,ptr]
lib.near3.restype=None
lib.flood.argtypes=[ptr,ptr,ct.c_int,ptr]
M=96
pad=np.sqrt(3)/16
voxel=1/512


def xyz(ids):
    return (np.column_stack(np.unravel_index(ids,(M,)*3))+.5)/8


def distances(pos):
    d=np.empty(M**3)
    lib.near3(len(pos),pos.ctypes.data,d.ctypes.data)
    ids=np.flatnonzero(d>=.25)
    np.sqrt(d,out=d)
    if len(ids):
        tree=cKDTree(pos,boxsize=12)
        for j in range(0,len(ids),32768):
            subset=ids[j:j+32768]
            d[subset]=tree.query(xyz(subset))[0]
    return d


def flood(mask,corners):
    assert mask.dtype==np.bool_ and mask.flags.c_contiguous
    labels=np.zeros(mask.size,dtype=np.int32)
    extent=np.zeros(2,dtype=np.int32)
    lib.flood(mask.ctypes.data,labels.ctypes.data,corners,extent.ctypes.data)
    return labels,extent.tolist()


def holes(d):
    witness=d>1+pad
    possible=d>=1-pad
    info=dict(d=d.max(),possible=int(possible.sum()),witness=int(witness.sum()),
              excluded=0,enclosed=0,bestD=0.,bestVol=0.,outerSpan=[0,0],
              witnessSpan=[0,0],center=None,ballComponent=0.)
    if not info["witness"]:
        return info,[]
    outer,info["outerSpan"]=flood(possible,1)
    valid=witness & (outer>0)
    info["excluded"]=int(witness.sum()-valid.sum())
    inner,info["witnessSpan"]=flood(witness,0)
    if not valid.any():
        return info,[]
    # A face-connected witness cannot straddle two possible components.
    ids=np.flatnonzero(valid)
    assert np.all(inner[ids]>0)
    ids=ids[np.argsort(inner[ids],kind="stable")]
    parts=np.split(ids,np.flatnonzero(np.diff(inner[ids]))+1)
    info["enclosed"]=len(parts)
    out=[]
    for part in parts:
        peak=part[d[part].argmax()]
        vol=len(part)*voxel
        if d[peak]>info["bestD"]:
            info.update(bestD=d[peak],center=xyz([peak])[0].tolist(),ballComponent=vol)
        info["bestVol"]=max(info["bestVol"],vol)
        if d[peak]>=2 and vol>=4*np.pi/3:
            out.append((set(part.tolist()),[vol,d[peak]-1,*xyz([peak])[0]]))
    return info,out


def link(tracks,prev,events,t):
    links=[[i for q,i in prev if p&q] for p,_ in events]
    cur=[]
    for (p,event),matches in zip(events,links):
        if len(matches)==1 and sum(matches[0] in g for g in links)==1:
            idx=matches[0]
        else:
            idx=len(tracks)
            tracks.append([])
        tracks[idx].append([t,*event])
        cur.append((p,idx))
    return cur


def check():
    # Ball straddling three seams. A possible-only escape invalidates it.
    d=np.zeros((M,)*3)
    v=np.minimum(np.arange(M)+.5,M-np.arange(M)-.5)/8
    d[:]=2.5-np.sqrt(v[:,None,None]**2+v[None,:,None]**2+v[None,None,:]**2)
    assert len(holes(d.ravel())[1])==1
    for k in range(M):
        d[k,k,k]=max(d[k,k,k],.99)
    info,events=holes(d.ravel())
    assert not events and info["outerSpan"][0] and not info["witnessSpan"][0]
    d[:,0,0]=1.3
    assert holes(d.ravel())[0]["witnessSpan"][0]
    pos=np.random.default_rng(1).uniform(0,12,(16000,3))
    ids=np.arange(0,M**3,17)
    err=np.max(abs(distances(pos)[ids]-cKDTree(pos,boxsize=12).query(xyz(ids))[0]))
    assert err<1e-13
    print("Seam ball, diagonal possible escape and nearest-distance test passed",err)


def score(path):
    cells,rate,excite=map(int,path.name.split("-"))
    n=4*cells**3
    b=np.loadtxt(path/"book")
    assert np.isfinite(b).all() and np.array_equal(b[:,0],np.arange(len(b)))
    end=int(b[-1,0]/rate)
    frames=np.memmap(path/"frames",dtype="d",mode="r").reshape(-1,n,3)
    assert len(frames)==2*end+1
    energy=b[:,1:5].sum(axis=1)
    err=np.max(abs(energy/energy[0]-1))
    dp=np.linalg.norm(b[:,5:8]-b[0,5:8],axis=1).max()
    peak=max(b[:,9].max(),b[:-1,10].max())
    convert=(b[:,1]+b[:,4]).max()/energy[0]
    assert (np.diff(b[:,4])>=0).all()
    tracks,prev,series=[],[],[]
    sha=hashlib.sha256()
    for j,pos in enumerate(frames):
        sha.update(pos)
        d=distances(pos)
        info,events=holes(d)
        if info["center"] is not None:
            offset=pos-info["center"]
            offset-=12*np.rint(offset/12)
            assert abs(np.linalg.norm(offset,axis=1).min()-info["bestD"])<1e-13
        series.append(info)
        prev=link(tracks,prev,events,j/2)
    assert series[0]["possible"]==0
    late=[]
    for i,t in enumerate(tracks):
        if t[-1][0]==end and len(t)>=33:
            v=np.array(t[-33:])[:,1]
            drift=v[-8:].mean()/v[:8].mean()-1
            late.append(dict(id=i,mean=v.mean(),ratio=v.max()/v.min(),drift=drift,
                             passed=bool(v.max()<=1.5*v.min() and abs(drift)<=.15)))
    def over(k):
        return max(r[k] for r in series)
    first=next((j/2 for j,r in enumerate(series) if r["witness"]),None)
    valid=bool(err<=.002 and dp<=1e-8 and peak<1 and b[0,8]<0)
    restFail=bool(not excite and (first is not None or convert>.01))
    info=dict(name=path.name,end=end,n=n,sha256=sha.hexdigest(),initial=b[0].tolist(),
              final=b[-1].tolist(),maxSpeed=peak,maxVz=b[:,12].max(),maxT=b[:,11].max(),
              minR=b[:,13].min(),maxR=b[:,15].max(),minS=b[:,16].min(),maxS=b[:,18].max(),
              dE=err,dP=dp,lateK=b[-16*rate-1:,1].max()/energy[0],conversion=convert,
              valid=valid,restFail=restFail,first=first,maxD=over("d"),upper=over("d")+pad,
              maxEnclosedD=over("bestD"),maxVol=over("bestVol"),
              witnessFrames=sum(r["witness"]>0 for r in series),
              excludedFrames=sum(r["excluded"]>0 for r in series),late=late,tracks=tracks,
              longest=max((t[-1][0]-t[0][0] for t in tracks),default=0),series=series)
    (path/f"score{end}.json").write_text(json.dumps(info,allow_nan=False))
    print(path,end,{k:info[k] for k in ("first","maxD","maxEnclosedD","maxVol","excludedFrames",
          "longest","late","lateK","valid","restFail","dE","maxSpeed")}, "final",series[-1],flush=True)


for name in sys.argv[1:]:
    if name=="check":
        check()
    else:
        score(Path(name))
