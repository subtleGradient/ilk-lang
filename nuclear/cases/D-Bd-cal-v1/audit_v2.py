"""Collect identity, never issue a strict-arithmetic attestation or call a potential."""
import ctypes
import hashlib
import json
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys

from sources import AV_SHA, BOOT_INPUTS, CASE, require, sha

DARWIN = sys.platform == "darwin"
BOOT = CASE / "fortran-bootstrap"
QUALIFIED = {
    "cake":"7d8fab67287d2e84f08f5a45f48a2ba0a66aaa28412ba40f519c54705a45c899",
    "tosh":"722e4484ed3f29a47a032cc7ceeb1e12acccfa48d6006be8079c6d6642773294",
}


def digest(path):
    with open(path, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def listing(*cmd):
    return subprocess.check_output(list(cmd), text=True)


def linkage(image):
    text = listing(*(["otool", "-L"] if DARWIN else ["ldd"]), image)
    require("not found" not in text, "unresolved dependency")
    paths = {Path(w) for line in text.splitlines() for w in line.split()
             if w.startswith("/") and not w.endswith(":")}
    return dict(listing=text, sha256={str(p):digest(p) if p.is_file() else None for p in sorted(paths)})


def loaded():
    if DARWIN:
        ld = ctypes.CDLL(None)
        ld._dyld_get_image_name.restype = ctypes.c_char_p
        paths = [ld._dyld_get_image_name(i).decode() for i in range(ld._dyld_image_count())]
    else:
        paths = [s.split(maxsplit=5)[-1] for s in Path("/proc/self/maps").read_text().splitlines()]
    return sorted({Path(p) for p in paths if p.startswith("/") and
                   (".so" in Path(p).name or ".dylib" in p or ".framework/" in p)})


def runtime():
    paths = loaded()
    libs = {}
    for name in ("mpfr", "gmp"):
        images = {p.resolve() for p in paths if p.name.startswith(f"lib{name}.")}
        require(len(images)==1, f"ambiguous or missing loaded {name}: {images}")
        path, = images
        lib = ctypes.CDLL(str(path))
        if name == "mpfr":
            lib.mpfr_get_version.restype = ctypes.c_char_p
            version = lib.mpfr_get_version()
        else:
            version = ctypes.c_char_p.in_dll(lib, "__gmp_version").value
        libs[name] = dict(path=str(path), sha256=digest(path), version=version.decode())
    return dict(arithmetic=libs, images=sorted(
        ([p.name, digest(p) if p.is_file() else None] for p in paths), key=lambda r:(r[0], r[1] or "")))


def numpy_identity():
    import numpy
    images = {str(p.resolve()):digest(p) for p in loaded() if "numpy" in str(p)}
    require(images, "no loaded NumPy extension")
    return dict(version=numpy.__version__, images=images)


def primary_findings(assembly, imports):
    # A one-way veto, not a proof of strict arithmetic for the linked stack.
    forbidden = r"\b(?:vfn?m(?:add|sub)\w*|fn?m(?:add|sub)|fml[as])\b"
    if platform.machine()=="x86_64":
        forbidden += r"|\b(?:v?(?:mul|add|sub|div|sqrt)p[ds]|f(?:ld|stp|add|sub|mul|div)[lstp]?)\b"
    else:
        forbidden += r"|\bf(?:mul|add|sub|div|sqrt)(?:\.\w+)?\s+v\d+(?:\.\w+)?"
    ops = set(re.findall(forbidden, assembly.lower()))
    calls = {s for s in imports.split() if re.search(
        r"(?:blas|lapack|(?:^|_)(?:exp|sqrt|pow|log)(?:@|$))", s, re.I) and "mpfr_" not in s}
    return sorted(ops | calls)


def primary(scratch, out):
    image = scratch/"primary.so"
    # Relative output keeps Darwin's install name independent of the fresh lane.
    subprocess.run(["/bin/bash","-x", CASE/"strict-forward/build.sh","primary.so"],
                   cwd=scratch, check=True, stdout=sys.stderr)
    compiler = Path("/usr/bin/c++" if DARWIN else "/usr/bin/g++")
    compiler_info = dict(path=str(compiler), sha256=digest(compiler), version=listing(compiler,"--version"))
    if DARWIN:
        backend = Path(listing("xcrun","--find","clang").strip())
        includes = [Path("/nix/store/kdi9q602pw91xw6kqr1bb2a19cysx449-mpfr-4.2.2-dev/include/mpfr.h"),
                    Path("/nix/store/6yynffqby3ldiks7rbaki0l6myxvnb1k-gmp-with-cxx-6.3.0-dev/include/gmp.h")]
    else:
        backend = Path(listing(compiler,"-print-prog-name=cc1plus").strip())
        includes = [Path("/usr/include/mpfr.h"), Path("/usr/include/gmp.h")]
    compiler_info["frontend"] = digest(backend)
    linker = (listing("xcrun","--find","ld") if DARWIN else listing(compiler,"-print-prog-name=ld")).strip()
    compiler_info["linker"] = digest(shutil.which(linker))
    deps = linkage(image)
    assembly = subprocess.check_output(
        (["otool","-tvV"] if DARWIN else ["objdump","-d"])+["primary.so"], cwd=scratch, text=True)
    imports = listing("nm", *(["-u"] if DARWIN else ["-Du"]), image)
    for name, text in (("disassembly",assembly),("imports",imports),("linkage",deps["listing"])):
        (out/("primary."+name)).write_text(text)
    lib = ctypes.CDLL(str(image))
    require(lib.strict_ready()==1, "primary rounding/gradual-underflow check failed")
    return dict(binary=digest(image), strict_ready=True, compiler=compiler_info,
                headers={str(p):digest(p) for p in includes}, runtime=runtime(),
                imports=sha(imports.encode()), disassembly=sha(assembly.encode()),
                findings=primary_findings(assembly,imports))


OBJECTS = ("av.o", "abi.o", "shim.o", "av18.so")


def build_identity(directory, hashes):
    log = (directory/"build.log").read_text()
    inputs = {name:digest(BOOT/name) for name in BOOT_INPUTS}
    for name, h in inputs.items():
        require(re.search(r"^"+h+r"\s+[^\n]*/"+re.escape(name)+r"$", log, re.M),
                "standalone recipe mismatch: "+name)
    tools = [line.split(None,1)[0] for line in (directory/"toolchain.sha256").read_text().splitlines()]
    require(len(tools)==7 and all(re.fullmatch("[a-f0-9]{64}", h) for h in tools),
            "expected hashes of Fortran driver/frontend, C driver/frontend, linker, MPFR, GMP")
    require(hashes["av18pot.f"]==AV_SHA, "AV18 source mismatch")
    return dict(objects={name:hashes[name] for name in OBJECTS}, toolchain=tools, inputs=inputs)


def rebuilt(directory):
    require((directory/"COMPLETE").is_file(), "bootstrap has no COMPLETE")
    result = build_identity(directory,{s:digest(directory/s) for s in (*OBJECTS,"av18pot.f")})
    lib = ctypes.CDLL(str((directory/"av18.so").resolve()))
    require(lib.dbd_abi_ok()==1, "bootstrap ABI check failed")
    arithmetic = runtime()["arithmetic"]
    require([arithmetic[k]["sha256"] for k in ("mpfr","gmp")]==result["toolchain"][-2:],
            "loaded MPFR/GMP differ from the bootstrap link")
    return result


def qualification(directory, host):
    receipt = json.loads((directory/"receipt.json").read_bytes())
    os_prefix = {"cake":"macOS-", "tosh":"Linux-"}[host]
    require(receipt["qualified"] is True and receipt["platform"].startswith(os_prefix) and
            len(receipt["builds"])==2, "missing host standalone qualification: "+host)
    require(digest(directory/"receipt.json")==QUALIFIED[host], "wrong qualified receipt: "+host)
    results = []
    for i, build in enumerate(receipt["builds"],1):
        artifacts = directory/str(i)
        require(build["exit"]==0 and build["evidence"]=={p.name:digest(p) for p in artifacts.iterdir()},
                "standalone artifact mismatch")
        require(all(k in build["evidence"] for k in ("av.o.disassembly.gz","av18.so.disassembly.gz",
                "shim.o.disassembly.gz","image.undefined","driver.log","link-driver.log","image.linkage")),
                "missing standalone inspection records")
        results.append(build_identity(artifacts,build["hashes"]))
    require(results[0]==results[1], "standalone rebuild mismatch")
    return results[0]


def review(batch, method, numpy_dir=None):
    from evidence import HOSTS, preflight, resultdir
    require(method in ("T","C","M"), "unknown review scope")
    rows = {}
    for host in HOSTS:
        preflight(batch,host)
        identity = resultdir(batch,host,"P")/"identity.stdout"
        row = dict(method=method, identity_sha256=digest(identity), strict_binary64=False, evidence="")
        if method=="C":
            archive = BOOT/"evidence"/(host+"-powi")
            row.update(qualification_sha256=QUALIFIED[host], standalone=qualification(archive,host),
                       numpy=json.loads((Path(numpy_dir)/(host+".json")).read_bytes()))
        rows[host] = row
    return rows


if __name__=="__main__":
    if sys.argv[1:]==["numpy"]:
        report = numpy_identity()
    elif sys.argv[1]=="review":
        batch, method, *directory = sys.argv[2:]
        require(len(directory)==int(method=="C"), "review BATCH METHOD [C_NUMPY_REPORT_DIR]")
        report = review(Path(batch),method,*directory)
    else:
        host, = sys.argv[1:]
        report = qualification(BOOT/"evidence"/(host+"-powi"),host)
    print(json.dumps(report,sort_keys=True,indent=2))
