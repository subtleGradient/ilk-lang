"""Apply SRVOID gates to completed detector output. Run once per block."""
from pathlib import Path
import json
import numpy as np


def first(mask,rate):
    return int(np.flatnonzero(mask)[0])/rate if mask.any() else None


def load(file):
    r=json.loads(file.read_text())
    f=file.parent
    r["name"]=str(f)
    rate=r["rate"]
    b=np.loadtxt(f/"book")
    if f.name!="zero":
        b=np.vstack((np.loadtxt(f.parent/"zero"/"book")[:96*rate],b))
    assert len(b)==144*rate+1 and np.isfinite(b).all()
    speed=max(b[:,9].max(),b[:,12].max(),b[:,15].max())
    shear=b[:,16]
    valid=bool(r["books"] and speed<1 and (str(f).startswith("b/") or b[0,20]<0))
    rest="/zero" in str(f) and f.parent.name.split("-")[2]=="0"
    if rest:
        valid=valid and r["maxEmpty"]==0 and r["conversion"]<=.01
    r.update(pressure=b[0,20],maxSpeed=speed,maxDrift=b[:,15].max(),speedPass=bool(speed<1),
             initialT=shear[0],maxT=shear.max(),firstT=first(b[:,18]>0,rate),
             firstVs=first(b[:,17]>0,rate),centerCount=int(b[:,19].sum()),
             lateTfrac=float(b[96*rate:,18].mean()/(int(f.parent.name.split("-")[1])**2*7/6)),
             lateTmin=shear[96*rate:].min(),loss=b[-1,4],valid=valid,
             settled=bool(r["lateK"]<=.1),K0=b[0,1],Kend=b[-1,1])
    print(f,"p %.5g speed %.6g vt %.5g firstT %s Eerr %.4g loss %.4g lateK %.4g" %
          (r["pressure"],speed,r["maxT"],r["firstT"],r["error"],r["loss"],r["lateK"]),
          "terminal",r["terminal"],"shape",r["shape"],"valid",valid)
    return r


rows={str(p.parent):load(p) for p in sorted(Path().glob("**/score.json"))}


def match(r,base):
    return (r["valid"] and base["valid"] and r["shape"] and base["shape"]
            and abs(r["late"]["area"]/base["late"]["area"]-1)<=.2)


def primary(u,n):
    return rows[f"12-{n}-4-{u}-0/zero"]


def rank(u):
    pair=[primary(u,n) for n in (36,48)]
    ok=match(pair[1],pair[0]) and all(rows[f"12-{n}-0-0-0/zero"]["valid"] for n in (36,48))
    duration=min(144-r["terminal"] if r["terminal"] is not None else 0 for r in pair)
    return bool(ok),0 if ok else duration,float(u)


u=max([".30",".20"],key=rank)
print("selection",u,rank(u))
if len(rows)>6:
    controls=[]
    for n in (36,48):
        for suffix in ("0/-1","0/1","1/zero"):
            trial=rows[f"12-{n}-4-{u}-{suffix}"]
            if suffix.startswith("0/"):
                assert trial["before"]==primary(u,n)["before"]
                assert trial["trackAt96"]==primary(u,n)["trackAt96"]
            controls.append(match(trial,primary(u,n)))
    assert len(rows)==(15 if rank(u)[0] else 13)
    print("shift and signed challenges",controls)
    print("max energy/momentum",max(r["error"] for r in rows.values()),
          max(r["momentum"] for r in rows.values()))
    Path("srvoid.json").write_text(json.dumps(list(rows.values()),indent=2,allow_nan=False)+"\n")
    path=Path(primary(u,48)["name"])
    with np.load(path/"replay.npz") as data:
        book=np.loadtxt(path/"book")
        np.savez_compressed("srvoid_replay.npz",**data,drift=book[:-1,15],
                            tangent=book[:,16],above_vs=book[:,17].astype("uint16"),
                            tangent_above_vs=book[:,18].astype("uint16"))
