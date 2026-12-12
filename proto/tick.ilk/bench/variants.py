#!/usr/bin/env python3
"""variants: the speed experiments of task-tick-renegade as named edits to the committed program listing, each built
by `ilk elf` into bench/out/tick-<name> (test tooling; nothing here is the server). The edits apply to the program as
it was at BASE (master 73996f4, the first AArch64 server, `v0`), read from git, so they stay reproducible after the kept
design changed the listing; `final` is the committed listing itself. An edit is (old lines, new lines),
matched on whole lines once, as bounded.mutate does; a variant is a list of edits applied in order, and may name a base
variant. The design kept is folded into demo/tick.linux.ilk.a64.htm and its variant left here for the record.

    python3 proto/tick.ilk/bench/variants.py [NAME ...]      build the named variants (default: all); print size and sha256
"""
import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
ROOT = PKG.parent.parent
sys.path[:0] = [str(ROOT / "ilk" / "mc")]
import elf  # noqa: E402

# one loop per core: K processes, SO_REUSEPORT listeners, N/K clients each, counts shared through one page
K4 = [
 ("<ilk-note>accept4's flags at +1176: SOCK_NONBLOCK | SOCK_CLOEXEC</ilk-note>\n",
  """<ilk-note>K = 4 loops, one per core: the counts page, MAP_SHARED at 0x20000000 (MAP_FIXED_NOREPLACE), word i = loop i's count</ilk-note>
mov x0, #0x20000000
mov x1, #4096
mov x2, #3
mov x3, #33
orr x3, x3, #0x100000
mov x4, #-1
mov x5, #0
mov x8, #222
svc #0
mov x9, #0x20000000
cmp x0, x9
b.ne L17
<ilk-note>fork K - 1 times (clone with SIGCHLD); a child takes its index and dies with its parent (PR_SET_PDEATHSIG, SIGKILL)</ilk-note>
mov x28, #0
forkloop:
add x28, x28, #1
cmp w28, #4
b.eq parent
mov x0, #17
mov x1, #0
mov x2, #0
mov x3, #0
mov x4, #0
mov x8, #220
svc #0
tbnz x0, #63, L17
cbnz x0, forkloop
mov x0, #1
mov x1, #9
mov x8, #167
svc #0
b forked
parent:
mov x28, #0
forked:
mov x9, #330
str w28, [x27, x9, lsl #2]
<ilk-note>accept4's flags at +1176: SOCK_NONBLOCK | SOCK_CLOEXEC</ilk-note>
"""),
 # each loop holds N / K and asks for that many descriptors
 ("mov x9, #0x10000\nadd x9, x9, #64\nstr x9, [x27, #1184]\n", "mov x9, #16384\nadd x9, x9, #64\nstr x9, [x27, #1184]\n"),
 ("mov x17, #0x10000\n", "mov x17, #16384\n"),
 # SO_REUSEPORT (15) on each listener, after SO_SNDBUF
 ("mov x2, #7\nadd x3, x27, #1172\nmov x4, #4\nmov x8, #208\nsvc #0\ncbnz x0, L17\n",
  "mov x2, #7\nadd x3, x27, #1172\nmov x4, #4\nmov x8, #208\nsvc #0\ncbnz x0, L17\nmov x0, x15\nmov x1, #1\nmov x2, #15\nadd x3, x27, #1168\nmov x4, #4\nmov x8, #208\nsvc #0\ncbnz x0, L17\n"),
 # at a tick: publish this loop's count, add the others' (each clamped to N / K, so the shown count keeps among K)
 ("mov x9, #256\nldr w2, [x27, x9, lsl #2]\n",
  """mov x9, #256
ldr w2, [x27, x9, lsl #2]
mov x10, #0x20000000
mov x9, #330
ldr w11, [x27, x9, lsl #2]
str w2, [x10, x11, lsl #2]
mov x12, #0
sumloop:
cmp w12, #4
b.eq sumdone
cmp x12, x11
b.eq sumnext
ldr w14, [x10, x12, lsl #2]
cmp w14, #4, lsl #12
b.ls sumadd
mov x14, #16384
sumadd:
add x2, x2, x14
sumnext:
add x12, x12, #1
b sumloop
sumdone:
"""),
]
# pin loop i to cpu i: sched_setaffinity(0, 8, &(1 << i)), the mask in the arena at +1328
PIN = [("forked:\nmov x9, #330\nstr w28, [x27, x9, lsl #2]\n",
        "forked:\nmov x9, #330\nstr w28, [x27, x9, lsl #2]\nmov x9, #1\nlsl x9, x9, x28\nstr x9, [x27, #1328]\nmov x0, #0\nmov x1, #8\nadd x2, x27, #1328\nmov x8, #122\nsvc #0\n")]
K2 = [("cmp w28, #4\nb.eq parent\n", "cmp w28, #2\nb.eq parent\n"), ("cmp w12, #4\nb.eq sumdone\n", "cmp w12, #2\nb.eq sumdone\n"),
      ("mov x9, #16384\nadd x9, x9, #64\n", "mov x9, #32768\nadd x9, x9, #64\n"), ("mov x17, #16384\n", "mov x17, #32768\n"),
      ("cmp w14, #4, lsl #12\nb.ls sumadd\nmov x14, #16384\n", "cmp w14, #8, lsl #12\nb.ls sumadd\nmov x14, #32768\n")]

# keep the loops off cpu0, which takes the NIC's one interrupt and its softirq: loop i on cpu i + OFF
def pin_from(off):
    return [("forked:\nmov x9, #330\nstr w28, [x27, x9, lsl #2]\n",
             f"forked:\nmov x9, #330\nstr w28, [x27, x9, lsl #2]\nmov x9, #1\nadd x10, x28, #{off}\nlsl x9, x9, x10\nstr x9, [x27, #1328]\n"
             "mov x0, #0\nmov x1, #8\nadd x2, x27, #1328\nmov x8, #122\nsvc #0\n")]
# one loop, on cpu3
V0PIN3 = [("<ilk-note>accept4's flags at +1176: SOCK_NONBLOCK | SOCK_CLOEXEC</ilk-note>\n",
           "mov x9, #8\nstr x9, [x27, #1328]\nmov x0, #0\nmov x1, #8\nadd x2, x27, #1328\nmov x8, #122\nsvc #0\n"
           "<ilk-note>accept4's flags at +1176: SOCK_NONBLOCK | SOCK_CLOEXEC</ilk-note>\n")]
K3 = [("cmp w28, #4\nb.eq parent\n", "cmp w28, #3\nb.eq parent\n"), ("cmp w12, #4\nb.eq sumdone\n", "cmp w12, #3\nb.eq sumdone\n"),
      ("mov x9, #16384\nadd x9, x9, #64\n", "mov x9, #21845\nadd x9, x9, #64\n"), ("mov x17, #16384\n", "mov x17, #21845\n"),
      ("cmp w14, #4, lsl #12\nb.ls sumadd\nmov x14, #16384\n", "mov x13, #21845\ncmp x14, x13\nb.ls sumadd\nmov x14, #21845\n")]

# one loop capped at 45 000 clients: what one A53 loop can reach in a period at ~18.75 us each (the law's N is 65 536)
CAP45 = [("mov x17, #0x10000\n", "mov x17, #45000\n")]

BASE = "73996f4"
VARIANTS = {"final": [], "v0cap45": CAP45, "v0": [], "k4": K4, "k4pin": K4 + PIN, "k2": K4 + K2, "v0pin3": V0PIN3, "k2pin": K4 + K2 + pin_from(2),
            "k3pin": K4 + K3 + pin_from(1)}


def apply(text, edits):
    for old, new in edits:
        n = ("\n" + text).count("\n" + old)
        if n != 1:
            sys.exit(f"edit anchor {old[:60]!r} occurs {n} times")
        text = ("\n" + text).replace("\n" + old, "\n" + new, 1)[1:]
    return text


def build(name):
    out = PKG / "bench" / "out"
    out.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "demo").mkdir()
        (tmp / "impl").symlink_to(PKG / "impl")
        prog = tmp / "demo" / "tick.linux.ilk.a64.htm"
        base = (PKG / "demo" / prog.name).read_text() if name == "final" else subprocess.run(
            ["git", "-C", str(ROOT), "show", f"{BASE}:proto/tick.ilk/demo/{prog.name}"], capture_output=True, text=True, check=True).stdout
        prog.write_text(apply(base, VARIANTS[name]))
        subprocess.run([sys.executable, str(ROOT / "ilk" / "ilk.py"), "fmt", str(prog)], check=True, stdout=subprocess.DEVNULL)
        shutil.copy(prog, out / f"tick-{name}.linux.ilk.a64.htm")
        data = elf.build(prog, out / f"tick-{name}")
    print(f"tick-{name}: {len(data)} bytes, sha256 {hashlib.sha256(data).hexdigest()[:16]}")


if __name__ == "__main__":
    for n in sys.argv[1:] or VARIANTS:
        build(n)
