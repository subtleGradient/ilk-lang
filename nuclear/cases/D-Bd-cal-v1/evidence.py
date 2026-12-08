"""Receipts and gates used by both the worker and post-freeze grader."""
from fractions import Fraction as Q
import json
import re
from sources import implementation, require, sha

HOSTS = ("cake","tosh")
METHODS = ("P","T","C","M")


def load(p):
    return json.loads(p.read_bytes())


def write_new(p, obj):
    with p.open("x") as f:
        json.dump(obj, f, sort_keys=True, indent=2, allow_nan=False)
        f.write("\n")


def schedule(batch):
    plan = load(batch/"schedule.json")
    require(plan.get("registration")=="D-Bd-cal-v2", "registration mismatch; use matching checkout")
    require(plan["implementation"] == implementation(), "implementation/freeze mismatch")
    ids = [plan["attempts"][h][m] for h in HOSTS for m in METHODS]
    require(len(set(ids))==8 and all(re.fullmatch("[0-9a-f]{32}", s) for s in ids), "invalid attempt schedule")
    return plan


def resultdir(batch, host, method):
    return batch/schedule(batch)["attempts"][host][method]


def records(out, stage):
    # A timeout may have interrupted the final line. Never infer its contents.
    path = out/(stage+".stdout")
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_bytes().splitlines(keepends=True) if line.endswith(b"\n")]


def receipt(batch, host, method):
    out = resultdir(batch, host, method)
    manifest = load(out/"manifest.json")
    require(not out.is_symlink() and all(p.is_file() and not p.is_symlink() for p in out.iterdir()),
            "invalid result path")
    require(manifest == {p.name:sha(p.read_bytes()) for p in out.iterdir() if p.name!="manifest.json"},
            "fetched artifact hash/set mismatch")
    report = load(out/"result.json")
    require(report["method"]==method and report["host"]==host and report["attempt"]==out.name and
            report["plan"]==sha((batch/"schedule.json").read_bytes()), "wrong attempt/host/freeze")
    if method!="P":
        require(report["seal"]==sha((batch/f"seal-{method}.json").read_bytes()), "unsealed attempt")
    return out, report


def local(out):
    """Absence of any field leaves the associated predicate false."""
    trials = records(out, "forward")
    parts = records(out, "verify")
    facts = {k:v for line in parts for k,v in line.items()}
    if not trials or not {"ba","low","high","counts","mpfr_bits"} <= facts.keys():
        return None
    first = trials[0]
    e = Q(float.fromhex(first["E_hex"]))
    lo, hi, ba = (Q(facts[k]) for k in ("low","high","ba"))
    if not (first["trial"]=="cold" and e==Q(first["E_MeV"]) and
            0<=ba<=Q(2,10**8) and lo<=e<=hi and 0<hi-lo<=Q(1,10**8)
            and facts["counts"]==[0,1] and facts["mpfr_bits"]==256):
        return None
    sign = "bound" if hi+ba<0 else "no-bound-state" if lo-ba>=0 else "binding-sign-unresolved"
    return dict(E=e, sign=sign, bs=max(e-lo,hi-e), ba=ba,
                independent=("independent" in facts and abs(e-Q(facts["independent"]))<=Q(5,10**8)))


def preflight(batch, host):
    out, report = receipt(batch, host, "P")
    info = local(out)
    ends = next((d for d in records(out,"verify") if "counts" in d), {})
    stages = report["stages"]
    require(info and info["independent"] and info["ba"]==0 and ends["low"] < -1 < ends["high"] and
            records(out,"forward")[0]["n"]==19198 and report["complete"] and
            all(stages[k]["rc"]==0 and stages[k]["peak_rss_bytes"]>0 for k in ("forward","verify")) and
            stages["watchdog"]["timed_out"] and stages["watchdog"]["signal"]==9,
            "synthetic preflight gate: "+host)
    return sha((out/"manifest.json").read_bytes())


def audited(batch, release, fp_audit, method):
    require(method in ("T","C","M"), "invalid audit scope")
    require(release.read_text().strip(), "missing atomic-pilot blocker release evidence")
    reviewed = load(fp_audit)
    for host in HOSTS:
        row = reviewed[host]
        require(row["method"]==method, "audit scope mismatch: "+host)
        digest = sha((resultdir(batch,host,"P")/"identity.stdout").read_bytes())
        require(row["identity_sha256"]==digest and row["strict_binary64"] is True and row["evidence"].strip(),
                "missing host-specific noncontracting/no-fast-math build audit: "+host)
        if method in ("T","C"):
            ident, = records(resultdir(batch,host,"P"),"identity")
            require(not ident["primary"]["findings"], "unresolved primary arithmetic/import findings")
        if method=="C":
            from audit_v2 import BOOT, qualification
            archive = BOOT/"evidence"/(host+"-powi")
            require(row["qualification_sha256"]==sha((archive/"receipt.json").read_bytes()) and
                    row["standalone"]==qualification(archive,host), "standalone audit mismatch: "+host)
            require(row["numpy"]["images"], "missing reviewed C array runtime: "+host)


def sealed(batch, method):
    seal = load(batch/f"seal-{method}.json")
    audit = "fp-audit-"+method
    require(seal["plan"]==sha((batch/"schedule.json").read_bytes()) and
            seal["preflight"]=={h:preflight(batch,h) for h in HOSTS} and
            all(sha((batch/key).read_bytes())==seal[key] for key in ("blocker-release",audit)),
            "preflight/release/freeze evidence changed")
    audited(batch,batch/"blocker-release",batch/audit,method)
    return seal


def fallback(batch):
    sealed(batch,"T")
    manifests = {}
    for host in HOSTS:
        out, report = receipt(batch,host,"T")
        require(report["identity_ok"] and "forward" in report["stages"],
                "missing authenticated scheduled T attempt: "+host)
        require(local(out) is None, "local T enclosure exists on "+host)
        manifests[host] = sha((out/"manifest.json").read_bytes())
    return manifests
