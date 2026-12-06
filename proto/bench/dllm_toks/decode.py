#!/usr/bin/env python3
"""Decode gen_proto.py's dumped canvases (out/*.npy) next to the golden answer, to judge prototype text quality.

    python3 -I decode.py [GLOB]          (default: every out/*.npy)
"""
import glob, json, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "dllm")); sys.path.insert(0, str(HERE.parent.parent / "dllm.ilk" / "demo"))
import dllm_paths, _text

tok = _text.Tokenizer()
gens = {json.loads(l)["id"]: json.loads(l) for l in open(dllm_paths.GOLDEN / "generations.jsonl")}
shown = set()
for f in sorted(glob.glob(sys.argv[1] if len(sys.argv) > 1 else str(HERE / "out" / "*.npy"))):
    name = Path(f).stem
    gid = next(g for g in gens if name.startswith(g + "-"))
    g = gens[gid]; P = len(g["prompt_ids"])
    if gid not in shown:
        shown.add(gid)
        print(f"### {gid} — golden\n{tok.decode(_text.answer(g['gen_ids']))!r}\n")
    x = np.load(f)
    print(f"### {name}\n{tok.decode(_text.answer(list(x[P:])))!r}\n")
