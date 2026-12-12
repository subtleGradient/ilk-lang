import subprocess, sys, re
from pathlib import Path
ILK = Path(__file__).resolve().parent.parent / "ilk"
sys.path[:0] = [str(ILK)]
import prove
pkg, col = Path(sys.argv[1]), sys.argv[2]
proof = pkg / "impl" / "aarch64" / f"{col}{prove.EXT}"
text, segs, laws = prove.generate(pkg, col, "aarch64", proof)
text = text[:text.index("example :")]
names = re.findall(r"(?m)^theorem\s+([\w']+)", proof.read_text())
lib = ["IlkLean.A64." + n for n in sys.argv[3:]]
text += "\n" + "\n".join(f"#print axioms {n}" for n in lib + names) + "\n"
gen = Path(__file__).resolve().parent / f"{col}.axioms.gen.lean"; gen.write_text(text)
lake = prove.find_tool("lake")
subprocess.run([lake, "build"], cwd=prove.LEAN_DIR, capture_output=True, text=True)
out = subprocess.run([lake, "env", "lean", str(gen)], cwd=prove.LEAN_DIR, capture_output=True, text=True)
for l in (out.stdout + out.stderr).split("\n"):
    if "depends on axioms" in l and "Classical" in l or ": error" in l: print(l[-200:])
print("done")
