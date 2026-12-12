#!/usr/bin/env python3
"""model_gaps: per cell, the Arm encodings its code words use that the Lean model (ilk/lean/test/encodings.txt) does not
decode, with counts; `.inst` words (not in the A64 table either) named by hand. What the proof of each cell must add.

    python3 proto/flight.ilk/ref/model_gaps.py [--out proto/flight.ilk/ref/results/a64/model-gaps.json]"""
import json
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ilk" / "mc"))
import mclist  # noqa: E402

INST = [(0xFFE0FC00, 0x9BC07C00, "UMULH_64_dp_3src"), (0xFFFFFC00, 0xDAC01000, "CLZ_64_dp_1src"),
        (0xFFFFFC00, 0xDAC00000, "RBIT_64_dp_1src"), (0xFF80FC00, 0x0F008400, "SHRN_asimdshf_N"),
        (0xFFFFFC00, 0x9E660000, "FMOV_64D_float2int")]


def main():
    t = tomllib.load(open(ROOT / "ilk/mc/a64.toml", "rb"))
    ops = []
    for e in t["op"]:
        p = e["pat"].replace(" ", "")
        ops.append((e.get("arm", e["name"]), int("".join("1" if c in "01" else "0" for c in p), 2),
                    int("".join(c if c in "01" else "0" for c in p), 2)))
    rows = [(int(m, 16), int(v, 16)) for _, m, v in
            (l.split() for l in (ROOT / "ilk/lean/test/encodings.txt").read_text().splitlines() if l.strip())]
    res = {}
    for c in ("number", "quote", "textrow", "encode"):
        lst = mclist.read_file(ROOT / f"proto/flight.ilk/impl/aarch64/{c}.ilk.a64.htm")
        miss, code = {}, 0
        for w, k in zip(lst.words, lst.kinds):
            if k != "x":
                continue
            code += 1
            if any(w & m == v for m, v in rows):
                continue
            ids = [a for a, m, v in ops if w & m == v] or [n + " (.inst)" for m, v, n in INST if w & m == v] or [f"?{w:08x}"]
            miss[ids[0]] = miss.get(ids[0], 0) + 1
        res[c] = {"code_words": code, "data_words": len(lst.words) - code,
                  "outside_model_words": sum(miss.values()), "outside_model": dict(sorted(miss.items(), key=lambda x: -x[1]))}
    s = json.dumps(res, indent=1)
    if "--out" in sys.argv:
        Path(sys.argv[sys.argv.index("--out") + 1]).write_text(s + "\n")
    for c, r in res.items():
        print(f"{c}: {r['code_words']} code words, {r['outside_model_words']} outside the model, "
              f"{len(r['outside_model'])} encodings")


if __name__ == "__main__":
    main()
