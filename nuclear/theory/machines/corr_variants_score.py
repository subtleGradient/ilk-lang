"""Score only committed validation receipts against the frozen public references."""
import csv
import hashlib
import json
from pathlib import Path
import socket
import time

import numpy as np

from corr_variants_dev import RESULTS, read
from m05final_common import ROOT, peak_rss_mib


def se_mean(x):
    return np.std(x,axis=0,ddof=1)/np.sqrt(len(x))


def jackknife(x):
    return np.std(x,axis=0,ddof=0)*np.sqrt(len(x)-1)


def data():
    base = Path(ROOT)/"nuclear/cards/data"
    path = base/"reference/c12-ff-lovato-fig1.csv"
    assert hashlib.sha256(path.read_bytes()).hexdigest()=="5a6dbcd98d6a84e019a92e1c23bdfebbd89afdd0f531860c7d8385362e030e56"
    with path.open() as f:
        inputs = list(csv.DictReader(f))
    refs = {}
    for key,a,b in (("Sick-compilation",1.8151,1.8723),("AV18-IL7-GFMC-1b",1.8,1.9),
                    ("AV18-IL7-GFMC-1b+2b",1.75,2.0)):
        def point(q):
            sel = [r for r in inputs if r["series"]==key and float(r["q_fm_inverse"])==q]
            return tuple(np.mean([float(r[k]) for r in sel]) for k in ("abs_F","error_abs_F"))
        l,dl = point(a)
        r,dr = point(b)
        def zero(x,y):
            return a+(b-a)*x/(x+y)
        refs[key] = {"zero":zero(l,r),"q_bracket":[a,b],
                     "endpoint_error_envelope":[zero(l-dl,r+dr),zero(l+dl,r-dr)]}
    with (base/"ensdf/moments.csv").open() as f:
        rows = [r for r in csv.DictReader(f) if r["card_id"]=="nuc-3-3"]
    moments = {}
    for r in rows:
        k = r["property"]
        scale = 100. if k=="quadrupole_moment" else 1.
        moments[k] = {"value":scale*float(r["value"]),"error":scale*float(r["unc"])}
    return refs,moments


def root(grid,f):
    cross = np.flatnonzero((f[:-1]>0)&(f[1:]<=0))
    if not len(cross):
        return None,None
    k = cross[0]
    return float(grid[k]+(grid[k+1]-grid[k])*f[k]/(f[k]-f[k+1])),int(k)


def extract(d):
    is_c = d["state"]=="12C"
    ref0,ref = d["reference_norm"]
    common = []
    if abs(ref0-ref)>0.02*ref:
        common.append("bare angular norm not converged")
    ident = np.array(d["variants"]["identity"]["real"])[:,0]
    if abs(ident.mean()-ref)>max(0.02*ref,2.365*se_mean(ident)):
        common.append("bare norm replay outside tolerance")
    if ident.mean()<=5*se_mean(ident):
        common.append("bare norm unresolved")
    out = {}
    for label,b in d["variants"].items():
        b = np.array(b["real"])
        mean = b.mean(axis=0)
        loo = (b.sum(axis=0)-b)/(len(b)-1)
        reason = common.copy()
        if mean[0]<=5*se_mean(b[:,0]):
            reason.append("model norm unresolved")
        obj = {"norm":mean[0],"norm_se":se_mean(b[:,0]),"issues":reason,"rows":{}}
        out[label] = obj
        if mean[0]<=0 or (loo[:,0]<=0).any():
            reason.append("nonpositive central or leave-one-out norm")
            continue
        val,vals = mean[1:]/mean[0],loo[:,1:]/loo[:,:1]
        if not is_c:
            for k,x,e in zip(("Q","mu"),val,jackknife(vals)):
                obj["rows"][k] = {"estimate":x,"se":e}
            continue
        grid = d["q_fm_inverse"]
        z,k = root(grid,val)
        roots = [root(grid,x)[0] for x in vals]
        if z is None or None in roots:
            reason.append("missing central or leave-one-out first zero")
            continue
        e = jackknife(vals)
        # First subsequent trough of signed F is the next lobe maximum.
        trough = next((j for j in range(k+1,len(val)-1) if val[j]<=min(val[j-1],val[j+1])),len(val)-1)
        if not ((val[:k+1]-2.365*e[:k+1]>0).any() and
                (val[k+1:trough+1]+2.365*e[k+1:trough+1]<0).any()):
            reason.append("opposite sides of first node not resolved")
        if np.max(abs(np.array(roots)-z))>0.10:
            reason.append("leave-one-out node unstable")
        obj["rows"]["zero"] = {"estimate":z,"se":jackknife(roots),"leave_one_out":roots}
    return out


def main(prefix="corr-variants"):
    start = time.monotonic()
    refs,moments = data()
    truths = {"Q":moments["quadrupole_moment"]["value"],"mu":moments["magnetic_moment"]["value"],
              "zero":refs["Sick-compilation"]["zero"]}
    controls = {"Q":{"SA-NCSM":-.08,"NCSM":-.064,"VMC":-.33,"GFMC":-.20},
                "mu":{"GFMC IA":.817,"GFMC SNPA":.807,"GFMC chiral":.837,
                      "SA-NCSM":.839,"NCSM":.838,"VMC":.828},
                "zero":{k:r["zero"] for k,r in refs.items() if k!="Sick-compilation"}}
    out = {"reference_zeros":refs,"reference_moments":moments,"comparators":controls,"states":{}}
    for n in ("6Li","12C"):
        scores = extract(read(prefix+"-"+n))
        for label,s in scores.items():
            s["pass"] = bool(s["rows"]) and not s["issues"]
            for k,r in s["rows"].items():
                target = truths[k]
                err = abs(r["estimate"]-target)
                limit = min(abs(x-target) for x in controls[k].values())
                ident = scores["identity"]["rows"].get(k)
                if ident is not None:
                    limit = min(limit,abs(ident["estimate"]-target))
                upper = err+2.365*r["se"]
                passed = not s["issues"] and ident is not None and not scores["identity"]["issues"] and upper<limit
                if k=="zero":
                    a,b = refs["Sick-compilation"]["q_bracket"]
                    passed &= a<r["estimate"]-2.365*r["se"] and r["estimate"]+2.365*r["se"]<b
                    # A win narrower than either shoulder-derived resolution
                    # is a tie. Do not imply a sub-mesh precision comparison.
                    passed &= limit-upper>=(b-a)/2
                if k=="Q":
                    passed &= limit-upper>=.005
                r.update(abs_residual=err,upper_error=upper,closest_error_including_identity=limit,
                         passed=bool(passed))
                s["pass"] &= bool(passed)
        out["states"][n] = scores
    out["primary_pass"] = all(s["V-local"]["pass"] for s in out["states"].values())
    out.update(host=socket.gethostname(),wall_s=time.monotonic()-start,peak_rss_MiB=peak_rss_mib())
    (RESULTS/(prefix+"-score.json")).write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")


if __name__=="__main__":
    main()
