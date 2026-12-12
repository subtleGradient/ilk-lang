import subprocess, sys, time
from pathlib import Path
ILK = Path(__file__).resolve().parent.parent / "ilk"
sys.path[:0] = [str(ILK)]
import prove
lake = prove.find_tool("lake")
b = subprocess.run([lake, "build"], cwd=prove.LEAN_DIR, capture_output=True, text=True)
if b.returncode: print((b.stdout+b.stderr)[-3000:]); sys.exit(2)
procs = []
for f in sys.argv[2:]:
    procs.append((f, time.time(), subprocess.Popen(["timeout", sys.argv[1], lake, "env", "lean", str(Path(f).resolve())], cwd=prove.LEAN_DIR, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)))
for f, t0, p in procs:
    out = p.communicate()[0]
    print(f"== {f}: rc={p.returncode} {time.time()-t0:.0f}s")
    lines = out.split("\n"); skip = 0
    keep = []
    for l in lines:
        if "warning: This simp argument is unused" in l: skip = 1; continue
        if skip:
            if l.startswith("/") or l.startswith("error") : skip = 0
            else: continue
        keep.append(l)
    print("\n".join(keep)[:int(sys.argv[1]) and 3000])
