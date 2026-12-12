"""Score one resolution lane or collect both, using bccdd8e topology."""
import gzip
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
import cohere2 as c


def digest(a):
    return hashlib.sha256(a.tobytes()).hexdigest()


def read(path, count):
    book = np.loadtxt(path/"book")
    frames = np.memmap(path/"frames", dtype="d", mode="r").reshape(-1,count,5)
    assert np.isfinite(book).all() and np.isfinite(frames).all()
    return book, frames


def first(mask, rate):
    ids = np.flatnonzero(mask)
    return int(ids[0])/rate if ids.size else None


def geometry(a):
    d = c.cKDTree(a[:, :2], boxsize=c.L).query(c.GRID)[0]
    return d.max(), np.packbits(d>1+c.PAD), np.packbits(d>=1-c.PAD), list(c.holes(d,a))


def score(path, originals):
    box, nx, mode, u, shift = path.name.split("-")
    c.L, n = int(box), int(nx)
    c.M = c.L*8
    c.GRID = (np.indices((c.M,c.M)).reshape(2,-1).T+.5)*c.P
    rate = 48 if n==3*c.L else 72
    size = n*n*7//6
    base, frames = read(path/"zero", size)
    prefix = [geometry(a) for a in frames[:96*8]]
    before = (path/"zero"/"before").read_bytes()
    assert before==frames[96*8].tobytes()
    for branch in ("zero","-1","1"):
        folder = path/branch
        if not folder.exists():
            continue
        assert before==(folder/"before").read_bytes()
        if branch=="zero":
            book, suffix = base, frames[96*8:]
        else:
            tail, suffix = read(folder,size)
            book = np.vstack((base[:96*rate],tail))
            assert np.array_equal(suffix[0,:,:2],frames[96*8,:,:2])
            assert np.array_equal(suffix[0,:,3:],frames[96*8,:,3:])
        assert np.array_equal(book[:,0],np.arange(144*rate+1))
        assert len(suffix)==48*8+1
        total = book[:,1:5].sum(axis=1)
        energy = total[0]
        error = np.max(abs(total-energy-book[:,7]))/energy
        momentum = np.hypot(book[:,5]-book[0,5]-book[:,8],book[:,6]-book[0,6]).max()
        assert np.all(np.diff(book[:,4])>=0)
        event = book[96*rate]
        assert abs(event[1]-base[96*rate,1]-event[7])<1e-10
        rows = prefix+[geometry(a) for a in suffix]
        d = np.array([r[0] for r in rows])
        mask = np.array([r[1] for r in rows])
        possible = np.array([r[2] for r in rows])
        empty = np.unpackbits(mask,axis=1).sum(axis=1)*c.P**2
        tracks,prev,overlap = [],[],{}
        kick_ids = []
        for j,(_,_,_,holes) in enumerate(rows):
            cur = c.link(tracks,prev,holes,j/8)
            old = {i:p for p,i in prev}
            for p,i in cur:
                if i in old:
                    overlap.setdefault(i,[]).append(len(old[i]&p)/len(old[i]|p))
            if j==96*8:
                kick_ids = [i for _,i in cur]
            prev = cur
        last = max((i for _,i in prev),key=lambda i:len(tracks[i]),default=None)
        track = tracks[last] if last is not None else []
        start = track[0][0] if track else None
        iou = overlap.get(last,[])
        window = None
        passed = False
        if last in kick_ids:
            _,area,spin,radius,x,y = np.array(track[-385:]).T
            ratio = area.max()/area.min()
            change = area[-32:].mean()/area[:32].mean()-1
            passed = bool(ratio<=1.5 and abs(change)<=.15)
            window = dict(area=area.mean(),ratio=ratio,change=change,rmin=radius.min(),
                          spin=[spin.min(),spin.max()],minIoU=min(iou[-384:]))
        names = [f"{n}-{mode}-.46-{u}-{shift}-1-{end}" for end in (48,144)]
        hashes = {}
        if c.L==12 and branch=="zero":
            for name in names:
                if name in originals:
                    end = int(name.split("-")[-1])
                    hashes[name]=digest(frames[:end*8+1:4])==originals[name]
                    assert hashes[name], name
        hits = book[:,11]>0
        peak = book[book[:,9].argmax()]
        first_hit = book[hits][0] if hits.any() else None
        def point(r):
            return None if r is None else [r[0]/rate,r[9],int(r[10]),*r[13:15]]
        first_q = tracks[0][0][0] if tracks else None
        worst = book[96*rate:,1].max()/energy
        valid = bool(error<=.002 and momentum<=1e-8 and d[0]+c.PAD<1)
        out = dict(name=f"{path.name}/{branch}",rate=rate,hashes=hashes,
                   before=hashlib.sha256(before).hexdigest(),speed0=book[0,9],
                   firstC=point(first_hit),peak=point(peak),hitSteps=int(hits.sum()),
                   maxCount=int(book[:,11].max()),peakAfter96=book[96*rate:,9].max(),
                   pre=event[12],post=event[9],work=event[7],impulse=event[8],
                   initial=energy,error=error,momentum=momentum,books=valid,
                   lateK=worst,conversion=(book[:,1]+book[:,4]).max()/energy,
                   witness=first(empty>0,8),qualified=first_q,terminal=start,
                   segments=[[t[0][0],t[-1][0]] for t in tracks],
                   minIoU=min(iou,default=None),late=window,shape=passed,
                   lateEmpty=empty[-385:].mean(),maxEmpty=empty.max(),
                   latePossible=np.unpackbits(possible[-385:],axis=1).sum(axis=1).mean()*c.P**2,
                   lateFraction=empty[-385:].mean()/c.L**2,
                   trackAt96=kick_ids,terminalId=last,
                   frameHash=digest(suffix))
        if branch=="zero":
            control=out
        match = bool(window and control["late"] and
                     abs(window["area"]/control["late"]["area"]-1)<=.20)
        out["geometry"]=bool(valid and passed and match)
        print(out["name"],"V0",round(out["speed0"],4),"first",point(first_hit),
              "max",round(peak[9],4),"open",out["witness"],first_q,start,
              "late",window,"empty",out["lateEmpty"],"work",event[7],
              "geometry",out["geometry"],flush=True)
        (folder/"score.json").write_text(json.dumps(out,allow_nan=False))
        if branch=="zero" and c.L==12:
            np.savez_compressed(folder/"replay.npz",name=path.name,rate=rate,
                                witness=mask,possible=possible,dmax=d,
                                speed=book[:,9],argmax=book[:,10].astype("uint16"),
                                count=book[:,11].astype("uint16"),states=frames[::24],
                                tracks=json.dumps(tracks,allow_nan=False))


def collect():
    rows=[json.loads(p.read_text()) for p in sorted(Path().glob("*-*-*-*-*/*/score.json"))]
    assert len(rows)==11 and all(r["books"] for r in rows)
    for r in rows:
        folder = Path(r["name"])
        b = np.loadtxt(folder/"book")
        if folder.name!="zero":
            b = np.vstack((np.loadtxt(folder.parent/"zero"/"book")[:96*r["rate"]],b))
        r["speedAt"] = {key:b[round(r[key]*r["rate"]),9]
                        for key in ("witness","qualified","terminal") if r[key] is not None}
        r["lateMinSpeedMax"] = b[96*r["rate"]:,9].min()
        r["speedPass"] = r["firstC"] is None and r["pre"]<1
        r["settled"] = r["lateK"]<=.10
    candidates=[r for r in rows if r["name"].startswith("12-") and r["name"].endswith("/zero")
                and r["terminal"] is not None]
    def key(r):
        return r["geometry"], r["geometry"] and r["firstC"] is None, -r["terminal"], r["rate"]
    winner=max(candidates,key=key)
    print("replay",winner["name"])
    Path("memvoid_check_replay.npz").write_bytes((Path(winner["name"])/"replay.npz").read_bytes())
    Path("memvoid_check.json").write_text(json.dumps(rows,indent=2,allow_nan=False)+"\n")
    print("errors",max(r["error"] for r in rows),max(r["momentum"] for r in rows))
    for r in rows:
        print(r["name"],r["segments"],r["minIoU"],r["lateK"],r["conversion"],r["latePossible"],
              r["speedAt"],r["lateMinSpeedMax"])


if __name__=="__main__":
    if sys.argv[1]=="collect":
        collect()
    else:
        with gzip.open("memvoid.jsonl.gz") as f:
            originals = {r["name"]:r["sha256"] for r in map(json.loads,f)}
        for name in sys.argv[1:]:
            score(Path(name),originals)
