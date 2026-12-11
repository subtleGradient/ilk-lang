#!/usr/bin/env python3
"""How vectorised is a tier's cell? Counts packed (ymm / packed xmm) and scalar floating-point instructions in the built cell.
    python amtline/vec.py [tier]"""
import re, subprocess, sys
from collections import Counter
from pathlib import Path
tier = sys.argv[1] if len(sys.argv) > 1 else "x86_64_v3"
lib = Path(__file__).resolve().parent.parent / "build" / "amtline" / "scratch" / "libamtline.so"
dis = subprocess.run(["objdump", "-d", "--no-show-raw-insn", str(lib)], capture_output=True, text=True).stdout
body, on = [], False
for line in dis.splitlines():
    m = re.match(r"^[0-9a-f]+ <(.+)>:$", line)
    if m:
        on = m.group(1) in (f"ilk_lrun__{tier}", "ilk_lrun") if tier != "c99" else m.group(1) == "ilk_lrun__c99"
        if m.group(1).startswith("ilk_lrun") : print("symbol", m.group(1))
        continue
    if on:
        body.append(line.split("\t")[-1].strip() if "\t" in line else line)
ops = Counter(l.split()[0] for l in body if l.split())
pk = {k: v for k, v in ops.items() if k.endswith("pd")}
sc = {k: v for k, v in ops.items() if k.endswith("sd")}
print(tier, len(body), "instructions;", "calls", sum(v for k, v in ops.items() if k.startswith("call")))
print("packed:", sorted(pk.items(), key=lambda kv: -kv[1])[:14])
print("scalar:", sorted(sc.items(), key=lambda kv: -kv[1])[:14])
ym = sum(1 for l in body if "ymm" in l)
print("ymm instructions", ym, "xmm instructions", sum(1 for l in body if "xmm" in l and "ymm" not in l))
