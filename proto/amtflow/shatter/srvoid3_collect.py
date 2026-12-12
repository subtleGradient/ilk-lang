"""Compress the per-frame screen records and print a cross-grid comparison."""
import gzip
import json
from pathlib import Path
import numpy as np


rows=[]
for path in sorted(Path().glob("*-*-*/book")):
    end=(len(np.loadtxt(path))-1)//int(path.parent.name.split("-")[1])
    r=json.loads((path.parent/f"score{end}.json").read_text())
    assert end==r["end"]
    rows.append(r)
    frames=r["series"]
    best=max(frames,key=lambda a:a["bestD"])
    print(r["name"],"end",end,"initial",r["initial"],"final",r["final"])
    print("peaks",*(r[k] for k in ["maxSpeed","maxVz","maxT","minR","maxR","minS",
                                    "maxS","dE","dP","conversion","lateK"]))
    print("ball",frames.index(best)/2,best)
    for t in sorted({24,end}):
        block=frames[:2*t+1]
        print("through",t,"possible/witness winding, witness broad, any enclosed",
              sum(a["outerSpan"][0]>0 for a in block),
              sum(a["witnessSpan"][0]>0 for a in block),
              sum(a["witnessSpan"][1]>0 for a in block),
              sum(a["enclosed"]>0 for a in block),
              "final",block[-1])
    print("track segments",[(a[0][0],a[-1][0]) for a in r["tracks"]])
assert len(rows)==5
with gzip.GzipFile("srvoid3.json.gz","wb",mtime=0) as f:
    f.write(json.dumps(rows,allow_nan=False,separators=(",",":")).encode())
