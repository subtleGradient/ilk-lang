import subprocess, sys, time, re
from pathlib import Path
ILK = Path(__file__).resolve().parent.parent / "ilk"
sys.path[:0] = [str(ILK), str(ILK / "lean" / "test")]
import prove
pkg, col, timeout = Path(sys.argv[1]), sys.argv[2], int(sys.argv[3])
lake = prove.find_tool("lake")
subprocess.run([lake, "build"], cwd=prove.LEAN_DIR, capture_output=True, text=True)
procs = []
for f in sys.argv[4:]:
    text, segs, laws = prove.generate(pkg, col, "aarch64", Path(f))
    text = text[:text.index("example :")] if "example :" in text else text
    text = text.replace(prove.PRELUDE, prove.PRELUDE + "set_option profiler true\nset_option profiler.threshold 2000\n" + __import__("os").environ.get("LEANOPTS","").replace(";","\n") + "\n", 1)
    gen = Path(f).resolve().with_suffix(".gen.lean"); gen.write_text(text)
    procs.append((f, gen, time.time(), subprocess.Popen(["timeout", str(timeout), lake, "env", "lean", str(gen)], cwd=prove.LEAN_DIR, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)))
for f, gen, t0, p in procs:
    out = p.communicate()[0]
    errs = [l for l in out.split("\n") if ": error" in l or "took" in l]
    print(f"== {f}: rc={p.returncode} {time.time()-t0:.0f}s")
    lines = out.split("\n")
    if p.returncode and not errs: print(out[-1500:])
    for i, l in enumerate(lines):
        if ": error" in l:
            print("\n".join(lines[i:i+70]))
    for l in lines:
        if "took" in l: print("   ", l)
    if __import__('os').environ.get('GREP'):
        import re as _re
        for i,l in enumerate(lines):
            if _re.search(__import__('os').environ['GREP'], l): print('\n'.join(x[:700] for x in lines[max(0,i-2):i+6])); print('--')
    if __import__('os').environ.get('AFTER'):
        idx=[i for i,l in enumerate(lines) if __import__('os').environ['AFTER'] in l]
        if idx: print('\n'.join(x[:260] for x in lines[idx[0]-40:idx[0]+90]))
    if __import__('os').environ.get('TAIL'): print('\n'.join(l[:300] for l in lines[-int(__import__('os').environ['TAIL']):]))
