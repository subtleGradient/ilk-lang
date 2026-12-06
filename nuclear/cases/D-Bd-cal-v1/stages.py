"""Individual subprocess entry points; deadlines belong to the supervisor."""
import ctypes
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import time

from audit_v2 import BOOT, digest as digest_file, linkage, primary, rebuilt
from sources import AV_SHA, CASE, extract, require, sha


def env_identity(scratch, out):
    from forward import rounding
    rounding()
    check = verifier(scratch, "P")
    info = primary(scratch, out)
    (out/"verifier.linkage").write_text(check["linkage"]["listing"])
    return dict(os=platform.platform(), machine=platform.machine(), python=digest_file(sys.executable),
                primary=info, verifier=check["binary"], verifier_libraries=check["linkage"]["sha256"],
                extraction_diff=extract()[2])


def prepare(scratch, method):
    if method == "T":
        text, bank, diff = extract()
        (scratch/"extracted.py").write_text(text)
        (scratch/"bank.bin").write_bytes(bank)
        return dict(extraction=sha(text.encode()), bank=sha(bank), extraction_diff=diff)
    if method == "C":
        from av_interval import generate
        subprocess.run(["/bin/bash", BOOT/"build.sh", scratch], check=True, stdout=sys.stderr,
                       env={"PATH":"/usr/bin:/bin:/usr/sbin:/sbin"})
        built, = scratch.glob("fortran.*")
        # Match loader order in run.py (primary, numpy, av18.so).
        primary_handle = ctypes.CDLL(str(scratch/"primary.so"))
        require(primary_handle.strict_ready()==1, "C rounding mode")
        from audit_v2 import numpy_identity, runtime
        arrays = numpy_identity()
        audited_image = rebuilt(built)
        header = generate((built/"av18pot.f").read_bytes())
        (scratch/"av.generated.hpp").write_text(header)
        os.link(built/"av18.so", scratch/"av18.so")
        return dict(source=AV_SHA, interval_projection=sha(header.encode()), standalone=audited_image,
                    runtime=runtime(), numpy=arrays, linkage=linkage(scratch/"av18.so"))
    return {}


def verifier(scratch, method):
    require(shutil.which("c++"), "missing C++ compiler for MPFR verifier")
    flags = ["-std=c++17", "-O2", "-fno-fast-math", "-ffp-contract=off"]
    if method == "C":
        flags.extend(["-DWITH_AV18", "-I", str(scratch)])
    if sys.platform == "darwin":
        helper = CASE/"header-bootstrap"/"build-cake.sh"
        subprocess.run(["/bin/bash", "-x", str(helper), str(scratch/"verify"),
                        *([str(scratch)] if method == "C" else [])],
                       stdout=sys.stderr, check=True)
    else:
        cmd = ["/usr/bin/g++", *flags, str(CASE/"verify.cpp"), "-lmpfr", "-lgmp", "-o", "verify"]
        print(json.dumps(cmd), file=sys.stderr)
        subprocess.run(cmd, cwd=scratch, check=True)
    return dict(binary=digest_file(scratch/"verify"), flags=flags, linkage=linkage(scratch/"verify"))


if __name__ == "__main__":
    name, method, directory, *batch = sys.argv[1:]
    scratch = Path(directory)
    if name == "identity":
        result = env_identity(scratch, Path(batch[0]))
    elif name == "prepare":
        result = prepare(scratch, method)
    elif name == "compiler":
        result = verifier(scratch, method)
    elif name == "mass":
        from forward import rounding
        from mass import closure, inputs
        rounding()
        require(method=="M" and len(batch)==1, "scheduled two-host evidence required for evaluated masses")
        data = inputs(Path(batch[0]))
        for trial in ("cold", "warm1", "warm2", "warm3"):
            # Arithmetic checker is not charged to the forward. The timed
            # interval here is just the four binary64 operations + dispatch.
            p,n,d,q = [float(data[k]["value"].replace(" ", ""))
                       for k in ("mp_u","mn_u","md_u","u_MeV")]
            start = time.monotonic_ns()
            b = (p+n-d)*(q*1000)
            elapsed = time.monotonic_ns()-start
            record = closure(data)
            require(b.hex() == record["B_hex"], "checked and timed mass paths differ")
            print(json.dumps(dict(trial=trial, elapsed_ns=elapsed, **record)), flush=True)
        sys.exit(0)
    else:
        raise ValueError("unknown stage")
    print(json.dumps(result, allow_nan=False))
