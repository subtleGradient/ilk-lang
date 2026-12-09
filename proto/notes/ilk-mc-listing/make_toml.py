#!/usr/bin/env python3
"""Seed ilk/mc/a64.toml from the prototype table (a64_proto.py + the NAME map of mclist_proto.py), adding the two
columns the viewer needs: `class` (colouring) and `asm` (the conventional Arm spelling, for hover).
One-off: after this the TOML is the source and this script is history. Stdlib only."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a64_proto as a64      # noqa: E402
import mclist_proto as mcl   # noqa: E402

OUT = HERE.parents[2] / "ilk/mc/a64.toml"

CLASS = {}
for n in "add.e sub.e add.r subs.r add.i subs.i subs.iw madd csinv.w".split(): CLASS[n] = "alu"
for n in "orr.r and.i ubfm".split(): CLASS[n] = "logic"
for n in "movz movn.w movz.w movk.w adr".split(): CLASS[n] = "move"
for n in "b b.c cbz ret".split(): CLASS[n] = "branch"
for n in "ldr.wr str.wr ldp.d+ ldp.d stp.d stp.d!".split(): CLASS[n] = "mem"
for n in "add.v sub.v cmeq.v cmge.v cmeq.0 cmge.0 abs.v and.v bic.v orr.v bit.v shl.v".split(): CLASS[n] = "vint"
for n in "dup.g dup.e ins.g movi.s movi.b fmov.v".split(): CLASS[n] = "vmove"
for n in "fadd fsub fmul fdiv fmax fmla fmls fabs fcmlt.0 fcvtzs frintn fsqrt fmla.e fmul.e".split(): CLASS[n] = "vfp"
for n in "ld1 st1 ld1+ st1+ ld1r+".split(): CLASS[n] = "vmem"

V3 = "{d}.{T}, {n}.{T}, {m}.{T}"
V2 = "{d}.{T}, {n}.{T}"
EXT = "{o:ext}"
ASM = {
    "add.e": f"add {{d}}, {{n}}, {{m}}, {EXT} #{{i}}", "sub.e": f"sub {{d}}, {{n}}, {{m}}, {EXT} #{{i}}",
    "add.r": "add {d}, {n}, {m}, {h:shift} #{i}", "subs.r": "subs {d}, {n}, {m}, {h:shift} #{i}",
    "orr.r": "orr {d}, {n}, {m}, {h:shift} #{i}",
    "add.i": "add {d}, {n}, #{i}{h:sh12}", "subs.i": "subs {d}, {n}, #{i}{h:sh12}", "subs.iw": "subs {d}, {n}, #{i}{h:sh12}",
    "and.i": "and {d}, {n}, #{N:bm}", "ubfm": "ubfm {d}, {n}, #{r}, #{k}",
    "movz": "movz {d}, #{i}{h:sh16}", "movz.w": "movz {d}, #{i}{h:sh16}", "movn.w": "movn {d}, #{i}{h:sh16}",
    "movk.w": "movk {d}, #{i}{h:sh16}",
    "madd": "madd {d}, {n}, {m}, {a}", "csinv.w": "csinv {d}, {n}, {m}, {c}",
    "adr": "adr {d}, {A:tgt}", "b": "b {i:tgt}", "b.c": "b.{c} {i:tgt}", "cbz": "cbz {t}, {i:tgt}", "ret": "ret {n}",
    "ldr.wr": "ldr {t}, [{n}, {m}, {o:ext} #{S:x2}]", "str.wr": "str {t}, [{n}, {m}, {o:ext} #{S:x2}]",
    "ldp.d+": "ldp {t}, {a}, [{n}], #{i:x8}", "ldp.d": "ldp {t}, {a}, [{n}, #{i:x8}]",
    "stp.d": "stp {t}, {a}, [{n}, #{i:x8}]", "stp.d!": "stp {t}, {a}, [{n}, #{i:x8}]!",
    "add.v": f"add {V3}", "sub.v": f"sub {V3}", "cmeq.v": f"cmeq {V3}", "cmge.v": f"cmge {V3}",
    "cmeq.0": f"cmeq {V2}, #0", "cmge.0": f"cmge {V2}, #0", "abs.v": f"abs {V2}",
    "and.v": "and {d}.{q:b}, {n}.{q:b}, {m}.{q:b}", "bic.v": "bic {d}.{q:b}, {n}.{q:b}, {m}.{q:b}",
    "orr.v": "orr {d}.{q:b}, {n}.{q:b}, {m}.{q:b}", "bit.v": "bit {d}.{q:b}, {n}.{q:b}, {m}.{q:b}",
    "shl.v": "shl {d}.{i:shT}, {n}.{i:shT}, #{i:shl}",
    "dup.g": "dup {d}.{i:dupT}, {n:wx}", "dup.e": "dup {d}.{i:dupT}, {n}.{i:el}[{i:idx}]",
    "ins.g": "ins {d}.{i:el}[{i:idx}], {n:wx}",
    "movi.s": "movi {d}.{q:s}, #{i}, lsl #{h:x8}", "movi.b": "movi {d}.{q:b}, #{i}", "fmov.v": "fmov {d}.{q:s}, #{i:fp8}",
    "fadd": f"fadd {V3}", "fsub": f"fsub {V3}", "fmul": f"fmul {V3}", "fdiv": f"fdiv {V3}", "fmax": f"fmax {V3}",
    "fmla": f"fmla {V3}", "fmls": f"fmls {V3}", "fabs": f"fabs {V2}", "fcmlt.0": f"fcmlt {V2}, #0.0",
    "fcvtzs": f"fcvtzs {V2}", "frintn": f"frintn {V2}", "fsqrt": f"fsqrt {V2}",
    "fmla.e": "fmla {d}.{T}, {n}.{T}, {M:ve}", "fmul.e": "fmul {d}.{T}, {n}.{T}, {M:ve}",
    "ld1": "ld1 {{t:list}}, [{n}]", "st1": "st1 {{t:list}}, [{n}]",
    "ld1+": "ld1 {{t:list}}, [{n}], {m}", "st1+": "st1 {{t:list}}, [{n}], {m}",
    "ld1r+": "ld1r {{t}.{T}}, [{n}], {m}",
}
assert set(ASM) == {e[0] for e in a64.T} == set(CLASS), set(ASM) ^ {e[0] for e in a64.T}

HEAD = '''# ilk/mc/a64.toml: the A64 encoding table behind the machine-code listings (.ilk.a64.htm).
# Design: proto/notes/ilk-mc-listing-design.md (section 9). Seeded 2026-12-09 from the prototype table
# (proto/notes/ilk-mc-listing/a64_proto.py): the 64 encodings the eight non-AMX aarch64 cells use. The roundtrip task
# extends it; the viewer (ilk/mc/ilk-mc.js) and `ilk` both interpret it with no per-instruction code.
#
# [[op]]  one encoding.
#   name   unique key.
#   op     the listing's op name (the Arm mnemonic of the encoding, `.form` where one mnemonic has several encodings).
#          A shape kind (ARR, FARR, Q, QL) adds a `.shape` suffix.
#   pat    32 bits MSB first: 0/1 fixed, any other letter is a field bit. Spaces are ignored. Entries are disjoint.
#   f      fields in listing order, `letter:KIND`. A KIND is one of [kind.*] below.
#   class  colouring class (viewer only): alu logic move branch mem vint vmove vfp vmem.
#   asm    the conventional spelling for hover: {letter} or {letter:filter}; see ilk-mc.js (`FILTERS`).
# [kind.K] says how a field renders. `bits` lists the pattern letters a multi-letter kind reads (default: its letter).
'''


def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


KINDS = {
    "X": "x register, 31 = zr", "XS": "x register, 31 = sp", "W": "w register, 31 = zr", "WS": "w register, 31 = sp",
    "V": "vector register v0-v31", "D": "scalar d0-d31", "U": "unsigned decimal", "S": "signed decimal",
    "C": "condition code", "VE": "by-element register: letter plus index", "ARR": "vector shape from Q:size",
    "FARR": "vector shape from Q:sz (float)", "Q": "Q only: 64/128", "QL": "Q only: 8b/16b (logical ops)",
    "ADR": "adr target in bytes", "B26": "branch target, imm26 words", "B19": "branch target, imm19 words",
}
out = [HEAD]
for k, d in KINDS.items():
    bits = a64.USES.get(k)
    out.append(f"[kind.{k}]\ndoc = {q(d)}" + (f"\nbits = {q(bits)}" if bits else "") + "\n")
for name, pat, fields in a64.T:
    fl = []
    for l, k in fields:
        if name in ("and.v", "bic.v", "orr.v", "bit.v") and k == "Q":
            k = "QL"
        fl.append(f"{l}:{k}")
    out.append(f'[[op]]\nname = {q(name)}\nop = {q(mcl.NAME.get(name, name))}\npat = {q(pat)}\n'
               f'f = {q(" ".join(fl))}\nclass = {q(CLASS[name])}\nasm = {q(ASM[name])}\n')
if OUT.exists() and "--force" not in sys.argv:
    sys.exit(f"{OUT} exists and has been edited since (aliases, more entries): it is the source now; --force overwrites")
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text("\n".join(out))
print("wrote", OUT)
