"""Run inside build scratch. Keep raw tool output beside the objects."""
from pathlib import Path
import platform
import re
import shlex
import subprocess
import sys

darwin = platform.system() == "Darwin"
math = {"exp", "log", "sqrt", "acos", "__powidf2"}


def listing(name, *cmd):
    text = subprocess.check_output(cmd, text=True)
    Path(name).write_text(text)
    return text.splitlines()


def names(lines):
    result = set()
    for line in lines:
        if line.strip():
            symbol = line.split()[-1]
            result.add(symbol.removeprefix("_") if darwin else symbol)
    return result


def require(ok, message):
    if not ok:
        sys.exit(message)


if sys.argv[1] == "object":
    commands = [shlex.split(line) for line in Path("driver.log").read_text().splitlines()
                if line.strip().split() and Path(line.strip().split()[0]).name == "f951"]
    required = {"-std=legacy", "-fdefault-real-8", "-fdefault-double-8", "-fno-fast-math",
                "-ffp-contract=off", "-fPIC"}
    require(len(commands) == 1 and required <= set(commands[0]), "unexpected f951 flags")
    require(not {"-Ofast", "-ffast-math", "-funsafe-math-optimizations"}.intersection(commands[0]),
            "unsafe f951 flags")
    undef = names(listing("av.undefined", "nm", "-u", "av.o"))
    wrappers = math & undef
    unknown = undef - wrappers - {"_GLOBAL_OFFSET_TABLE_", "__stack_chk_fail", "__stack_chk_guard"}
    require(not unknown, f"unreviewed imports: {sorted(unknown)}")
    require({"exp", "log", "__powidf2"} <= wrappers, "expected scalar exp/log/powi calls")
    asm = listing("av.disassembly", *(["otool", "-tvV"] if darwin else ["objdump", "-dr"]), "av.o")
    require(not any(re.search(r"\b(?:vfn?m(?:add|sub)\w*|fn?m(?:add|sub)|fml[as])\b", line)
                    for line in asm), "fused operation in Fortran object")
    for name in sorted(wrappers):
        print("-DWRAP_" + name)
else:
    expected = {s.removeprefix("-DWRAP_") for s in Path("wrap.flags").read_text().splitlines()}
    symbols = listing("image.symbols", "nm", "av18.so")
    local = names(line for line in symbols if len(line.split()) == 3 and line.split()[1] == "t")
    require(expected <= local, "shim not locally bound")
    undef = names(listing("image.undefined", "nm", "-u", "av18.so"))
    require(not (math & {s.split("@")[0] for s in undef}), "libm call remains")
    operations = (expected - {"__powidf2"}) | {"sqr", "mul", "ui_div"}
    require({"mpfr_" + s for s in operations} <= undef, "missing MPFR imports")
    deps = listing("image.linkage", *(["otool", "-L"] if darwin else ["ldd"]), "av18.so")
    paths = [Path(word) for line in deps for word in line.split() if word.startswith("/")]
    # GMP may be indirect. Audit MPFR's dependency listing as well.
    libs = list(map(Path, sys.argv[2:]))
    transitive = listing("mpfr.linkage", *(["otool", "-L"] if darwin else ["ldd"]), str(libs[0]))
    paths.extend(Path(w) for line in transitive[1:] if darwin for w in line.split() if w.startswith("/"))
    require(all(any(p.is_file() and p.samefile(lib) for p in paths) for lib in libs),
            "expected MPFR/GMP images not resolved")
