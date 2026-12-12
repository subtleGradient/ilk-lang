"""Score half-unit frames; original bccdd8e holes and link tests."""
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
import cohere2 as c

c.L, c.M = 12, 96
c.GRID = (np.indices((c.M, c.M)).reshape(2, -1).T+.5)*c.P


def score(path):
    n, mode, rho, speed, shift, memory, end = path.name.split("-")
    n, end = int(n), int(end)
    size = n*n*7//6
    book = np.loadtxt(path/"book")
    t, k, e, mem, loss, px, py, pressure = book.T
    assert np.isfinite(book).all() and np.array_equal(t, np.arange(2*end+1)/2)
    total = k+e+mem+loss
    assert total[0] > 0 and (np.diff(loss)>=0).all()
    drift = np.max(abs(total/total[0]-1))
    dp = np.hypot(px-px[0], py-py[0]).max()
    tracks, prev, maxima = [], [], []
    sha = hashlib.sha256()
    with (path/"frames").open("rb") as f:
        for time in t:
            raw = f.read(size*40)
            sha.update(raw)
            a = np.frombuffer(raw, np.float64).reshape(size, 5)
            assert np.isfinite(a).all()
            d = c.cKDTree(a[:, :2], boxsize=c.L).query(c.GRID)[0]
            maxima.append(d.max())
            prev = c.link(tracks, prev, list(c.holes(d, a)), time)
        assert not f.read(1)
    d = np.array(maxima)
    length = 33 if end==48 else 97
    windows = []
    for i, track in enumerate(tracks):
        if len(track)<length or track[-1][0]!=end:
            continue
        _, area, spin, radius, x, y = np.array(track[-length:]).T
        ratio = area.max()/area.min()
        change = area[-8:].mean()/area[:8].mean()-1
        windows.append(dict(id=i, mean=area.mean(), ratio=ratio, change=change,
                            spin=[spin.min(), spin.max()], rmin=radius.min(),
                            passed=bool(ratio<=1.5 and abs(change)<=.15)))
    peak_k = k[-length:].max()/total[0]
    area = max((w["mean"] for w in windows if w["passed"]), default=0)
    books = bool(drift<=.002 and dp<=1e-8 and d[0]+c.PAD<1)
    rest = (k+loss).max()/total[0]
    witness = int(sum(d>1+c.PAD))
    longest = max(((len(track)-1)/2 for track in tracks), default=0)
    row = dict(name=path.name, initial=book[0].tolist(), final=book[-1].tolist(),
               dE=drift, dP=dp, books=books, d0=d[0], dmax=d.max(), dend=d[-1],
               dlate_min=d[-length:].min(), witness=witness, tpeak=t[d.argmax()],
               longest=longest, windows=windows, area=area, lateK=peak_k,
               conversion=rest, restFail=bool(mode=="0" and (witness or rest>.01)),
               sha256=sha.hexdigest(), tracks=tracks)
    (path/"result.json").write_text(json.dumps(row, allow_nan=False))
    print(path, "p %.4g d %.4g end %.4g long %g area %.4g lateK %.4g conversion %.4g dE %.4g" %
          (pressure[0],d.max(),d[-1],longest,area,peak_k,rest,drift),books,flush=True)
    return row


def rank(row):
    _, _, rho, u, *_ = row["name"].split("-")
    return bool(row["area"]), row["longest"], row["dmax"], -float(u), -float(rho)


if __name__ == "__main__":
    rows = [score(Path(p)) for p in sys.argv[1:]]
    screens = [r for r in rows if r["name"].endswith("-48") and r["name"].split("-")[1]!="0"]
    if screens:
        print("Selected", max(screens, key=rank)["name"])
