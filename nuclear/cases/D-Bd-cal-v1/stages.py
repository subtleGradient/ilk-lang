"""Individual subprocess entry points; deadlines belong to the supervisor."""
import ctypes
import ctypes.util
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import time

from sources import AV_SHA, CASE, extract, fetch_av, require, sha


def digest_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1024*1024), b""):
            h.update(block)
    return h.hexdigest()


def linkage(binary):
    cmd = ["otool","-L"] if sys.platform=="darwin" else ["ldd"]
    text = subprocess.check_output([*cmd, str(binary)],text=True)
    words = [token for line in text.splitlines() for token in line.strip().split()
             if token.startswith(("/","@")) and not token.endswith(":")]
    return dict(listing=text,sha256={p:digest_file(p) if Path(p).is_file() else None for p in words})


def env_identity():
    # Load the same drivers used by the forward path before enumerating DSOs.
    import numpy
    import scipy
    from scipy.linalg import eig_banded
    from forward import rounding
    rounding()
    tools = {}
    for name, backend in (("c++", "cc1plus"), ("gfortran", "f951")):
        path = shutil.which(name)
        item = None
        if path:
            version = subprocess.check_output([path, "--version"], text=True)
            front = subprocess.run([path, "-print-prog-name="+backend], capture_output=True, text=True)
            f = Path(front.stdout.strip())
            item = dict(sha256=digest_file(path), version=version.splitlines()[0],
                        frontend=digest_file(f) if f.is_file() else None)
        tools[name] = item
    mpfr = ctypes.util.find_library("mpfr")
    if mpfr:
        ctypes.CDLL(mpfr)
    if sys.platform == "darwin":
        loader = ctypes.CDLL(None)
        loader._dyld_get_image_name.restype = ctypes.c_char_p
        paths = {os.fsdecode(loader._dyld_get_image_name(i)) for i in range(loader._dyld_image_count())}
    else:
        paths = {s.split(maxsplit=5)[5] for s in Path("/proc/self/maps").read_text().splitlines()
                 if len(s.split(maxsplit=5)) == 6 and s.split(maxsplit=5)[5].startswith("/")}
    # Use basenames + content hashes; lane paths legitimately differ.
    # Darwin can report two images with the same basename, only one readable
    # outside the dyld shared cache. Retain null in the data, not the sort key.
    libraries = sorted(((Path(p).name, digest_file(p) if Path(p).is_file() else None)
                        for p in paths if ".so" in p or ".dylib" in p or ".framework/" in p),
                       key=lambda row: (row[0], row[1] or ""))
    return dict(os=platform.platform(), machine=platform.machine(), python=digest_file(sys.executable),
                numpy=numpy.__version__, scipy=scipy.__version__, tools=tools, libraries=libraries,
                extraction_diff=extract()[2], mpfr=mpfr)


def prepare(scratch, method):
    if method == "T":
        text, bank, diff = extract()
        (scratch/"extracted.py").write_text(text)
        (scratch/"bank.bin").write_bytes(bank)
        return dict(extraction=sha(text.encode()), bank=sha(bank), extraction_diff=diff)
    if method == "C":
        from av_interval import generate
        require(shutil.which("gfortran"), "missing gfortran for frozen AV18")
        source = scratch/"av18pot.f"
        fetch_av(source)
        header = generate(source.read_bytes())
        (scratch/"av.generated.hpp").write_text(header)
        flags = ["-std=legacy", "-fdefault-real-8", "-fdefault-double-8", "-fno-fast-math",
                 "-ffp-contract=off", "-shared", "-fPIC"]
        probe = scratch/"abi.f90"
        probe.write_text("""function dbd_abi_ok() bind(c) result(ok)
  use iso_c_binding
  integer(c_int) :: ok
  real*8 :: explicit_eight
  ok = 0
  if (kind(1)==c_int .and. kind(1.0)==c_double .and. kind(1.0d0)==c_double .and. &
      kind(explicit_eight)==c_double .and. storage_size(1)==32 .and. storage_size(1.0)==64) ok=1
end function
""")
        subprocess.run(["gfortran", *flags, str(probe), str(source), "-o", str(scratch/"av18.so")], check=True)
        return dict(source=AV_SHA, interval_projection=sha(header.encode()),
                    binary=digest_file(scratch/"av18.so"), flags=flags, linkage=linkage(scratch/"av18.so"))
    return {}


def verifier(scratch, method):
    require(shutil.which("c++"), "missing C++ compiler for MPFR verifier")
    flags = ["-std=c++17", "-O2", "-fno-fast-math", "-ffp-contract=off"]
    if method == "C":
        flags.extend(["-DWITH_AV18", "-I", str(scratch)])
    if sys.platform == "darwin":
        helper = CASE/"header-bootstrap"/"build-cake.sh"
        subprocess.run(["bash", str(helper), str(scratch/"verify"),
                        *([str(scratch)] if method == "C" else [])],
                       stdout=sys.stderr, check=True)
    else:
        subprocess.run(["c++", *flags, str(CASE/"verify.cpp"), "-lmpfr", "-lgmp",
                        "-o", str(scratch/"verify")], check=True)
    return dict(binary=digest_file(scratch/"verify"), flags=flags, linkage=linkage(scratch/"verify"))


if __name__ == "__main__":
    name, method, directory, *batch = sys.argv[1:]
    scratch = Path(directory)
    if name == "identity":
        result = env_identity()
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
