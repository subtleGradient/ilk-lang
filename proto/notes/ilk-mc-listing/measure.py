#!/usr/bin/env python3
"""Token and diff measurements for the listing design (proto/notes/ilk-mc-listing-design.md). Reads cells.json
(extract.py). Needs `tiktoken` and `tokenizers` in a scratch venv, and fetches only the public tokenizer files
(o200k_base, cl100k_base, Qwen/Qwen3-0.6B, deepseek-ai/DeepSeek-V3); no repository content leaves the host.
Run it on tosh or cake, not gold:

    tools/ilk-remote tosh --rm -- sh -c 'python3 -m venv /tmp/mcv && /tmp/mcv/bin/pip -q install tiktoken tokenizers \
        && /tmp/mcv/bin/python proto/notes/ilk-mc-listing/measure.py'
"""
import difflib, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a64_proto as a64          # noqa: E402
import mclist_proto as mcl       # noqa: E402

REGK = mcl.REGK
TYPED = {"X": "x", "XS": "x", "W": "w", "WS": "w", "V": "v", "D": "d"}
GREEK = "αβγδεζηθικλμνξοπρστυφχψωϐϑϒϕϖϘϙϚ"
NAMES = [e[0] for e in a64.T]
UNI = "⊞⊟+⊖∨⊕⊝⊜∧≪⇓↓↧↥×⊼⌖→⇢⤵↩⇐⇒⇇⇉⇆ⅴ⊻≡≥≗⊵∣∡⋀⋁⊍⊔⊲⋔⋕⋗⫴⊸⋄⨁⨂⨯⨸⩡⨢⨪∥⩤⌊⌈√⨹⨻⥂⥄⇑⇡⤊"
EMO = "➕➖🟰➗🔀🔁🔂🔃🔄🔅🔆🔇🔈🔉🔊🔋🔌🔍🔎🔏🔐🔑🔒🔓🔔🔕🔖🔗🔘🔙🔚🔛🔜🔝🔞🔟🔠🔡🔢🔣🔤🔥🔦🔧🔨🔩🔪🔫🔬🔭🔮🔯🔰🔱🔲🔳🔴🔵🔶🔷🔸🔹🔺🔻🔼🔽"


def distinct(s):
    out = []
    for ch in s:
        if ch not in out:
            out.append(ch)
    return out


UNI_OPS, EMO_OPS = distinct(UNI), distinct(EMO)
assert len(UNI_OPS) >= len(NAMES) and len(EMO_OPS) >= len(NAMES)


def reg(kind, v, style):
    if style == "bare":
        return str(v)
    if style == "greek":
        return GREEK[v]
    if style == "letter":
        return mcl.LETTERS[v]
    if v == 31 and kind in ("X", "W"):
        return kind.lower() + "zr"
    if v == 31 and kind in ("XS", "WS"):
        return "sp" if kind == "XS" else "wsp"
    return TYPED[kind] + str(v)


def enc_lines(words, kinds, op="ascii", regs="typed", trim=False, glue=False):
    """A candidate rendering built from the encoding fields alone (same label and data rules for all)."""
    lab = mcl.labels(words, kinds)
    out = []
    for i, (w, k) in enumerate(zip(words, kinds)):
        if 4 * i in lab:
            out.append(lab[4 * i] + ":")
        if k == "d":
            out.append(f".w {w:08x}")
            continue
        d = a64.decode(w)
        if d is None:
            out.append(f".i {w:08x}")
            continue
        name, vals = d
        o = {"ascii": name, "named": mcl.opname(name, vals), "uni": UNI_OPS[NAMES.index(name)],
             "emoji": EMO_OPS[NAMES.index(name)]}[op]
        toks, kinds_ = [], []
        for kd, v in vals:
            if kd in ("ARR", "FARR", "Q"):
                s = {"ARR": a64.ARR, "FARR": a64.FARR}.get(kd, {0: "q0", 1: "q1"}).get(v, str(v))
                if op == "named":
                    continue
                if glue:
                    o += "." + s
                else:
                    toks.append(s), kinds_.append(kd)
                continue
            kinds_.append(kd)
            if kd in REGK:
                toks.append(reg(kd, v, regs))
            elif kd == "VE":
                toks.append(f"{reg('V', v[0], regs)}[{v[1]}]")
            elif kd in ("B26", "B19", "ADR"):
                toks.append(lab.get(4 * i + v, f"@{v:+d}"))
            elif kd == "C":
                toks.append(a64.COND[v])
            else:
                toks.append(str(v))
        while trim and toks and toks[-1] == "0" and kinds_[len(toks) - 1] in ("U", "S"):
            toks.pop()
        out.append(" ".join([o] + toks))
    if 4 * len(words) in lab:
        out.append(lab[4 * len(words)] + ":")
    return out


def alias_lines(words, kinds, objlines):
    lab = mcl.labels(words, kinds)
    out = []
    for i, l in enumerate(objlines):
        if 4 * i in lab:
            out.append(lab[4 * i] + ":")
        p = l.split("\t")
        ops = (p[3] if len(p) > 3 else "").split("//")[0].strip()
        m = re.match(r"(.*?)([0-9a-f]+) <[^>]*>$", ops)
        if m:
            ops = m.group(1) + lab.get(int(m.group(2), 16), m.group(2))
        out.append(f"{p[2].strip()} {ops}".strip())
    if 4 * len(words) in lab:
        out.append(lab[4 * len(words)] + ":")
    return out


def candidates(c, name):
    w, k, ol = c["words"], list(c["kinds"]), c["objdump"]
    J = "\n".join
    body = mcl.render(w, k)
    pro = mcl.prologue(str(HERE.parents[1] / "mayaz.ilk/impl/aarch64/x.ilk.a64.htm"), f"ilk_{name}__aarch64")
    return {
        "C0 `objdump -d` text": J(ol),
        "C1 assembler syntax (objdump aliases), labels": J(alias_lines(w, k, ol)),
        "C2 encoding names, typed regs `x6`": J(enc_lines(w, k)),
        "C3 encoding names, bare reg numbers": J(enc_lines(w, k, regs="bare")),
        "C4 Unicode op glyphs, bare regs": J(enc_lines(w, k, "uni", "bare")),
        "C5 emoji op glyphs, bare regs": J(enc_lines(w, k, "emoji", "bare")),
        "C6 Unicode ops, Greek-letter regs": J(enc_lines(w, k, "uni", "greek")),
        "G1 chosen op names `fmla.4s`, typed regs, trailing 0 fields dropped": J(enc_lines(w, k, "named", trim=True)),
        "G2r G1 with one-letter regs": J(enc_lines(w, k, "named", "letter", trim=True)),
        "G3 G1 with Unicode op glyphs": J(enc_lines(w, k, "uni", trim=True, glue=True)),
        "G4 G1 with emoji op glyphs": J(enc_lines(w, k, "emoji", trim=True, glue=True)),
        "**G2 chosen: G2r with `.f` float data**": J(body),
        "W1 G2 as the whole .htm file (prologue, `<ilk-mc>`)": J(pro + body + ["</ilk-mc>"]),
        "W2 G2 with one element per line `<m-i>…</m-i>`": J(pro + [f"<m-i>{l}</m-i>" for l in body] + ["</ilk-mc>"]),
    }


def main():
    import tiktoken
    from tokenizers import Tokenizer
    toks = {"o200k": tiktoken.get_encoding("o200k_base").encode, "cl100k": tiktoken.get_encoding("cl100k_base").encode}
    for col, repo in (("qwen3", "Qwen/Qwen3-0.6B"), ("dsv3", "deepseek-ai/DeepSeek-V3")):
        t = Tokenizer.from_pretrained(repo)
        toks[col] = (lambda t: lambda s: t.encode(s, add_special_tokens=False).ids)(t)
    data = json.loads((HERE / "cells.json").read_text())
    tot: dict = {}
    for n, c in data["cells"].items():
        for cand, text in candidates(c, n).items():
            r = tot.setdefault(cand, {"bytes": 0, "lines": 0, **{t: 0 for t in toks}})
            r["bytes"] += len(text.encode())
            r["lines"] += text.count("\n") + 1
            for t, f in toks.items():
                r[t] += len(f(text))
    diffs = {}
    for n, m in data["mutants"].items():
        a, b = candidates(data["cells"][n], n), candidates(m, n)
        for cand in a:
            d = difflib.unified_diff(a[cand].splitlines(), b[cand].splitlines(), n=0, lineterm="")
            diffs.setdefault(cand, {})[n] = sum(1 for l in d if l[:1] in "+-" and not l.startswith(("+++", "---")))
    base = tot["C0 `objdump -d` text"]["o200k"]
    print("| rendering (8 cells, 671 words) | bytes | lines | o200k | cl100k | Qwen3 | DeepSeek-V3 | o200k vs objdump "
          "| diff lines: +1 insn in bias / expneg |")
    print("|---|--:|--:|--:|--:|--:|--:|--:|--:|")
    for k, v in tot.items():
        print(f"| {k} | {v['bytes']} | {v['lines']} | {v['o200k']} | {v['cl100k']} | {v['qwen3']} | {v['dsv3']} | "
              f"{100 * (v['o200k'] - base) / base:+.0f}% | {diffs[k]['bias']} / {diffs[k]['expneg']} |")


if __name__ == "__main__":
    main()
