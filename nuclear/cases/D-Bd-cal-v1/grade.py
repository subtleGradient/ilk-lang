"""Post-freeze ONLY. The sole consumer of EBd."""
import argparse
from fractions import Fraction as Q
import json
import math
from pathlib import Path
import sys
import tomllib

from evidence import HOSTS, fallback, local, receipt, records, sealed
from sources import REFS, REF_SHA, ROOT, require, sha

sys.path.insert(0,str(ROOT/"nuclear/policy"))
from score import accuracy


def compare(pred, ref, margin):
    # Policy accepts exact decimal strings or integers. Scale all arguments,
    # including epsilon=1 keV, to a common integer denominator.
    common = math.lcm(pred.denominator,ref.denominator,margin.denominator)
    return accuracy(int(pred*common),int(ref*common),int(margin*common),common,
                    prereg="intact",replay="verified")["status"]


def mass_evidence(out):
    from mass import inputs, closure
    expected = closure(inputs(out.parent))
    trials = records(out,"mass")
    require([x["trial"] for x in trials]==["cold","warm1","warm2","warm3"] and
            all(all(t[k]==v for k,v in expected.items()) for t in trials),
            "broken mass arithmetic, dimension or repeat record")
    return Q(expected["B_keV"]), Q(expected["margin_without_reference_keV"])


def evaluate(batch, method):
    sealed(batch,method)
    trigger = fallback(batch) if method=="M" else None
    attempts = {}
    verified = {}
    for host in HOSTS:
        try:
            out, report = receipt(batch,host,method)
        except FileNotFoundError as e:
            attempts[host] = dict(complete=False,gaps=[str(e)])
            continue
        attempts[host] = dict(attempt=out.name,complete=report["complete"],gaps=report["gaps"])
        require(report["identity_ok"], "missing verified runtime identity: "+host+"; "+"; ".join(report["gaps"]))
        if method=="M":
            require(report["fallback"]==trigger, "mass fallback evidence mismatch")
            require(report["complete"], "incomplete mass attempt")
            b, margin = mass_evidence(out)
            verified[host] = (b,margin)
        else:
            trials = records(out,"forward")
            if trials:
                attempts[host].update(E_hex=trials[0]["E_hex"], matrix_sha256=trials[0]["matrix_sha256"])
                require(len({(t["E_hex"],t["matrix_sha256"]) for t in trials})==1,
                        "repeat matrix/energy mismatch")
            if method=="C":
                attempts[host]["grid_changes_keV"] = report.get("changes_keV")
            info = local(out)
            if info:
                attempts[host]["local_sign"] = info["sign"]
                attempts[host]["independent_energy_ok"] = info["independent"]
                if info["independent"]:
                    verified[host] = info
    def result(status,reason):
        return dict(status=status,reason=reason,attempts=attempts)
    if len(verified)!=2:
        return result("unresolved","missing local enclosure/independent solver on one or both hosts")
    if method!="M":
        if abs(verified["cake"]["E"]-verified["tosh"]["E"])>Q(5,10**8):
            return result("unresolved","cross-host E difference exceeds 0.05 eV")
        signs = {x["sign"] for x in verified.values()}
        if signs=={"no-bound-state"}:
            return result("not-applicable","certified nonbinding on both hosts")
        if signs!={"bound"}:
            return result("unresolved","binding sign unresolved or inconsistent")
        if method=="C" and any(a["grid_changes_keV"] is None for a in attempts.values()):
            return result("unresolved","incomplete frozen grid diagnostics")
        verified = {h:(-x["E"]*1000,(x["ba"]+x["bs"])*1000) for h,x in verified.items()}
    if abs(verified["cake"][0]-verified["tosh"][0])>Q(5,10**5):
        return result("unresolved","cross-host difference exceeds 0.05 eV")

    raw = REFS.read_bytes()
    require(sha(raw)==REF_SHA, "reference edition mismatch")
    rec = tomllib.loads(raw.decode())["ref"]["codata22"]["EBd"]
    require(rec["unit"]=="keV","reference unit mismatch")
    ref = Q(rec["value"].replace(" ",""))
    u = Q(rec["uncertainty"].replace(" ",""))
    labels = set()
    for host,(b,model_margin) in verified.items():
        margin = model_margin+2*u
        label = compare(b,ref,margin)
        labels.add(label)
        attempts[host].update(B_keV=str(b),d_keV=str(b-ref),U_keV=str(margin),status=label)
    return result(labels.pop() if len(labels)==1 else "unresolved","fixed calibration; one observation group")


if __name__=="__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("batch",type=Path)
    ap.add_argument("method",choices=["T","C","M"])
    a = ap.parse_args()
    try:
        answer = evaluate(a.batch,a.method)
    except (OSError,ValueError,KeyError,TypeError,ArithmeticError) as err:
        reason = str(err)
        invalid = ("mismatch","changed","wrong attempt","unsealed attempt","broken mass")
        answer = dict(status="invalid" if any(s in reason for s in invalid) else "unresolved",reason=reason)
    print(json.dumps(answer,indent=2))
