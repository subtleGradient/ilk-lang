#!/usr/bin/env python3
"""migrate01: convert an ILK 0.1 store (one .ilk file) into an ILK 0.2 package (a .ilk folder).

    python3 migrate01.py OLD.ilk NEW.ilk

The 0.1 store kept every tier of every column in one file. The 0.2 package keeps the contract in NEW.ilk/spec.ilk
(signatures, \\in, \\law, \\ev, \\bud, \\cap) and each machine tier's code in NEW.ilk/impl/<tier>/, one native file
per column. The conversion is mechanical:
  \\c99 cell        -> impl/c99/<col>.c       a complete C function ilk_<col>__c99
  \\t8103 cell      -> impl/t8103/<col>.s     a complete assembly function ilk_<col>__t8103
  \\agx cell        -> impl/agx/<col>.comp    a complete compute shader ($name -> pc.name), and
                      impl/agx/<col>.c       its dispatch grid (the cell's `grid` line)
  \\c99 of a GPU driver (decide_agx, decide_auto) -> impl/agx/<col>.c, host code of that tier
  `= c99` cells     -> nothing (a missing file means the c99 implementation)
  _prelude          -> impl/c99/_prelude.h, impl/t8103/_prelude.inc, impl/agx/_prelude.glsl
  _agx_host         -> impl/agx/_runtime.c (split by hand into _runtime.h and _runtime.c afterwards)
  _api              -> impl/c99/_model.c
  \\ane gaps        -> impl/ane/README.md (one reason, not one per column)
This file carries its own copy of the 0.1 parser; ilk.py reads only 0.2 packages.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

# ----------------------------------------------------------------------------------------------- the 0.1 parser

MARK = 8
ALL_TIERS = ["in", "law", "ev", "bud", "cap", "t8103", "c99", "agx", "ane"]
MACHINE_TIERS = ("c99", "t8103", "agx", "ane")
GPU_DRIVERS = ("decide_agx", "decide_auto")      # host code of the agx tier, written as \c99 in 0.1


@dataclass
class Param:
    kind: str
    name: str
    dtype: str = "f32"
    dims: list = field(default_factory=list)
    optional: bool = False


@dataclass
class Column:
    name: str
    sig: list
    ret: str | None
    tiers: dict = field(default_factory=dict)

    def cell(self, tier):
        t = self.tiers.get(tier)
        return None if t is None else t.rstrip("\n")


SIG_PARAM = re.compile(r"^(opt\s+)?(in|out|io)\s+(?:(f32|i32|f16)\s+)?([A-Za-z_]\w*)\s*\[([^\]]*)\]$")


def parse_sig(text):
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
        elif re.match(r"^int\s+\w+$", p):
            params.append(Param("int", p.split()[1], "i64"))
        elif re.match(r"^ptr\s+\w+$", p):
            params.append(Param("ptr", p.split()[1], "ptr"))
        else:
            raise SystemExit(f"cannot parse parameter '{p}'")
    return params, ret


def parse01(text):
    columns, col, tier = [], None, None
    for raw in text.splitlines():
        line = raw.rstrip()
        if not line or line.startswith("#"):
            if tier and col and not line:
                col.tiers[tier] += "\n"
            continue
        if line.startswith("@") or line.startswith("== "):
            col, tier = (None, None) if line.startswith("== ") else (col, None)
            continue
        if line.startswith("-- "):
            name, _, sig = line[3:].strip().removeprefix("col").strip().partition(":")
            params, ret = parse_sig(sig)
            col = Column(name.strip(), params, ret)
            columns.append(col)
            tier = None
            continue
        if line.startswith("\\"):
            mark = line[1:MARK].strip()
            if col is None:
                tier = "@sentence"
                continue
            col.tiers[mark] = (line[MARK:] if len(line) > MARK else "") + "\n"
            tier = mark
            continue
        if line.startswith(" " * MARK) and col is not None and tier not in (None, "@sentence"):
            col.tiers[tier] += line[MARK:] + "\n"
    return columns


# ----------------------------------------------------------------------------------------------- spec.ilk

HEADER = """#! ilk 0.2  (interlinear kernel package: spec.ilk is the contract; impl/<tier>/ holds each tier's code)
# This file holds every column's signature and its text tiers: \\in \\law \\ev \\bud \\cap. Implementations live
# beside it, one native file per column: impl/c99/gemm.c, impl/t8103/gemm.s, impl/agx/gemm.comp (+ gemm.c, its
# grid). impl/c99 is complete; every other tier overrides it column by column. Files starting with _ hold a
# tier's shared code. ilk/ilk.py documents the conventions."""


def spec_text(text):
    out, drop = [], False
    for raw in text.splitlines():
        line = raw.rstrip()
        if line.startswith("#!"):
            out.extend(HEADER.splitlines())
            continue
        if line.startswith("== "):
            drop = line.strip() == "== prelude"
        elif line.startswith("-- "):
            drop = line[3:].strip().removeprefix("col").strip().startswith("_")
        elif line.startswith("\\") and not drop:
            if line[1:MARK].strip() in MACHINE_TIERS:
                drop = "tier"
        elif line.startswith("\\") and drop == "tier":
            drop = line[1:MARK].strip() in MACHINE_TIERS and "tier"
        if not drop or (not line and drop == "tier"):
            out.append(line)
    text = re.sub(r"\n{3,}", "\n\n", "\n".join(out)).rstrip() + "\n"
    return text


# ----------------------------------------------------------------------------------------------- impl files

CTYPE = {"f32": "float", "i32": "int32_t", "f16": "_Float16"}


def c_params(c):
    ps = []
    for p in c.sig:
        if p.kind == "int":
            ps.append(f"long {p.name}")
        elif p.kind == "ptr":
            ps.append(f"void *{p.name}")
        else:
            ps.append(f"{'const ' if p.kind == 'in' else ''}{CTYPE[p.dtype]} *{p.name}")
    return ps


def c_head(c, sym):
    ret = {"long": "long", None: "void"}.get(c.ret, c.ret)
    head, ps, lines = f"{ret} {sym}(", c_params(c), []
    cur = head
    for i, p in enumerate(ps):
        piece = p + (", " if i < len(ps) - 1 else ")")
        if len(cur) + len(piece) > 116:
            lines.append(cur.rstrip())
            cur = " " * len(head)
        cur += piece
    lines.append(cur)
    return "\n".join(lines)


def indent(text, n):
    return "\n".join((" " * n + l) if l.strip() else "" for l in text.splitlines())


def c_file(c, tier, what, includes):
    inc = "\n".join(f'#include "{h}"' for h in includes)
    return (f"/* {c.name}: {what}. The contract (signature, law, evidence, cage) is in ../../spec.ilk. */\n"
            f"{inc}\n\n{c_head(c, f'ilk_{c.name}__{tier}')}\n{{\n{indent(c.cell('c99'), 2)}\n}}\n")


LABEL = re.compile(r"^(\d+|[A-Za-z_.$][\w.$]*):(?:\s+(.*))?$")


def asm_body(text):
    out = []
    for l in text.splitlines():
        s = l.rstrip()
        m = LABEL.match(s.strip()) if s.strip() and not s.strip().startswith("//") else None
        if not s.strip():
            out.append("")
        elif m:
            lab = m.group(1) + ":"
            out.append(lab if not m.group(2) else (lab.ljust(8) if len(lab) < 8 else lab + " ") + m.group(2))
        else:
            out.append(" " * 8 + s)
    return "\n".join(out)


def agx_split(c):
    lines = c.cell("agx").split("\n")
    m = re.match(r"\s*grid\s+(.+?)\s*·\s*local\s+(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*$", lines[0])
    grid = [g.strip() for g in m.group(1).split(",")]
    body = "\n".join(lines[1:])
    top, _, main = body.partition("// main") if "// main" in body else ("", "", body)
    return grid, (m.group(2), m.group(3), m.group(4)), top.strip("\n"), main.strip("\n")


def glsl_names(c, text):
    arrays = {p.name for p in c.sig if p.kind not in ("int", "ptr")}
    ints = {p.name for p in c.sig if p.kind == "int"}
    opts = {f"has_{p.name}" for p in c.sig if p.optional}

    def one(m):
        n = m.group(1)
        if n in arrays:
            return f"pc.{n}.v"
        if n in ints or n in opts:
            return f"pc.{n}"
        raise SystemExit(f"column {c.name}: ${n} is not in the signature")
    return re.sub(r"\$([A-Za-z_]\w*)", one, text)


def comp_file(c):
    grid, local, top, main = agx_split(c)
    parts = [f"// {c.name}: the GPU tier (Apple G13 through the Asahi Vulkan driver). The contract is in ../../spec.ilk;",
             f"// the dispatch grid is in {c.name}.c. The push constants `pc` are generated from the signature.",
             "#version 450",
             "#extension GL_GOOGLE_include_directive : require",
             f'#include "ilk_{c.name}.glsl"',
             '#include "_prelude.glsl"',
             f"layout(local_size_x = {local[0]}, local_size_y = {local[1]}, local_size_z = {local[2]}) in;"]
    if top:
        parts.append(glsl_names(c, top))
    parts += ["", "void main() {", indent(glsl_names(c, main), 2), "}"]
    return "\n".join(parts) + "\n"


def grid_file(c):
    grid, local, _, _ = agx_split(c)
    ints = [p.name for p in c.sig if p.kind == "int"]
    pat = re.compile(r"\b(" + "|".join(map(re.escape, ints)) + r")\b") if ints else None
    g = [pat.sub(lambda m: f"p->{m.group(1)}", e) if pat else e for e in grid]
    return (f"/* {c.name}: the dispatch grid for {c.name}.comp (workgroups of {' x '.join(local)} invocations). */\n"
            f'#include "ilk_agx.h"\n\n'
            f"void ilk_grid_{c.name}(const ilk_{c.name}_pc *p, uint32_t g[3])\n{{\n"
            f"  g[0] = {g[0]};\n  g[1] = {g[1]};\n  g[2] = {g[2]};\n}}\n")


def migrate(old: Path, new: Path):
    text = old.read_text(encoding="utf-8")
    cols = parse01(text)
    by = {c.name: c for c in cols}
    impl = new / "impl"
    for t in ("c99", "t8103", "agx", "ane"):
        (impl / t).mkdir(parents=True, exist_ok=True)
    (new / "spec.ilk").write_text(spec_text(text), encoding="utf-8")

    pre = by["_prelude"]
    (impl / "c99" / "_prelude.h").write_text(
        "/* the C tiers' shared prelude: sizes, the model's layout, the rope table. Included by every C file. */\n"
        "#ifndef MAYAZ_PRELUDE_H\n#define MAYAZ_PRELUDE_H\n" + pre.cell("c99").strip("\n") + "\n#endif\n")
    (impl / "t8103" / "_prelude.inc").write_text(
        "// the t8103 tier's shared macros. Included by every .s file of this tier; the guard makes it once per unit.\n"
        ".ifndef ILK_T8103_PRELUDE\n.set ILK_T8103_PRELUDE, 1\n" + pre.cell("t8103").strip("\n") + "\n.endif\n")
    (impl / "agx" / "_prelude.glsl").write_text(
        "#ifndef ILK_AGX_PRELUDE\n#define ILK_AGX_PRELUDE\n" + pre.cell("agx").strip("\n") + "\n#endif\n")
    (impl / "agx" / "_runtime.c").write_text(by["_agx_host"].cell("c99").strip("\n") + "\n")
    (impl / "c99" / "_model.c").write_text(
        '#include "_prelude.h"\n#include "ilk.h"\n\n' + by["_api"].cell("c99").strip("\n") + "\n")

    gap = None
    for c in cols:
        if c.name.startswith("_"):
            continue
        cell = c.cell("c99")
        if c.name in GPU_DRIVERS:
            (impl / "agx" / f"{c.name}.c").write_text(
                c_file(c, "agx", "host code of the GPU tier", ["_prelude.h", "_runtime.h", "ilk.h", "ilk_agx.h"]))
        elif cell and not cell.strip().startswith(("=", "—")):
            (impl / "c99" / f"{c.name}.c").write_text(c_file(c, "c99", "the portable tier", ["_prelude.h", "ilk.h"]))
        t = c.cell("t8103")
        if t and not t.strip().startswith(("=", "—")):
            sym = f"ilk_{c.name}__t8103"
            (impl / "t8103" / f"{c.name}.s").write_text(
                f"// {c.name}: the M1 tier (AArch64, NEON and AMX). The contract is in ../../spec.ilk.\n"
                f'.include "_prelude.inc"\n.text\n.globl {sym}\n.type {sym}, %function\n.p2align 6\n{sym}:\n'
                f"{asm_body(t)}\n.size {sym}, .-{sym}\n")
        if c.cell("agx"):
            (impl / "agx" / f"{c.name}.comp").write_text(comp_file(c))
            (impl / "agx" / f"{c.name}.c").write_text(grid_file(c))
        a = c.cell("ane")
        if a and "see " not in a:
            gap = a.strip().lstrip("—").strip()
    (impl / "ane" / "README.md").write_text(
        "# ane: the Apple Neural Engine tier\n\nNo implementations: " + (gap or "blocked") + ".\n\n"
        "A file here named after a column would be bound by the same rules as any other tier.\n")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    migrate(Path(sys.argv[1]), Path(sys.argv[2]))
