"""Initialize, launch, validate and seal finite attempts. Never reads EBd."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import uuid

from evidence import HOSTS, METHODS, audited, fallback, preflight, receipt, resultdir, schedule, sealed, write_new
from sources import CASE, ROOT, implementation, require, sha


def init(batch):
    batch.mkdir(parents=True)  # exclusive
    write_new(batch/"schedule.json",dict(registration="D-Bd-cal-v2", implementation=implementation(),
              attempts={h:{m:uuid.uuid4().hex for m in METHODS} for h in HOSTS}))


def seal(batch, method, release, audit):
    schedule(batch)
    pilots = {h:preflight(batch,h) for h in HOSTS}
    audited(batch,release,audit,method)
    audit_key = "fp-audit-"+method
    for name, source in (("blocker-release",release),(audit_key,audit)):
        dest = batch/name
        if dest.exists():
            require(dest.read_bytes()==source.read_bytes(), "release/audit record already occupied")
        else:
            with dest.open("xb") as f:
                f.write(source.read_bytes())
    write_new(batch/f"seal-{method}.json",dict(plan=sha((batch/"schedule.json").read_bytes()),preflight=pilots,
              **{key:sha((batch/key).read_bytes()) for key in ("blocker-release",audit_key)}))


def launch(batch, host, method):
    out = resultdir(batch,host,method)
    rel = str(out.relative_to(ROOT))
    ignored = subprocess.run(["git","check-ignore","-q",str(batch/"schedule.json")],cwd=ROOT)
    require(not out.exists() and ignored.returncode==1,
            "result already exists or plan excluded from synchronization")
    if method!="P":
        sealed(batch,method)
    if method=="M":
        fallback(batch)
    lane = "dbd-"+out.name
    target = "lila@cake" if host=="cake" else "tosh"
    cmd = ["tools/ilk-remote","--no-merge","--lane",lane,"--fetch",rel,host,"--",
           str(CASE.relative_to(ROOT)/"replay.sh"),method,out.name,rel]
    env = os.environ.copy()
    env.pop("HOST",None)
    # Reserve a new lane *before* ilk-remote's rsync --delete. Exclusive
    # local launch record also prevents replaying into a retained lane.
    log = batch/(out.name+".transport")
    with log.open("x", buffering=1) as f:
        print(json.dumps(dict(start_ns=time.time_ns(),cmd=cmd,lane=lane,host=host)),file=f)
        subprocess.run(["ssh","-oBatchMode=yes","-oConnectTimeout=8",target,
                        f'test "$(hostname -s | tr A-Z a-z)" = {host} && mkdir -p ~/ilk-lanes && mkdir ~/ilk-lanes/{lane}'],
                       check=True,timeout=25,stdout=f,stderr=subprocess.STDOUT)
        print(json.dumps(dict(reserved_ns=time.time_ns())),file=f)
        # Transport/provisioning is outside the 600s computational budget.
        p = subprocess.Popen(cmd,cwd=ROOT,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
        for line in p.stdout:
            print(time.time_ns(),line.rstrip(),file=f)
        rc = p.wait()
        print(json.dumps(dict(transport_rc=rc,finished_ns=time.time_ns())),file=f)
    _, report = receipt(batch,host,method)
    print(json.dumps(report,indent=2))
    return rc


if __name__=="__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("action", choices=["init","launch","validate","seal","fallback"])
    ap.add_argument("batch",type=Path)
    ap.add_argument("args",nargs="*")
    a = ap.parse_args()
    batch = a.batch.resolve()
    require(batch.is_relative_to(CASE) and batch!=CASE, "use a new batch directory under this case")
    if a.action=="init":
        init(batch)
    elif a.action=="seal":
        method, release, audit = a.args
        seal(batch,method,Path(release),Path(audit))
    elif a.action=="fallback":
        print(json.dumps(fallback(batch)))
    else:
        host,method = a.args
        require(host in HOSTS and method in METHODS, "bad host/method")
        if a.action=="launch":
            sys.exit(launch(batch,host,method))
        print(json.dumps(receipt(batch,host,method)[1],indent=2))
