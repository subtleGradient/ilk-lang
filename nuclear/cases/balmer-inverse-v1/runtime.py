"""Pin the tosh worker runtime before F; no scorer invocation or input access."""
import ctypes
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
import sysconfig


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def runtime():
    if platform.node().split(".")[0] != "tosh" or platform.machine() != "x86_64":
        raise ValueError("requires Linux x86_64 tosh")
    ctypes.CDLL("libseccomp.so.2")
    seccomp = next(Path(line.split()[-1]) for line in Path("/proc/self/maps").read_text().splitlines()
                   if "/libseccomp.so." in line)
    std = Path(sysconfig.get_path("stdlib"))
    files = {}
    # Worker uses the system stdlib only. Include bytecode and extension DSOs.
    # Skip package trees masked in the worker mount namespace.
    for base, dirs, names in os.walk(std):
        dirs[:] = [d for d in dirs if d not in ("site-packages", "dist-packages")]
        for name in names:
            p = Path(base)/name
            if p.suffix in (".py", ".pyc", ".so"):
                files[str(p)] = digest(p)
    tree = hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()
    programs = [Path(sys.executable), Path("/usr/bin/bwrap"), seccomp]
    # Include native dependencies of the executable and stdlib extensions used by
    # the entry point (json, math) and preflight (socket, resource).
    programs.extend(p for p in (std/"lib-dynload").glob("*.so")
                    if p.name.split(".")[0] in ("math", "_json", "_socket", "resource"))
    native = {}
    for p in programs:
        native[str(p)] = digest(p)
        listing = subprocess.check_output(["/usr/bin/ldd", str(p)], text=True)
        for dep in re.findall(r"(/\S+) \(0x", listing):
            native[dep] = digest(dep)
    return dict(python=sys.version, executable=sys.executable, stdlib=str(std),
                stdlib_files=len(files), stdlib_sha256=tree, native=native)


if __name__ == "__main__":
    print(json.dumps(runtime(), indent=2, sort_keys=True))
