#!/usr/bin/env python3
"""ilk: tools for interlinear kernels (.ilk files).

An .ilk file is one store with many readers. A *column* is one cell of work. Each column carries aligned tiers:
  \\in     plain words (the intent holder's)          \\law    the rule a cell must keep (numpy, float64)
  \\ev     evidence kind, domain and tolerance         \\bud    the budget (checked by `ilk bud`)
  \\cap    capability cage (checked by `ilk cap`)      \\c99 \\t8103 ...   machine tiers (one per target)
Every tier marker occupies a fixed 8-character field; continuation lines start with 8 spaces. A machine cell of
`= <tier>` inherits that tier's cell. A cell of `— <reason>` is an explicit gap.

Commands (run with the numpy venv for check/bud):
  ilk.py align   FILE                 every column has every required tier; signatures parse
  ilk.py view    FILE [--tier T]      a lens: one tier's reading of the whole file (default: \\in)
  ilk.py across  FILE SENTENCE        a lens: the sentence's columns side by side, first line of each tier
  ilk.py extract FILE --tier T -o OUT emit one machine tier as a plain .c or .s file
  ilk.py build   FILE                 extract every tier, bind, link build/libmayaz.so
  ilk.py check   FILE [--col C]       glossing checker: every machine cell against its \\law, over its \\ev
  ilk.py cap     FILE                 static cage lint of every \\t8103 cell (objdump)
  ilk.py bud     FILE                 measure every cell's \\bud workload warm; compare with the budget
  ilk.py profile FILE ID...           a lens: time every bound cell inside real decisions (golden item ids)

Binding: a column's symbol `ilk_<col>` is aliased to the best machine cell that PASSED the checker (ledger.json),
in tier order t8103 > c99. A column whose cells have not passed cannot be bound, so the library cannot be built
with an unchecked cell. Exit codes: 0 ok, 1 a check failed, 2 usage or format error.
"""
from __future__ import annotations

import ctypes
import hashlib
import json
import math
import os
import random
import re
import subprocess
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path

MARK = 8                                  # width of the tier-marker field
MACHINE = ["t8103", "c99"]                # binding priority for the CPU driver, most specific first
DEVICE = ["agx"]                          # device tiers: checked against the same laws, used by their own driver
CHECKED = MACHINE + DEVICE
TEXT_TIERS = ["in", "law", "ev", "bud", "cap"]
ALL_TIERS = TEXT_TIERS + MACHINE + DEVICE + ["ane"]
REQUIRED = ["in", "law", "ev", "cap", "c99"]


def die(msg: str, code: int = 2):
    print(f"ilk: {msg}", file=sys.stderr)
    raise SystemExit(code)


# ----------------------------------------------------------------------------------------------- parsing

@dataclass
class Param:
    kind: str            # in | out | io | int
    name: str
    dtype: str = "f32"   # f32 | i32 | f16 (arrays); i64 for int
    dims: list = field(default_factory=list)
    optional: bool = False


@dataclass
class Column:
    name: str
    sentence: str
    sig: list
    ret: str | None
    line: int
    tiers: dict = field(default_factory=dict)   # tier -> text (may be multi-line)

    def cell(self, tier):
        t = self.tiers.get(tier)
        return None if t is None else t.rstrip("\n")


@dataclass
class Program:
    path: Path
    meta: dict
    sentences: dict      # name -> free translation
    columns: list

    def col(self, name):
        for c in self.columns:
            if c.name == name:
                return c
        die(f"no column {name}")


SIG_PARAM = re.compile(r"^(opt\s+)?(in|out|io)\s+(?:(f32|i32|f16)\s+)?([A-Za-z_]\w*)\s*\[([^\]]*)\]$")


def parse_sig(text: str, where: str):
    ret = None
    if "->" in text:
        text, ret = text.rsplit("->", 1)
        ret = ret.strip()
    params = []
    for p in [s.strip() for s in text.split("·") if s.strip()]:
        m = SIG_PARAM.match(p)
        if m:
            params.append(Param(m.group(2), m.group(4), m.group(3) or "f32",
                                [d.strip() for d in m.group(5).split(",")], bool(m.group(1))))
            continue
        m = re.match(r"^int\s+([A-Za-z_]\w*)$", p)
        if m:
            params.append(Param("int", m.group(1), "i64"))
            continue
        m = re.match(r"^ptr\s+([A-Za-z_]\w*)$", p)
        if m:
            params.append(Param("ptr", m.group(1), "ptr"))
            continue
        die(f"{where}: cannot parse parameter '{p}'")
    return params, ret


def parse(path: str | Path) -> Program:
    path = Path(path)
    meta, sentences, columns = {}, {}, []
    sentence, col, tier, last_meta = None, None, None, None
    for n, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.rstrip()
        if not line or (line.startswith("#") and not line.startswith("#!")):
            if tier and col and not line:      # blank lines inside code cells are kept
                col.tiers[tier] += "\n"
            continue
        if line.startswith("#!"):
            continue
        if line.startswith("@"):
            k, _, v = line[1:].partition(" ")
            meta[k.strip()] = v.strip()
            tier, last_meta = None, k.strip()
            continue
        if last_meta and col is None and sentence is None and line[:1].isspace():
            meta[last_meta] += " " + line.strip()
            continue
        if line.startswith("== "):
            sentence = line[3:].strip().removeprefix("sentence").strip()
            sentences[sentence] = ""
            col, tier = None, None
            continue
        if line.startswith("-- "):
            head = line[3:].strip().removeprefix("col").strip()
            name, _, sig = head.partition(":")
            params, ret = parse_sig(sig, f"{path}:{n}")
            col = Column(name.strip(), sentence or "", params, ret, n)
            columns.append(col)
            tier = None
            continue
        if line.startswith("\\"):
            mark = line[1:MARK].strip()
            if mark not in ALL_TIERS:
                die(f"{path}:{n}: unknown tier \\{mark}")
            text = line[MARK:] if len(line) > MARK else ""
            if col is None:
                if mark != "in":
                    die(f"{path}:{n}: only \\in may stand at sentence level")
                sentences[sentence] += text.strip() + " "
                tier = "@sentence"
                continue
            if mark in col.tiers:
                die(f"{path}:{n}: column {col.name} has two \\{mark} tiers")
            col.tiers[mark] = text + "\n"
            tier = mark
            continue
        if line.startswith(" " * MARK) and tier == "@sentence":
            sentences[sentence] += line.strip() + " "
            continue
        if line.startswith(" " * MARK) and col is not None and tier is not None:
            col.tiers[tier] += line[MARK:] + "\n"
            continue
        die(f"{path}:{n}: line belongs to no tier (continuations start with {MARK} spaces)")
    prog = Program(path, meta, sentences, columns)
    for t in MACHINE:
        PRELUDES[t] = "\n".join(c.cell(t) or "" for c in columns if c.name.startswith("_prelude"))
    # a GPU cell depends on the GLSL prelude, the host runtime that launches it, and the generator below
    PRELUDES["agx"] = "\n".join([c.cell("agx") or "" for c in columns if c.name.startswith("_prelude")] +
                                [c.cell("c99") or "" for c in columns if c.name == "_agx_host"] +
                                [hashlib.sha256(AGX_GEN_VERSION.encode()).hexdigest()])
    return prog


def align(prog: Program) -> list[str]:
    errs = []
    seen = set()
    for c in prog.columns:
        if c.name in seen:
            errs.append(f"column {c.name} defined twice")
        seen.add(c.name)
        if c.name.startswith("_"):
            continue
        for t in REQUIRED:
            if t not in c.tiers:
                errs.append(f"column {c.name} (line {c.line}): missing \\{t}")
        for t in MACHINE:
            cell = c.cell(t)
            if cell and cell.strip().startswith("="):
                src = cell.strip()[1:].strip()
                if src not in MACHINE or src == t or not c.cell(src):
                    errs.append(f"column {c.name}: \\{t} inherits from a missing tier '{src}'")
        if len([p for p in c.sig]) > 8 and c.cell("t8103") and not c.cell("t8103").strip().startswith(("=", "—")):
            pass  # more than 8 params is allowed: the rest arrive on the stack (AAPCS64)
    return errs


# ----------------------------------------------------------------------------------------------- lenses

def lens(prog: Program, tier: str) -> str:
    out = []
    for s, free in prog.sentences.items():
        out.append(f"== {s}" + (f"\n   {free.strip()}" if free.strip() and tier == "in" else ""))
        for c in prog.columns:
            if c.sentence != s or c.name.startswith("_"):
                continue
            cell = c.cell(tier)
            if cell is None:
                continue
            body = cell.strip("\n")
            out.append(f"-- {c.name}\n" + "\n".join("   " + l for l in body.splitlines()))
    return "\n".join(out)


def across(prog: Program, sentence: str, width: int = 26) -> str:
    cols = [c for c in prog.columns if c.sentence == sentence and not c.name.startswith("_")]
    if not cols:
        die(f"no sentence {sentence}")
    def first(c, t):
        cell = c.cell(t)
        if cell is None:
            return ""
        lines = [l.strip() for l in cell.splitlines() if l.strip() and not l.strip().startswith(("//", ";", "/*"))]
        s = lines[0] if lines else ""
        return (s[: width - 1] + "…") if len(s) > width else s
    rows = []
    for t in ["in", "law"] + MACHINE + ["ev", "bud", "cap", "ane"]:
        if any(c.cell(t) is not None for c in cols):
            rows.append(f"\\{t:<6} " + " | ".join(f"{first(c, t):<{width}}" for c in cols))
    head = "        " + " | ".join(f"{c.name:<{width}}" for c in cols)
    return head + "\n" + "\n".join(rows)


# ----------------------------------------------------------------------------------------------- extraction

CTYPE = {"f32": "float", "i32": "int32_t", "f16": "_Float16"}


def c_params(c: Column) -> str:
    ps = []
    for p in c.sig:
        if p.kind == "int":
            ps.append(f"long {p.name}")
        elif p.kind == "ptr":
            ps.append(f"void *{p.name}")
        else:
            const = "const " if p.kind == "in" else ""
            ps.append(f"{const}{CTYPE[p.dtype]} *{p.name}")
    return ", ".join(ps) or "void"


def c_ret(c: Column) -> str:
    return {"long": "long", None: "void", "int": "int"}.get(c.ret, c.ret)


def extract(prog: Program, tier: str) -> str:
    out = [f"/* generated by ilk from {prog.path.name}: tier {tier}. Do not edit; edit the .ilk store. */"]
    if tier == "c99":
        for c in prog.columns:
            cell = c.cell("c99")
            if c.name.startswith("_prelude") and cell:
                out.append(cell)
        for c in prog.columns:                       # prototypes of the bound names, for calls between cells
            if not c.name.startswith("_"):
                out.append(f"{c_ret(c)} ilk_{c.name}({c_params(c)});")
        agx_cols = [c for c in prog.columns if not c.name.startswith("_") and resolve(c, "agx") == "agx"]
        for c in prog.columns:
            if c.name == "_agx_host" and c.cell("c99"):
                out.append(f"\n/* _agx_host (line {c.line}): the GPU runtime, verbatim */\n{c.cell('c99')}")
                for a in agx_cols:
                    out.append(agx_rec_proto(a) + ";")
        for c in prog.columns:
            cell = c.cell("c99")
            if c.name.startswith("_") or not cell or cell.strip().startswith(("=", "—")):
                continue
            out.append(f"\n/* column {c.name} (line {c.line}) */\n{c_ret(c)} ilk_{c.name}__c99({c_params(c)})\n{{\n{cell}\n}}")
        if any(c.name == "_agx_host" for c in prog.columns):
            out.append(agx_generate(prog, agx_cols))
        for c in prog.columns:
            cell = c.cell("c99")
            if c.name.startswith("_") and not c.name.startswith("_prelude") and c.name != "_agx_host" and cell:
                out.append(f"\n/* {c.name} (line {c.line}): verbatim, not a cell */\n{cell}")
        return "\n".join(out) + "\n"
    if tier == "t8103":
        out.append(".text")
        for c in prog.columns:
            cell = c.cell("t8103")
            if c.name.startswith("_") and cell:
                out.append(cell)
        for c in prog.columns:
            cell = c.cell("t8103")
            if c.name.startswith("_") or not cell or cell.strip().startswith(("=", "—")):
                continue
            sym = f"ilk_{c.name}__t8103"
            out.append(f"\n// column {c.name} (line {c.line})\n.globl {sym}\n.type {sym}, %function\n.p2align 6\n{sym}:\n{cell}\n.size {sym}, .-{sym}")
        return "\n".join(out) + "\n"
    die(f"cannot extract tier {tier}")


# ----------------------------------------------------------------------------------------------- the GPU tier (agx)

AGX_GEN_VERSION = "agx-gen 2: bda push constants, readonly inputs (RF32, RI32, RV4), has_ flags, canary-guarded sync wrappers"
GLSLC = ["glslc", "-O", "--target-env=vulkan1.3"]


def agx_header(c: Column):
    """first line of an \\agx cell: `grid gx, gy, gz · local lx, ly, lz` (C expressions over the int params)"""
    lines = c.cell("agx").split("\n")
    m = re.match(r"\s*grid\s+(.+?)\s*·\s*local\s+(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*$", lines[0])
    if not m:
        die(f"column {c.name}: the first \\agx line must be `grid gx, gy, gz · local lx, ly, lz`")
    grid = [g.strip() for g in m.group(1).split(",")]
    if len(grid) != 3:
        die(f"column {c.name}: grid needs three expressions")
    body = "\n".join(lines[1:])
    top, _, main = body.partition("// main") if "// main" in body else ("", "", body)
    return grid, (m.group(2), m.group(3), m.group(4)), top, main


def agx_glsl(prog, c: Column) -> str:
    grid, local, top, main = agx_header(c)
    arrays = [p for p in c.sig if p.kind not in ("int", "ptr")]
    ints = [p for p in c.sig if p.kind == "int"]
    opts = [p for p in arrays if p.optional]
    g = ["#version 450",
         "#extension GL_EXT_buffer_reference : require",
         "#extension GL_EXT_shader_explicit_arithmetic_types_int64 : require",
         "#extension GL_KHR_cooperative_matrix : enable",
         "#extension GL_KHR_memory_scope_semantics : enable",
         "#extension GL_KHR_shader_subgroup_basic : enable",
         f"layout(local_size_x = {local[0]}, local_size_y = {local[1]}, local_size_z = {local[2]}) in;",
         "layout(buffer_reference, std430, buffer_reference_align = 4) buffer F32 { float v[]; };",
         "layout(buffer_reference, std430, buffer_reference_align = 4) readonly buffer RF32 { float v[]; };",
         "layout(buffer_reference, std430, buffer_reference_align = 4) buffer I32 { int v[]; };",
         "layout(buffer_reference, std430, buffer_reference_align = 4) readonly buffer RI32 { int v[]; };",
         "layout(buffer_reference, std430, buffer_reference_align = 16) readonly buffer RV4 { vec4 v; };",
         "layout(push_constant) uniform PC {"]
    for p in arrays:
        t = ("R" if p.kind == "in" else "") + ("I32" if p.dtype == "i32" else "F32")
        g.append(f"  {t} {p.name}_;")
    for p in ints:
        g.append(f"  int {p.name}_;")
    for p in opts:
        g.append(f"  int has_{p.name}_;")
    g.append("} pc;")
    names = {p.name: f"pc.{p.name}_.v" for p in arrays}
    names.update({p.name: f"pc.{p.name}_" for p in ints})
    names.update({f"has_{p.name}": f"pc.has_{p.name}_" for p in opts})

    def sub(text):          # $name -> the push-constant field (macros would break swizzles such as .x)
        def one(m):
            if m.group(1) not in names:
                die(f"column {c.name}: \\agx refers to ${m.group(1)}, which is not in the signature")
            return names[m.group(1)]
        return re.sub(r"\$([A-Za-z_]\w*)", one, text)
    for pre in prog.columns:
        if pre.name.startswith("_prelude") and pre.cell("agx"):
            g.append(pre.cell("agx"))
    g.append(sub(top))
    g.append("void main() {")
    g.append(sub(main))
    g.append("}")
    return "\n".join(g) + "\n"


def agx_rec_proto(c: Column) -> str:
    ps = ["agx_cmd *k"] + [f"uint64_t {p.name}" for p in c.sig if p.kind not in ("int", "ptr")] + \
         [f"long {p.name}" for p in c.sig if p.kind == "int"]
    return f"void ilk_rec_{c.name}({', '.join(ps)})"


def agx_generate(prog, cols) -> str:
    """SPIR-V for every \\agx cell (glslc), a recorder ilk_rec_<col> per cell (push constants + dispatch, for
    drivers), and a synchronous wrapper ilk_<col>__agx with the column's C ABI (for the checker): it copies the
    arrays into canary-guarded GPU buffers, runs the cell, and copies out/io arrays back."""
    bd = build_dir(prog) / "agx"
    bd.mkdir(exist_ok=True)
    out = ["\n/* ---- generated: the agx tier ---- */"]
    for idx, c in enumerate(cols):
        src = agx_glsl(prog, c)
        (bd / f"{c.name}.comp").write_text(src)
        r = subprocess.run(GLSLC + ["-o", str(bd / f"{c.name}.spv"), str(bd / f"{c.name}.comp")],
                           capture_output=True, text=True)
        if r.returncode:
            print(r.stderr[-3000:], file=sys.stderr)
            die(f"glslc failed on column {c.name} (build/agx/{c.name}.comp)", 1)
        words = (bd / f"{c.name}.spv").read_bytes()
        arr = ", ".join(f"0x{int.from_bytes(words[i:i + 4], 'little'):08x}u" for i in range(0, len(words), 4))
        out.append(f"static const uint32_t ilk_spv_{c.name}[] = {{ {arr} }};")
    out.append(f"enum {{ {', '.join(f'ILK_AGX_{c.name.upper()} = {i}' for i, c in enumerate(cols))}, ILK_AGX_N = {len(cols)} }};")
    out.append("const uint32_t *ilk_agx_spv[] = { " + ", ".join(f"ilk_spv_{c.name}" for c in cols) + " };")
    out.append("const size_t ilk_agx_spv_bytes[] = { " + ", ".join(f"sizeof ilk_spv_{c.name}" for c in cols) + " };")
    out.append("const char *ilk_agx_names[] = { " + ", ".join(f'"{c.name}"' for c in cols) + " };")
    out.append("const int ilk_agx_count = ILK_AGX_N;")
    for c in cols:
        grid, _, _, _ = agx_header(c)
        arrays = [p for p in c.sig if p.kind not in ("int", "ptr")]
        ints = [p for p in c.sig if p.kind == "int"]
        opts = [p for p in arrays if p.optional]
        fields = [f"uint64_t {p.name};" for p in arrays] + [f"int32_t {p.name};" for p in ints] + \
                 [f"int32_t has_{p.name};" for p in opts]
        init = [p.name for p in arrays] + [f"(int32_t){p.name}" for p in ints] + [f"{p.name} != 0" for p in opts]
        out.append(f"{agx_rec_proto(c)} {{\n  struct {{ {' '.join(fields)} }} pc = {{ {', '.join(init)} }};\n"
                   f"  agx_dispatch(k, ILK_AGX_{c.name.upper()}, &pc, sizeof pc, (uint32_t)({grid[0]}), (uint32_t)({grid[1]}), (uint32_t)({grid[2]}));\n}}")
        # the synchronous wrapper with the column's ABI
        w = [f"{c_ret(c)} ilk_{c.name}__agx({c_params(c)}) {{", "  agx_ctx *ilk__g = agx_default();",
             f"  agx_tmp ilk__t[{max(len(arrays), 1)}]; int ilk__n = 0;"]
        for i, p in enumerate(arrays):
            size = " * ".join(f"(size_t)({d.replace('//', '/')})" for d in p.dims) + " * 4"
            alias = " else ".join(f"if ((const void *){p.name} == (const void *){q.name}) ilk__t[{i}] = ilk__t[{j}];"
                                  for j, q in enumerate(arrays[:i]))
            w.append(f"  {{ {alias + ' else ' if alias else ''}agx_tmp_in(ilk__g, &ilk__t[{i}], {p.name}, {size}, 1); ilk__n = {i + 1}; }}")   # outputs too: an alias (Z0 = C) reads them
        args = ", ".join([f"ilk__t[{i}].addr" for i in range(len(arrays))] + [p.name for p in ints])
        w.append(f"  agx_cmd *ilk__k = agx_begin(ilk__g);\n  ilk_rec_{c.name}(ilk__k{', ' + args if args else ''});\n  agx_submit_wait(ilk__k);")
        for i, p in enumerate(arrays):
            if p.kind in ("out", "io"):
                w.append(f"  agx_tmp_out(&ilk__t[{i}], (void *){p.name});")
        w.append(f"  int ilk__dup[{max(len(arrays), 1)}] = {{0}};")       # mark aliases first, then free each buffer once
        w.append("  for (int ilk__i = 0; ilk__i < ilk__n; ilk__i++) for (int ilk__j = 0; ilk__j < ilk__i; ilk__j++) "
                 "if (ilk__t[ilk__i].owned && ilk__t[ilk__j].b.buf == ilk__t[ilk__i].b.buf) ilk__dup[ilk__i] = 1;")
        w.append("  for (int ilk__i = 0; ilk__i < ilk__n; ilk__i++) if (!ilk__dup[ilk__i]) agx_tmp_free(ilk__g, &ilk__t[ilk__i]);")
        w.append("}")
        out.append("\n".join(w))
    return "\n".join(out)


# ----------------------------------------------------------------------------------------------- ledger and build

HERE = Path(__file__).resolve().parent
VK_INCLUDE = HERE.parent / "third_party" / "vulkan-headers-1.4.363" / "include"


def build_dir(prog):
    d = prog.path.parent / "build"
    d.mkdir(exist_ok=True)
    return d


def ledger_path(prog):
    return prog.path.parent / "ledger.json"


def load_ledger(prog):
    p = ledger_path(prog)
    return json.loads(p.read_text()) if p.exists() else {"cells": {}, "history": []}


def save_ledger(prog, led):
    ledger_path(prog).write_text(json.dumps(led, indent=1, ensure_ascii=False) + "\n")


PRELUDES: dict = {}


def cell_hash(c: Column, tier: str) -> str:
    """A cell's identity: its law, evidence, cage and machine text, plus that tier's _prelude (shared macros).
    Any edit to any of them invalidates the cell's PASS."""
    h = hashlib.sha256()
    h.update(PRELUDES.get(tier, "").encode())
    for t in ("law", "ev", "cap", tier):
        h.update((t + "\0" + (c.cell(t) or "") + "\0").encode())
    h.update(json.dumps([p.__dict__ for p in c.sig]).encode())
    return h.hexdigest()[:16]


def resolve(c: Column, tier: str) -> str | None:
    """Which tier's text actually implements this column on `tier` (following `= other`)."""
    cell = c.cell(tier)
    if cell is None or cell.strip().startswith("—"):
        return None
    if cell.strip().startswith("="):
        return cell.strip()[1:].strip()
    return tier


def binding(prog, led) -> dict:
    """column -> implementing tier, only among cells that passed the checker at their current hash."""
    bind = {}
    for c in prog.columns:
        if c.name.startswith("_"):
            continue
        for t in MACHINE:
            impl = resolve(c, t)
            if impl is None:
                continue
            rec = led["cells"].get(f"{c.name}/{impl}")
            if rec and rec.get("status") == "pass" and rec.get("hash") == cell_hash(c, impl):
                bind[c.name] = impl
                break
    return bind


def write_profile_build(prog, bind: dict):
    """A measurement-only lens over the binding: ilk_<col> becomes a wrapper that times the bound cell."""
    bd = build_dir(prog)
    c_src = extract(prog, "c99") + "\n#include <time.h>\n/* profile lens: not a shipped build */\n"
    names = [c.name for c in prog.columns if not c.name.startswith("_")]
    c_src += f"double ilk_prof_ns[{len(names)}]; long ilk_prof_calls[{len(names)}];\n"
    c_src += "static inline double ilk_now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e9 + t.tv_nsec; }\n"
    for i, c in enumerate(c for c in prog.columns if not c.name.startswith("_")):
        impl = bind[c.name]
        args = ", ".join(p.name for p in c.sig)
        decl = f"{c_ret(c)} ilk_{c.name}__{impl}({c_params(c)});\n" if impl != "c99" else ""
        ret = "" if c_ret(c) == "void" else f"{c_ret(c)} r = "
        tail = "" if c_ret(c) == "void" else " return r;"
        c_src += (decl + f"{c_ret(c)} ilk_{c.name}({c_params(c)}) {{ double t = ilk_now(); {ret}ilk_{c.name}__{impl}({args}); "
                  f"ilk_prof_ns[{i}] += ilk_now() - t; ilk_prof_calls[{i}]++;{tail} }}\n")
    (bd / "prof.c").write_text(c_src)
    (bd / "prof_t8103.s").write_text(extract(prog, "t8103"))
    lib = bd / "libmayaz_prof.so"
    cmd = ["gcc", "-O2", "-march=armv8.4-a+fp16", "-ffp-contract=off", "-fno-math-errno", "-shared", "-fPIC",
           f"-I{VK_INCLUDE}", "-o", str(lib), str(bd / "prof.c"), str(bd / "prof_t8103.s"), "-lm", "-lvulkan"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-3000:], file=sys.stderr)
        die("profile build failed", 1)
    return lib, names


def cmd_profile(prog, ids):
    import numpy as np
    led = load_ledger(prog)
    bind = binding(prog, led)
    lib_path, names = write_profile_build(prog, bind)
    lib = ctypes.CDLL(str(lib_path))
    sys.path.insert(0, str(prog.path.parent))
    import mayaz_ctypes as mz
    items = {json.loads(l)["id"]: json.loads(l) for l in (prog.path.parent / "golden" / "items.jsonl").read_text().splitlines()}
    m = mz.Model(lib, prog.path.parent / "golden" / "weights.f32", symbol="ilk_decide")
    ns = (ctypes.c_double * len(names)).in_dll(lib, "ilk_prof_ns")
    calls = (ctypes.c_long * len(names)).in_dll(lib, "ilk_prof_calls")
    for ident in ids:
        it = items[ident]
        for _ in range(3):
            m.logits(it)
        for i in range(len(names)):
            ns[i], calls[i] = 0.0, 0
        reps = 10
        for _ in range(reps):
            m.logits(it)
        tot = ns[names.index("decide")] / reps
        print(f"{ident}: {it['n']} tokens, {it['k']} options · decide {tot / 1000:.1f} µs per call (in C)")
        rows = sorted(((ns[i] / reps, calls[i] // reps, names[i]) for i in range(len(names)) if names[i] != "decide"), reverse=True)
        for t, n, name in rows:
            if n:
                print(f"   {name:12s} {bind[name]:6s} {n:4d} calls {t / 1000:9.1f} µs  {100 * t / tot:5.1f}%")
        rest = tot - sum(r[0] for r in rows)
        print(f"   {'(driver)':12s} {'':6s} {'':4s}       {rest / 1000:9.1f} µs  {100 * rest / tot:5.1f}%")
    m.close()
    return 0


def write_build(prog, bind: dict | None):
    """Extract every tier; the binding lives beside each bound cell (an alias must share its target's unit)."""
    bd = build_dir(prog)
    full = {c.name: (bind or {}).get(c.name) or "c99" for c in prog.columns if not c.name.startswith("_")}
    c_src = extract(prog, "c99") + "\n/* the binding: each column's name aliases its checked cell */\n"
    s_src = extract(prog, "t8103") + "\n// the binding\n"
    for c in prog.columns:
        if c.name.startswith("_"):
            continue
        if full[c.name] == "c99":
            c_src += f'{c_ret(c)} ilk_{c.name}({c_params(c)}) __attribute__((alias("ilk_{c.name}__c99")));\n'
        else:
            s_src += f".globl ilk_{c.name}\n.set ilk_{c.name}, ilk_{c.name}__{full[c.name]}\n"
    (bd / "c99.c").write_text(c_src)
    (bd / "t8103.s").write_text(s_src)
    (bd / "binding.json").write_text(json.dumps(full, indent=1) + "\n")
    lib = bd / "libmayaz.so"
    cmd = ["gcc", "-O2", "-march=armv8.4-a+fp16", "-ffp-contract=off", "-fno-math-errno", "-shared", "-fPIC",
           f"-I{VK_INCLUDE}", "-o", str(lib), str(bd / "c99.c"), str(bd / "t8103.s"), "-lm", "-lvulkan"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-4000:], file=sys.stderr)
        die("build failed", 1)
    return lib


def cmd_build(prog):
    led = load_ledger(prog)
    bind = binding(prog, led)
    missing = [c.name for c in prog.columns if not c.name.startswith("_") and c.name not in bind]
    if missing:
        die(f"refusing to bind: no checked cell for {', '.join(missing)} (run `ilk check`)", 1)
    for c in prog.columns:                     # a driver's end-to-end PASS holds only under the binding it ran with
        rec = led["cells"].get(f"{c.name}/{bind.get(c.name)}", {})
        stale = [n for n, h in rec.get("agx", {}).items()
                 if h != cell_hash(prog.col(n), "agx") or led["cells"].get(f"{n}/agx", {}).get("status") != "pass"]
        if stale:
            die(f"refusing to bind: {c.name}'s end-to-end evidence used GPU cells that changed or have not passed: "
                f"{', '.join(stale)}", 1)
        if "binding" in rec and rec["binding"] != {k: v for k, v in sorted(bind.items())}:
            diff = sorted(k for k in bind if rec["binding"].get(k) != bind[k])
            die(f"refusing to bind: {c.name}'s end-to-end evidence ran under another binding ({', '.join(diff)} differ); "
                f"run `ilk check --col {c.name}` after the cells pass", 1)
    lib = write_build(prog, bind)
    print(f"built {lib}")
    for c in prog.columns:
        if not c.name.startswith("_"):
            print(f"  ilk_{c.name:14s} <- {bind[c.name]}")
    return bind


# ----------------------------------------------------------------------------------------------- the glossing checker

def ceil32(x):
    return (int(x) + 31) // 32 * 32


class Arr:
    """A 128-byte-aligned numpy buffer with canary guards on both sides."""
    GUARD = 64

    def __init__(self, shape, dtype, rng=None, dist=None, fill=None):
        import numpy as np
        self.np = np
        n = int(np.prod(shape)) if shape else 1
        item = np.dtype(dtype).itemsize
        raw = np.empty(n * item + 2 * self.GUARD * item + 256, np.uint8)
        off = (-raw.ctypes.data - self.GUARD * item) % 128
        self.full = raw[off: off + (n + 2 * self.GUARD) * item].view(dtype)
        self.full[:] = self.canary()
        self.a = self.full[self.GUARD: self.GUARD + n].reshape(shape)
        if fill is not None:
            self.a[...] = fill
        if dist is not None:
            self.a[...] = dist(rng, self.a.shape).astype(dtype)

    def canary(self):
        return -7.25e33 if self.full.dtype.kind == "f" else -0x5A5A5A5

    def ptr(self):
        return ctypes.c_void_p(self.a.ctypes.data)

    def guards_ok(self):
        g = self.GUARD
        return bool((self.full[:g] == self.canary()).all() and (self.full[-g:] == self.canary()).all())


def law_namespace():
    import numpy as np
    sys.path.insert(0, str(HERE.parent / "ref"))
    import spec  # the executable spec: the same functions the golden set was checked with

    def ln0(x, g, b=None, eps=1e-5):
        mu = x.mean(0, keepdims=True)
        var = ((x - mu) ** 2).mean(0, keepdims=True)
        y = (x - mu) / np.sqrt(var + eps) * g[:, None]
        return y + b[:, None] if b is not None else y

    try:
        from scipy.special import erfc as _erfc
    except ImportError:  # pragma: no cover
        _erfc = None

    def gelu(x):
        """0.5 x (1 + erf(x/sqrt2)), written as 0.5 x erfc(-x/sqrt2) so the law keeps relative accuracy in the
        negative tail (in float64, 1 + erf rounds to 0 below x = -8.37)"""
        x = np.asarray(x, np.float64)
        if _erfc is not None:
            return 0.5 * x * _erfc(-x / np.sqrt(2.0))
        return spec.gelu(x)

    def softmax0(s):
        s = s - s.max(0, keepdims=True)
        e = np.exp(s)
        return e / e.sum(0, keepdims=True)

    def rope_rows(x, cos, sin, heads):
        """x: [heads*64, L] feature-major; cos, sin: [32, L]. Rotate-half per head."""
        y = x.copy()
        for h in range(heads):
            a, b = x[h * 64: h * 64 + 32], x[h * 64 + 32: h * 64 + 64]
            y[h * 64: h * 64 + 32] = a * cos - b * sin
            y[h * 64 + 32: h * 64 + 64] = b * cos + a * sin
        return y

    def mask_bias(pos, seg, L, Lp, local):
        """[Lp, Lp] additive bias: 0 where allowed, -inf elsewhere; pad tokens see only themselves."""
        p = np.zeros(Lp, np.int64); s = np.full(Lp, -1, np.int64)
        p[:L], s[:L] = pos[:L], seg[:L]
        g, l = spec.masks(p, s)
        m = l if local else g
        return np.where(m, 0.0, -np.inf)

    def blk(A, K, N, ld, b):
        """the K x N matrix held in 32-wide blocks: element (k, j) at j//32*b + k*ld + j%32"""
        A = np.asarray(A).ravel()
        out = np.empty((K, N), np.float64)
        k = np.arange(K)[:, None] * ld + np.arange(32)[None, :]
        for j0 in range(0, N, 32):
            w = min(32, N - j0)
            out[:, j0:j0 + w] = A[(j0 // 32) * b + k][:, :w]
        return out

    return dict(np=np, spec=spec, ln0=ln0, blk=blk, gelu=gelu, softmax0=softmax0, rope_rows=rope_rows, mask_bias=mask_bias,
                ceil32=ceil32, inf=np.inf, null=None)


DIST = {
    "N": lambda mu, sd: (lambda rng, shp: rng.normal(mu, sd, shp)),
    "U": lambda lo, hi: (lambda rng, shp: rng.uniform(lo, hi, shp)),
    "ints": lambda lo, hi: (lambda rng, shp: rng.integers(lo, hi + 1, shp)),
    # normal, with a fraction p of entries set to -inf; row 0 stays finite so every column has a maximum
    "Nmask": lambda mu, sd, p: (lambda rng, shp: _nmask(rng, shp, mu, sd, p)),
}


def _nmask(rng, shp, mu, sd, p):
    import numpy as np
    x = rng.normal(mu, sd, shp)
    x[rng.uniform(0, 1, shp) < p] = -np.inf
    x[0] = rng.normal(mu, sd, shp[1:])
    return x


def parse_ev(text: str):
    """`rand N: a ∈ {..}; b = expr; x ~ N(0,1); Z0 ∈ {null, rand, =C} · tol abs A, rel R` (one or more lines)."""
    specs = []
    for line in [l.strip() for l in text.splitlines() if l.strip()]:
        kind, _, rest = line.partition(":")
        kind = kind.strip()
        dom, _, tol = rest.partition("· tol")
        t = {"abs": 0.0, "rel": 0.0}
        for part in tol.split(","):
            part = part.strip()
            if part:
                k, v = part.split()
                t[k] = float(v)
        specs.append({"kind": kind, "domain": [d.strip() for d in dom.split(";") if d.strip()], "tol": t, "line": line})
    return specs


def run_cell(lib, c: Column, impl: str, ev: dict, ns: dict, seed: int, verbose=False):
    """One evidence line: returns (cases, worst excess, failures list)."""
    import numpy as np
    kind = ev["kind"]
    m = re.match(r"rand\s+(\d+)", kind)
    if not m:
        return 0, 0.0, [f"evidence kind '{kind}' is not run by the cell checker"]
    n_cases = int(m.group(1))
    rng = np.random.default_rng(seed)
    pyr = random.Random(seed)
    enum, derived, dists, arrsrc = {}, [], {}, {}
    for d in ev["domain"]:
        if "∈" in d:
            k, v = d.split("∈")
            items = [x.strip() for x in v.strip().strip("{}").split(",")]
            k = k.strip()
            if any(p.name == k and p.kind != "int" for p in c.sig):
                arrsrc[k] = items
            else:
                enum[k] = [eval(x, {}, dict(ns)) for x in items]
        elif "~" in d:
            k, v = d.split("~")
            fn, args = re.match(r"(\w+)\((.*)\)", v.strip()).groups()
            dists[k.strip()] = DIST[fn](*[float(a) for a in args.split(",")])
        elif "=" in d:
            k, v = d.split("=", 1)
            derived.append((k.strip(), v.strip()))
        else:
            return 0, 0.0, [f"cannot parse domain item '{d}'"]
    fn = getattr(lib, f"ilk_{c.name}__{impl}")
    fn.restype = ctypes.c_long if c.ret == "long" else None
    laws = []
    for eq in [l.strip() for l in c.cell("law").splitlines() if l.strip()]:
        lhs, _, rhs = eq.partition("=")
        laws.append((lhs.strip(), rhs.strip()))
    worst, fails = -math.inf, []
    lists = dict(enum)
    lists.update({k: v for k, v in arrsrc.items()})
    size = 1
    for v in lists.values():
        size *= len(v)
    if size <= n_cases:                         # small domain: run all of it (counsel F22, F23)
        import itertools
        keys = list(lists)
        plan = [dict(zip(keys, combo)) for combo in itertools.product(*(lists[k] for k in keys))]
    else:                                       # large domain: each list cycles in its own shuffled order
        orders = {k: pyr.sample(v, len(v)) for k, v in lists.items()}
        plan = [{k: orders[k][i % len(orders[k])] for k in lists} for i in range(n_cases)]
    n_cases = len(plan)
    for case in range(n_cases):
        ints = {k: plan[case][k] for k in enum}
        env = dict(ns, **ints)
        for k, v in derived:
            ints[k] = env[k] = eval(v, {}, env)
        arrs, args, before, aliases = {}, [], {}, set()
        for p in c.sig:
            if p.kind == "int":
                args.append(ctypes.c_long(int(ints[p.name])))
                continue
            choice = plan[case][p.name] if p.name in arrsrc else "rand"
            if choice == "null":
                arrs[p.name] = None
                args.append(ctypes.c_void_p(0))
                continue
            if choice.startswith("="):
                tgt_arr = arrs[choice[1:]]
                tgt_arr.a[...] = dists.get(p.name, DIST["N"](0, 1))(rng, tgt_arr.a.shape)
                arrs[p.name] = tgt_arr
                aliases.add(p.name)
                args.append(tgt_arr.ptr())
                continue
            shape = tuple(int(eval(d, {}, env)) for d in p.dims)
            dt = {"f32": np.float32, "i32": np.int32, "f16": np.float16}[p.dtype]
            if p.kind == "out":
                a = Arr(shape, dt, fill=np.nan if dt != np.int32 else -1)
            else:
                a = Arr(shape, dt, rng, dists.get(p.name, DIST["N"](0, 1)))
            arrs[p.name] = a
            args.append(a.ptr())
        for k, a in arrs.items():
            if a is not None:
                before[k] = a.a.copy()
        viol0 = ctypes.c_long.in_dll(lib, "agx_guard_violations").value if impl == "agx" else 0
        ret = fn(*args)
        if impl == "agx" and ctypes.c_long.in_dll(lib, "agx_guard_violations").value != viol0:
            fails.append(f"case {case} {ints}: the GPU cell wrote outside a buffer (canary)")
        lenv = dict(env)
        for k, a in arrs.items():
            lenv[k] = None if a is None else (before[k].astype(np.float64) if before[k].dtype.kind == "f" else before[k].astype(np.int64))
        lenv["ret"] = ret
        for lhs, rhs in laws:
            try:
                want = np.asarray(eval(rhs, {}, lenv), np.float64)
            except Exception as e:  # noqa: BLE001
                return case, worst, [f"law '{lhs} = {rhs}' did not evaluate: {e!r}"]
            name = re.match(r"[A-Za-z_]\w*", lhs).group(0)
            got = np.asarray(eval(lhs, {}, dict(lenv, **{name: arrs[name].a.astype(np.float64)})), np.float64)
            with np.errstate(invalid="ignore"):
                tol = ev["tol"]["abs"] + ev["tol"]["rel"] * np.where(np.isfinite(want), np.abs(want), 0.0)
                err = np.abs(got - want)
                ok = (err <= tol) | ((got == want) & np.isinf(want))
            with np.errstate(invalid="ignore"):
                margin = np.where(np.isfinite(err), err - tol, np.where(ok, -np.inf, np.inf))
            worst = max(worst, float(margin.max()) if margin.size else -np.inf)
            if not ok.all():
                idx = tuple(int(i) for i in np.argwhere(~ok)[0])
                fails.append(f"case {case} {ints}: {lhs}: {int((~ok).sum())}/{ok.size} out of tolerance; first at "
                             f"{idx} got {got[idx]!r} want {want[idx]!r}")
        for k, a in arrs.items():
            if a is None:
                continue
            if not a.guards_ok():
                fails.append(f"case {case} {ints}: wrote outside {k}")
            p = next(p for p in c.sig if p.name == k)
            if p.kind == "in" and k not in aliases and not np.array_equal(a.a, before[k], equal_nan=True):
                fails.append(f"case {case} {ints}: modified input {k}")
        if fails:
            break
    return n_cases, worst, fails


def run_exh(lib, c: Column, impl: str, ev: dict, ns: dict):
    """`exh f32 [lo, hi]` (or `exh f32 finite`): every float32 in the range, through a unary cell
    `out y[n] · in x[n] · int n`. Returns (count, worst excess over tol, fails, stats)."""
    import numpy as np
    dom = " ".join([ev["kind"]] + ev["domain"])
    m = re.search(r"\[([^,\]]+),\s*([^\]]+)\]", dom)
    lo, hi = (float(m.group(1)), float(m.group(2))) if m else (-np.inf, np.inf)
    fn = getattr(lib, f"ilk_{c.name}__{impl}")
    fn.restype = None
    lhs, _, rhs = c.cell("law").strip().splitlines()[0].partition("=")
    tol = ev["tol"]
    chunk = 1 << 24
    count, worst, fails = 0, -math.inf, []
    st = {"max_abs": 0.0, "max_rel": 0.0, "max_ulp": 0.0, "at": None}
    y = Arr((chunk,), np.float32)
    for start in range(0, 1 << 32, chunk):
        x = np.arange(start, start + chunk, dtype=np.uint64).astype(np.uint32).view(np.float32)
        with np.errstate(invalid="ignore"):
            sel = np.isfinite(x) & (x >= lo) & (x <= hi)
        xs = x[sel]
        if xs.size == 0:
            continue
        n = xs.size
        pad = (-n) % 4
        xa = Arr((n + pad,), np.float32, fill=0.0)
        xa.a[:n] = xs
        if pad:
            xa.a[n:] = xs[0]
        viol0 = ctypes.c_long.in_dll(lib, "agx_guard_violations").value if impl == "agx" else 0
        fn(y.ptr(), xa.ptr(), ctypes.c_long(n + pad))
        if impl == "agx" and ctypes.c_long.in_dll(lib, "agx_guard_violations").value != viol0:
            fails.append("the GPU cell wrote outside a buffer (canary)")
        got = y.a[:n].astype(np.float64)
        want = np.asarray(eval(rhs.strip().replace("[:n]", ""), {}, dict(ns, x=xs.astype(np.float64))), np.float64)
        err = np.abs(got - want)
        t = tol["abs"] + tol["rel"] * np.abs(want)
        ulp = np.spacing(np.abs(want).astype(np.float32)).astype(np.float64)
        big = np.abs(want) > tol["abs"]          # relative and ulp figures only where the relative bound applies
        with np.errstate(divide="ignore", invalid="ignore"):
            rel = np.where(big & (want != 0), err / np.abs(want), 0.0)
            ul = np.where(big & (ulp > 0), err / ulp, 0.0)
        i = int(np.argmax(err - t))
        worst = max(worst, float((err - t)[i]))
        if float(err.max()) > st["max_abs"]:
            st["max_abs"] = float(err.max())
        if float(rel.max()) > st["max_rel"]:
            st["max_rel"], st["at"] = float(rel.max()), float(xs[int(np.argmax(rel))])
        st["max_ulp"] = max(st["max_ulp"], float(ul.max()))
        count += n
        if (err > t).any() and len(fails) < 3:
            k = int(np.argmax(err > t))
            fails.append(f"x={float(xs[k])!r}: got {got[k]!r} want {want[k]!r}")
    if not y.guards_ok():
        fails.append("wrote outside y")
    return count, worst, fails, st


def toolchain() -> dict:
    """The generator pin: every tool whose output or judgement a PASS depends on."""
    def first(cmd):
        try:
            return subprocess.run(cmd, capture_output=True, text=True).stdout.splitlines()[0].strip()
        except Exception:  # noqa: BLE001
            return None
    import numpy
    pin = {"gcc": first(["gcc", "--version"]), "as": first(["as", "--version"]), "objdump": first(["objdump", "--version"]),
           "python": sys.version.split()[0], "numpy": numpy.__version__, "kernel": first(["uname", "-r"]),
           "cpu": first(["sh", "-c", "grep -m1 -o 'apple_amx' /proc/cpuinfo"]) and "apple t8103 (M1), apple_amx"}
    try:
        import scipy
        pin["scipy"] = scipy.__version__
    except ImportError:
        pass
    h = hashlib.sha256((HERE / "ilk.py").read_bytes()).hexdigest()[:16]
    pin["ilk.py"] = h
    return pin


def cmd_check(prog, only=None):
    led = load_ledger(prog)
    bound_now = None
    led["toolchain"] = toolchain()
    led["store"] = {"file": prog.path.name, "sha256": hashlib.sha256(prog.path.read_bytes()).hexdigest()[:16],
                    "generator": prog.meta.get("generator"), "ratified": prog.meta.get("ratified")}
    bound_now = binding(prog, led)
    lib_path = write_build(prog, bound_now)
    lib = ctypes.CDLL(str(lib_path))
    ns = law_namespace()
    total_fail = 0
    for c in prog.columns:
        if c.name.startswith("_") or (only and c.name not in only):
            continue
        evs = parse_ev(c.cell("ev"))
        for tier in CHECKED:
            impl = resolve(c, tier)
            if impl is None or impl != tier:
                continue
            h = cell_hash(c, tier)
            key = f"{c.name}/{tier}"
            cases, worst, fails, kinds = 0, -math.inf, [], []
            t0 = time.time()
            for i, ev in enumerate(evs):
                if ev["kind"].startswith("rand"):
                    n, w, f = run_cell(lib, c, tier, ev, ns, seed=1000 + i)
                    cases += n
                    worst = max(worst, w)
                    fails += f
                    kinds.append(ev["line"])
                elif ev["kind"].startswith("exh"):
                    n, w, f, st = run_exh(lib, c, tier, ev, ns)
                    cases += n
                    worst = max(worst, w)
                    fails += f
                    kinds.append(ev["line"] + f"  [max abs {st['max_abs']:.3g}, max rel {st['max_rel']:.3g} at x={st['at']}, max {st['max_ulp']:.1f} ulp]")
                    print(f"     exhaustive {n} floats: max abs {st['max_abs']:.3g} · max rel {st['max_rel']:.3g} (x={st['at']}) · max {st['max_ulp']:.1f} ulp")
                elif ev["kind"].startswith(("golden", "pairs")):
                    kinds.append(ev["line"])
                    f = golden_check(lib, prog, c, tier, ev)
                    fails += f["fails"]
                    cases += f["cases"]
                    worst = max(worst, f["worst"])
                else:
                    kinds.append(ev["line"] + "  [not run by ilk check]")
            status = "fail" if fails else "pass"
            total_fail += bool(fails)
            led["cells"][key] = {"status": status, "hash": h, "cases": cases, "worst_excess": worst,
                                 "evidence": kinds, "fails": fails[:3], "checked": time.strftime("%Y-%m-%d %H:%M")}
            if any(e["kind"].startswith(("golden", "pairs")) for e in evs):
                # end-to-end evidence is a property of this driver AND the cells it called
                led["cells"][key]["binding"] = {k: v for k, v in sorted((bound_now or {}).items())}
                led["cells"][key]["binding"].update({c2.name: "c99" for c2 in prog.columns
                                                     if not c2.name.startswith("_") and c2.name not in (bound_now or {})})
                led["cells"][key]["agx"] = {c2.name: cell_hash(c2, "agx") for c2 in prog.columns
                                            if not c2.name.startswith("_") and resolve(c2, "agx") == "agx"}
            print(f"{'PASS' if not fails else 'FAIL'} {key:22s} {cases:5d} cases  worst excess over tol {worst:+.2e}"
                  f"  ({time.time() - t0:.1f}s)")
            for f in fails[:3]:
                print(f"     {f}")
    led["history"].append({"at": time.strftime("%Y-%m-%d %H:%M:%S"), "cmd": "check", "only": only,
                           "generator": prog.meta.get("generator"), "failed": total_fail})
    save_ledger(prog, led)
    return 1 if total_fail else 0


def golden_check(lib, prog, c, tier, ev):
    """End-to-end evidence for the driver column, against onnxruntime fp32 logits.
    golden N: the items in file order on one handle · golden-poisoned N: the arena is NaN before every call ·
    pairs N: every ordered pair (a, b) on one handle, b checked (a decision must not depend on the one before)."""
    import numpy as np
    sys.path.insert(0, str(prog.path.parent))
    import mayaz_ctypes as mz
    items = [json.loads(l) for l in (prog.path.parent / "golden" / "items.jsonl").read_text().splitlines()]
    tol = ev["tol"]
    m = mz.Model(lib, prog.path.parent / "golden" / "weights.f32", symbol=f"ilk_{c.name}__{tier}")
    worst, fails, flips, maxerr = -math.inf, [], 0, 0.0
    poison = ev["kind"].startswith("golden-poisoned")
    runs = [(None, it) for it in items]
    if ev["kind"].startswith("pairs"):
        runs = [(a, b) for a in items for b in items if a is not b]
    for prev, it in runs:
        if prev is not None:
            m.logits(prev)
        if poison:
            m.poison()
        z = m.logits(it)
        ref = np.asarray(it["logits"])
        err = np.abs(z - ref)
        exc = float((err - (tol["abs"] + tol["rel"] * np.abs(ref))).max())
        worst = max(worst, exc)
        maxerr = max(maxerr, float(err.max()))
        flips += int(np.argmax(z) != np.argmax(ref))
        if not (exc <= 0):
            fails.append(f"{(prev or {}).get('id', '-')} then {it['id']}: max |dlogit| {err.max():.2e}")
    if flips:
        fails.append(f"argmax flips {flips}/{len(runs)}")
    print(f"     {ev['kind'].split()[0]}: {len(runs)} checked decisions · max |dlogit| {maxerr:.2e} vs onnxruntime fp32 · "
          f"argmax flips {flips} · failures {len(fails)}")
    m.close()
    return {"cases": len(runs), "worst": worst, "fails": fails[:5]}


# ----------------------------------------------------------------------------------------------- cage lint

def cmd_cap(prog):
    """Static cage lint of every t8103 cell: a leaf (no bl/blr/br/svc/hvc/smc, no system-register writes),
    and no adrp (so no reach into global data) unless the \\cap tier declares `globals`."""
    led = load_ledger(prog)
    lib = write_build(prog, binding(prog, led))
    dis = subprocess.run(["objdump", "-d", "--no-show-raw-insn", str(lib)], capture_output=True, text=True).stdout
    funcs, cur = {}, None
    for line in dis.splitlines():
        m = re.match(r"^[0-9a-f]+ <([^>]+)>:", line)
        if m:
            cur = m.group(1)
            funcs[cur] = []
        elif cur and "\t" in line:
            funcs[cur].append(line.split("\t", 1)[1].strip())
    bad_any = 0
    for c in prog.columns:
        if c.name.startswith("_") or resolve(c, "t8103") != "t8103":
            continue
        ins = funcs.get(f"ilk_{c.name}__t8103") or funcs.get(f"ilk_{c.name}") or []
        cap = c.cell("cap") or ""
        bad = []
        for i in ins:
            op = i.split()[0] if i.split() else ""
            if op in ("bl", "blr", "br", "svc", "hvc", "smc", "eret") or op.startswith("msr"):
                bad.append(i)
            if op == "adrp" and "globals" not in cap:
                bad.append(i + "   (global reach)")
            if op == "b" and "<" in i and f"ilk_{c.name}__t8103" not in i and f"<ilk_{c.name}" not in i:
                bad.append(i + "   (tail call out)")
        amx = sum(1 for i in ins if i.startswith((".inst\t0x0020", ".inst 0x0020", "udf")) or "0x00201" in i)
        status = "pass" if not bad else "fail"
        bad_any += bool(bad)
        led["cells"].setdefault(f"{c.name}/t8103", {})["cap"] = {"status": status, "insns": len(ins), "amx": amx,
                                                                 "violations": bad[:5]}
        print(f"{'PASS' if not bad else 'FAIL'} cap {c.name:16s} {len(ins):5d} insns, {amx:4d} AMX words, leaf" +
              ("" if not bad else f"; violations: {bad[:3]}"))
    save_ledger(prog, led)
    return 1 if bad_any else 0


# ----------------------------------------------------------------------------------------------- main

def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    cmd, path = argv[1], argv[2]
    prog = parse(path)
    errs = align(prog)
    if errs and cmd != "view":
        for e in errs:
            print(f"ilk: {e}", file=sys.stderr)
        return 2
    if cmd == "align":
        print(f"{prog.path.name}: {len(prog.columns)} columns in {len(prog.sentences)} sentences, aligned")
        return 0
    if cmd == "view":
        t = argv[argv.index("--tier") + 1] if "--tier" in argv else "in"
        print(lens(prog, t))
        return 0
    if cmd == "across":
        print(across(prog, argv[3]))
        return 0
    if cmd == "extract":
        t = argv[argv.index("--tier") + 1]
        o = argv[argv.index("-o") + 1]
        Path(o).write_text(extract(prog, t))
        return 0
    if cmd == "build":
        cmd_build(prog)
        return 0
    if cmd == "check":
        only = argv[argv.index("--col") + 1].split(",") if "--col" in argv else None
        return cmd_check(prog, only)
    if cmd == "cap":
        return cmd_cap(prog)
    if cmd == "profile":
        return cmd_profile(prog, argv[3:])
    if cmd == "bud":
        sys.path.insert(0, str(HERE))
        import bud
        return bud.run(prog, sys.modules[__name__])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
