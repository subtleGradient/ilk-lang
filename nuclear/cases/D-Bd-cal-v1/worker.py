"""POSIX stage supervisor. Fresh paths only; no reference scoring."""
import json
import os
from pathlib import Path
import signal
import socket
import subprocess
import sys
import tempfile
import time
import traceback

from evidence import fallback, local, records, resultdir, schedule, sealed, write_new
from sources import CASE, require, sha


def stage(out, name, argv, deadline, cap=120):
    start = time.monotonic()
    limit = min(deadline, start+cap)
    require(start<limit, "whole-worker watchdog")
    write_new(out/(name+".start.json"), dict(time_ns=time.time_ns(), argv=argv, cap_s=cap))
    watch_fd = int(os.environ["DBD_WATCH_FD"]) if "DBD_WATCH_FD" in os.environ else None

    def register_group():
        # Child has already called setsid; notify the outer watchdog before
        # executing any code that could create another process.
        os.write(watch_fd, os.getpid().to_bytes(8,"big",signed=True))
        os.close(watch_fd)

    with (out/(name+".stdout")).open("xb") as stdout, (out/(name+".stderr")).open("xb") as stderr:
        p = subprocess.Popen(argv, stdout=stdout, stderr=stderr, start_new_session=True,
                             pass_fds=() if watch_fd is None else (watch_fd,),
                             preexec_fn=None if watch_fd is None else register_group)
        expired = False
        try:
            while True:
                pid, status, usage = os.wait4(p.pid, os.WNOHANG)
                if pid:
                    break
                if time.monotonic()>=limit:
                    expired = True
                    os.killpg(p.pid, signal.SIGKILL)
                    _, status, usage = os.wait4(p.pid, 0)
                    break
                time.sleep(.02)
            p.returncode = os.waitstatus_to_exitcode(status)
        finally:
            try:
                os.killpg(p.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            if p.returncode is None:
                p.wait()
            if watch_fd is not None:
                os.write(watch_fd,(-p.pid).to_bytes(8,"big",signed=True))
    result = dict(rc=p.returncode, signal=-p.returncode if p.returncode<0 else None,
                  elapsed_s=time.monotonic()-start, timed_out=expired,
                  peak_rss_bytes=usage.ru_maxrss*(1 if sys.platform=="darwin" else 1024))
    write_new(out/(name+".end.json"), result)
    return result


def run(method, attempt, out, scratch, state, deadline):
    host = state["host"]
    batch = out.parent
    plan = schedule(batch)
    require(host in ("cake","tosh") and attempt==plan["attempts"][host][method] and
            out.resolve()==resultdir(batch,host,method).resolve(), "attempt/host/path not scheduled")
    state["plan"] = sha((batch/"schedule.json").read_bytes())
    if method!="P":
        sealed(batch)
        state["seal"] = sha((batch/"seal.json").read_bytes())
    if method=="M":
        state["fallback"] = fallback(batch)

    def invoke(name, argv, cap=120):
        result = stage(out,name,list(map(str,argv)),deadline,cap)
        state["stages"][name] = result
        if result["rc"]!=0 and name!="watchdog":
            error = (out/(name+".stderr")).read_text(errors="replace")[-1500:]
            state["gaps"].append(f"{name}: rc={result['rc']}, timeout={result['timed_out']}; {error}")
        return result["rc"]==0

    def part(name):
        args = [sys.executable,"-B",CASE/"stages.py",name,method,scratch]
        if name=="mass":
            args.append(batch)
        return invoke(name,args)

    if not part("identity"):
        return
    if method!="P":
        ref = resultdir(batch,host,"P")
        require(records(out,"identity")==records(ref,"identity"), "numerical environment changed after preflight")
    state["identity_ok"] = True
    if method=="M":
        state["complete"] = part("mass")
        if state["complete"]:
            state["gas"] = dict(cap=10**8, total=4, setup=0, cap_certified=True,
                                counts=records(out,"mass")[0]["counts"], verification="separate")
        return
    if method=="P":
        invoke("watchdog",[sys.executable,"-c","import time; time.sleep(10)"],.15)
        require(state["stages"]["watchdog"]["timed_out"], "watchdog probe failed")
    if not part("prepare"):
        return
    compiler = part("compiler")

    def forward(name, index, label):
        return invoke(name,[sys.executable,"-B",CASE/"forward.py",method,scratch,index,label])

    # Preserve a candidate/verification attempt even if optional tooling,
    # later repeats or diagnostics fail. None of these estimates is a bound.
    forward("forward",3,"trials")
    trials = records(out,"forward")
    if compiler and trials:
        first = trials[0]
        require(sha((scratch/"band.bin").read_bytes())==first["matrix_sha256"], "scored band changed")
        invoke("verify",[scratch/"verify",method,first["n"],scratch/"band.bin",first["E_hex"],
                         scratch/"bank.bin","production"])
        info = local(out)
        if info:
            state["local_verification"] = dict(E_hex=first["E_hex"], E_MeV=first["E_MeV"],
                        b_a_MeV=str(info["ba"]), b_s_MeV=str(info["bs"]), sign=info["sign"],
                        B_MeV=str(-info["E"]) if info["sign"]=="bound" else None,
                        independent_energy_ok=info["independent"])
        if not info or not info["independent"]:
            state["gaps"].append("local enclosure or independent-energy gate unresolved")
    if method=="C":
        for i in range(3):
            forward("grid"+str(i),i,"diagnostic")
        diagnostics = [records(out,"grid"+str(i)) for i in range(3)]
        if all(diagnostics) and trials:
            from fractions import Fraction as Q
            e = [Q(group[0]["E_MeV"]) for group in diagnostics]+[Q(trials[0]["E_MeV"])]
            state["changes_keV"] = {key:dict(value=str(diff*1000), flagged=abs(diff)*1000>Q(1,5))
                                    for key,diff in (("box",e[1]-e[0]),("mesh",e[3]-e[2]))}
    if len(trials)!=4 or len({(t["matrix_sha256"],t["E_hex"]) for t in trials})!=1:
        state["gaps"].append("missing or inconsistent cold/three warm repeats")
    state["gas"] = dict(cap=10**8, total=None, cap_certified=None, fit="historical",
                        reason="unmetered setup and opaque BLAS/LAPACK; no gas ranking")
    if trials and method=="T":
        state["gas"]["partial_setup_counts"] = {"exp":2*960*28+(960+961)*5}
    elif trials and method=="C":
        # Only the outer scored-grid arithmetic in av_assemble. Keep the
        # source **2 category explicit; do not guess Fortran/LAPACK counts.
        cells = 9599
        state["gas"]["partial_setup_counts"] = dict(integer_add_radius_index=cells,
              binary64_add=1+3*cells, binary64_mul=2+4*cells, binary64_div=4+cells,
              binary64_square=2+cells)
    state["complete"] = not state["gaps"]


def main():
    deadline = time.monotonic()+598  # reserve time for flushing terminal records
    method, attempt, dest = sys.argv[1:]
    out = Path(dest)
    require(method in ("P","T","C","M") and out.name==attempt, "bad method/attempt")
    host = socket.gethostname().split(".")[0].lower()
    require(host in ("cake","tosh"), "only scheduled host names are permitted")
    out.mkdir()  # exclusive; parent must exist
    state = dict(method=method,attempt=attempt,host=host,plan=None,seal=None,identity_ok=False,
                 complete=False,local_verification=None,gas=None,stages={},gaps=[])
    write_new(out/"start.json",dict(time_ns=time.time_ns(), **state))
    try:
        with tempfile.TemporaryDirectory(prefix="dbd-") as td:
            run(method,attempt,out,Path(td),state,deadline)
    except Exception as error:
        state["gaps"].append(str(error))
        traceback.print_exc()
    write_new(out/"result.json",state)
    write_new(out/"manifest.json",{p.name:sha(p.read_bytes()) for p in out.iterdir()})
    return 0 if state["complete"] else 2


if __name__=="__main__":
    sys.exit(main())
