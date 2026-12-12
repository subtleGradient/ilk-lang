"""Assemble compact trajectory records and evaluate cross-run gates."""
import gzip
import json
from pathlib import Path
import numpy as np
from memvoid_score import rank


def compare(rows, duration, mode, density):
    group = [r for r in rows if r["end"] == duration and
             (r["rho"]==density or (r["rho"]>=.6 and r["mode"]==mode))]
    if not group:
        return
    cases = [r for r in group if r["mode"] in (3,4) and r["rho"]<.6 and r["memory"]]
    rest = [r for r in group if r["mode"]==0]
    assert len(cases)==3 and len(rest)==2
    areas = [r["area"] for r in cases]
    good = (all(r["books"] for r in group) and not any(r["restFail"] for r in rest)
            and all(r["initial"][-1]<0 and r["lateK"]<=.1 for r in cases)
            and min(areas)>0 and max(areas)<=2*min(areas))
    print(duration, mode, "areas", areas, "persistent", good)


rows = []
with gzip.GzipFile("memvoid.jsonl.gz", "wb", mtime=0) as out:
    for path in sorted(Path().glob("*-*/result.json")):
        r = json.loads(path.read_text())
        n, mode, rho, u, shift, memory, end = r["name"].split("-")
        r.update(mode=int(mode), rho=float(rho), memory=int(memory), end=int(end))
        if r["end"]==144:
            book = np.loadtxt(path.parent/"book")
            # Six consecutive 24-unit bins (right endpoints). Distinguish
            # slow loss from stationary wall geometry without fitting a decay.
            r["kinetic_means"] = book[1:,1].reshape(6,48).mean(axis=1).tolist()
            r["loss_increments"] = np.diff(book[::48,4]).tolist()
            for window in r["windows"]:
                track = np.array(r["tracks"][window["id"]])
                xy = np.unwrap(track[-97:,4:6], axis=0, period=12)
                window.update(start=track[0,0], peak_span=np.ptp(xy, axis=0).tolist())
        rows.append(r)
        out.write((json.dumps(r, separators=(",", ":"))+"\n").encode())
        if r["end"]>48 or float(u) in (.12,.20,.30):
            print(r["name"], "p %.4g peak %.4g end %.4g long %g area %.4g lateK %.5g loss %.4g dE %.4g" %
                  (r["initial"][-1],r["dmax"],r["dend"],r["longest"],r["area"],
                   r["lateK"],r["final"][4],r["dE"]), r["books"], r["restFail"])
low = [r for r in rows if r["end"]==48 and r["longest"]>=16
       and float(r["name"].split("-")[3]) in (.12,.20,.30)]
if low:
    print("Low winner", max(low, key=lambda r:(bool(r["area"]), -r["lateK"], *rank(r)[1:]))["name"])
print(len(rows), "max errors", max(r["dE"] for r in rows),max(r["dP"] for r in rows))
compare(rows,144,4,.46)
compare(rows,144,3,.50)


def snapshots(nx, mode, rho, shift, memory):
    path = Path(f"{nx}-{mode}-{rho}-.55-{shift}-{memory}-144")
    with (path/"frames").open("rb") as f:
        f.seek(-nx*nx*7//6*40,2)
        return np.fromfile(f, np.float64).reshape(-1,5)


np.savez_compressed("memvoid_final.npz", **{
    f"{label}{i}": snapshots(nx, mode, rho, shift, memory)
    for mode, rho, label in [(4,".46","radial"),(3,".50","pair")]
    for i,(nx,shift,memory) in enumerate([(36,0,1),(36,1,1),(48,0,1),(36,0,0)])
})
