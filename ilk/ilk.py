#!/usr/bin/env python3
"""ilk: tools for interlinear kernel packages (ILK 0.2).

A package is a folder, NAME.ilk/, holding one contract and its implementations:

  NAME.ilk/spec.ilk                 every column's signature and text tiers (the contract, hardware-neutral):
                                      \\in plain words · \\law the rule (numpy, float64) · \\ev evidence and tolerance
                                      \\bud budgets · \\cap capability cage and preconditions
  NAME.ilk/impl/<tier>/<col>.<ext>  one native file per column and tier, named after the column
  NAME.ilk/impl/<tier>/_*           that tier's shared code (headers, macros, runtime); not columns
  NAME.ilk/demo/                    executable demo scripts (<name>.sh, <name>.py) and native demo programs (<name>.c)
  NAME.ilk/bin/<platform>/          checked binaries per platform, published by `ilk build`; bin/NAME runs the demos
  NAME.ilk/hooks.py                 optional: the package's own Python for ilk (law helpers, weights, golden harness)

In spec.ilk every tier marker occupies a fixed 8-character field; continuation lines start with 8 spaces.

Conventions (no manifest, no registry: names and extensions are the configuration):
  impl/c99/      the base tier, complete: <col>.c defines `ilk_<col>__c99`. _*.h are shared headers, _*.c shared
                 code compiled into the library (the model handle lives in _model.c).
  impl/<cpu>/    a CPU tier: overrides c99 column by column. <col>.s (or .c) defines `ilk_<col>__<cpu>`; a column
                 without a file here uses c99. Name a tier for what it requires, not for one chip, so one tier
                 serves every CPU that has it. A CPU tier is used on a host whose identity includes its name: the
                 device tree's compatible strings (vendor dropped, e.g. t8103 for "apple,t8103"), on x86-64 the
                 psABI levels the CPU meets (x86_64_v3: AVX2, FMA, BMI and the rest; x86_64_v2), or the machine
                 (uname -m; aarch64 also on macOS, which says arm64). A tier holding _probe.c is a feature tier
                 instead: ilk builds that program alone and runs it in a child, and the tier is used (first in the
                 chain) where it exits 0 (aarch64_amx: Apple's AMX runs here, with gemm's semantics). An assembly
                 cell serving ELF and Mach-O tests ILK_MACHO, which the unity build sets on macOS (impl/aarch64/
                 _abi.inc). `--target T[,T2]` overrides the choice, probes included.
  impl/<device>/ a device tier: any tier holding shaders; the extension names its backend: <col>.comp is Vulkan
                 GLSL (built where glslc is, not macOS), <col>.metal is Metal (built on macOS, compiled at run time
                 from embedded source). A kernel is the shader plus <col>.c, which defines its dispatch
                 `ilk_grid_<col>`; a lone <col>.c is host code defining `ilk_<col>__<device>` (a driver of that tier,
                 e.g. decide_gpu). A device tier's _runtime (.c, or .m for Objective-C) provides <device>_* calls for
                 the generated code. A device tier is used where it builds and its runtime finds a device for it:
                 <device>_default() returns NULL when no device here suits the tier (ilk asks a small program built
                 from the runtime alone, in a child process, so a runtime that aborts also counts as no). Device
                 tiers build into their own library, lib<NAME>_<device>.so|.dylib, linked to the CPU library; the CPU
                 library never needs the device's toolchain. `build` ships the library of each tier that holds a
                 bound driver; when two tiers drive one GPU, drivers bind to the first, in name order, that passed.
                 A tier whose shared code holds a graph builder (_*.py) is a device tier of backend coreml (macOS,
                 a Python with coremltools: $ILK_COREML_PYTHON, this one, or .venv-coreml beside the package): its
                 columns are host code only; `ilk build` runs `python _<graph>.py GOLDEN OUT` and embeds OUT/pkg/
                 (the Core ML package, without weights) and OUT/graph.txt in the library, which writes the weights
                 itself at run time. The build checks that file against the one coremltools wrote (OUT/weight.bin).
  machine-code packages (2026-12-11, for the experiments AGENTS.md exempts from the C99 rule: hello, tick): a package
                 with no impl/c99/ folder at all, whose every cell is a listing-only cell, aligns without the base tier.
                 It has no fallback: each column runs only where a CPU tier holding its listing is used, so check,
                 bounded and build happen on such a host (aarch64: cake). Any .c or .s in the package makes it an
                 ordinary package again, and then impl/c99/ is required as always.
  impl/<tier>/README.md and other docs are ignored; a tier with no sources is declared but empty (e.g. ane).
  impl/<tier>/<col>.ilk.<isa>.htm is the cell's machine-code listing (design: proto/notes/ilk-mc-listing-design.md;
                 written by `ilk list --accept`, read by `ilk words`). The file format and the A64 table
                 (ilk/mc/a64.toml) are documented in ilk/mc/mclist.py.
                 THE GATE (ilk/mcgate.py): every assembly cell of a tier with an ISA table (aarch64) that this host
                 builds must have a committed listing holding exactly the words the build produced (ELF: with the
                 code/data marks; Mach-O, which has neither sizes nor marks: the words up to the next symbol, where only
                 nop or zero alignment fill may follow). `check`, `build`, `prove` and `list` refuse otherwise and print
                 the listing diff (a changed instruction is one `-`/`+` line pair; a comment or label rename in the
                 source changes nothing). A cell with no listing is drift. `ilk list PKG --accept` is the explicit way
                 to take a new listing in; it changes the file, so the change reads in `git diff`.
                 HASH: a listed assembly cell's cell hash covers the listing's words and their code/data kinds (not
                 its notes or annotations) and the shared _abi.inc, in place of its source text (hash rule 2,
                 2026-12-10). The gate makes those the built words, so a comment edit changes no hash, and a .s cell
                 and a listing-only cell with the same words have the same hash. The unit hash still reads the .s.
                 LISTING-ONLY CELLS: a listing with no <col>.s or <col>.c beside it IS the cell's implementation. ilk
                 reads it (a line the table refuses stops every command with file:line, even `align`), generates
                 build/.../gen/listing/<col>.<tier>.s (`.include "_abi.inc"`, CELL, one `.inst 0x…` per code word and
                 `.long 0x…` per data word, ENDCELL) and assembles that in the unity build like any cell, so the
                 symbol, the alignment and the $x/$d marks are the ones a .s cell has. `ilk list --accept` skips it
                 (nothing to take in); the gate still compares the build with it. The listing's six prologue lines are
                 fixed by its path, so a copied package's listings must be re-rendered (ilk/test_mcgate.py fixture).
                 To prove one: `ilk/a64cell.py PKG COL TIER` writes its Lean words file like a .s cell's (words from
                 the build, checked equal to the listing; each word's line is its listing line), then `ilk prove`.
  demo/<name>.c  a native demo program: `ilk build` compiles it against the platform's libraries into
                 bin/<platform>/<name>. demo/<name>.sh and demo/<name>.py are demos the runner starts by name.
  bin/<folder>/  one published build, named <os>-<arch>-<CPU build> for browsing: macos for darwin, then each
                 CPU tier's label from its README heading ("# aarch64_amx: the Apple AMX tier" -> apple-amx), or
                 generic for the portable c99 build (linux-aarch64-apple-amx-neon, macos-arm64-generic). Its identity,
                 for evidence and <NAME>_PLATFORM, stays <os>-<arch> and the CPU tiers (linux-aarch64-aarch64_amx-
                 aarch64; older builds: linux-aarch64-t8103). Device libraries are
                 lib<NAME>_<tier>.<gpu|npu>.so|.dylib. Its platform.toml (TOML) says what it needs ([host]), how
                 each engine is reached ([engine.<name>]: library, driver, tier, handle calls, admitting self-test),
                 where it came from ([provenance]) and the sha256 of every file. Consumers read it only through their
                 language's ROUTING RESOLVER section (a lint in every command enforces it).
  bin/NAME       the runner: picks the most specific platform folder this host matches, confirms it with the native
                 program's self-test (cached), and runs demo/<name> with it.
Every C file sees its own tier's folder, then the build's tier folders (each tier's own before a shared package's,
impl/c99's included), then the generated headers: ilk.h (every column's C ABI)
and, for a device tier, ilk_<device>.h (argument structs, grid and recorder prototypes) and a header per kernel,
generated from its signature: ilk_<col>.glsl (push constants `pc`: arrays pc.<name>.v, integers pc.<name>, optional
arrays pc.has_<name>) or ilk_<col>.h for Metal (struct ilk_<col>_pc: arrays pc.<name>, as GPU addresses).
Linux and macOS: on macOS libraries are .dylib, a column's name is bound with the linker's -alias (Mach-O has no
symbol aliases), and assembly names carry Mach-O's leading underscore.

Commands (check, bud and profile need NumPy and SciPy: `nix run .#ilk --`, or the proto/.venv-ref Python):
  ilk.py align   PKG                  the package is well formed: every file names a column, every column is implemented
  ilk.py view    PKG [--tier T]       a lens: one tier's reading of the whole package (default: \\in)
  ilk.py across  PKG SENTENCE         a lens: each column of a sentence with its law, evidence and implementations
  ilk.py check   PKG [--col C] [--fresh] the glossing checker: every implementation against its \\law, over its \\ev
  ilk.py build   PKG                  publish bin/<platform>/ (libraries, demo programs) from checked cells only
  ilk.py prove   PKG [--col C] [--fresh]  run Lean on laws/<col>.ilk.lean + impl/<tier>/<col>.ilk.lean (ilk/lean library); records the
                                      proof in the ledger beside the package, and reuses a record whose inputs are unchanged
  ilk.py status  PKG                  the highest label each cell, proof and law has earned, and what is missing; reads only (ilk/labels.toml)
  ilk.py bounded PKG --col C --tier T --domain TEXT --count N --artifact PATH   record `bounded` evidence (labels.py)
  ilk.py ratify  PKG --col C[,C2]     run each gate of lean/RATIFY.md that has its artifacts in laws/<col>.ratify/ on the law
                                      (laws/<col>.ilk.lean and laws/<col>.<T>.ilk.lean), record <pkg>:<col>/law@ratify and the label
                                      earned (cross-checked: G1+G3); on a full pass write MANIFEST and the status line
  ilk.py cap     PKG                  static cage lint of every CPU-tier assembly cell (objdump; AArch64, x86-64)
  ilk.py bud     PKG                  measure every \\bud workload warm; compare with the budget
  ilk.py profile PKG ID...            a lens: time every bound cell inside real decisions (golden item ids)
  ilk.py merge   PKG LEDGER [--base B] bring another ledger's evidence in, record by record: a record valid for the files
                                      here beats a stale one, else the newer; one it can't judge keeps ours and exits 1
                                      (ledgermerge.py; also proto/ledger.json's git merge driver)
  ilk.py list    PKG [--col C] [--tier T] [--accept]  the listing gate by hand: compare each assembly cell's machine-code
                                      listing (<col>.ilk.a64.htm, beside the cell) with the words this host builds; exit 1
                                      and the listing diff on drift. --accept writes the listings from the built library
                                      instead, keeping the notes and annotations already in them (an AArch64 Linux host
                                      reads the ELF). Default tiers: those with an ISA table (aarch64)
  ilk.py words   LISTING [--kinds]    a listing's machine words, one hex word per line (the reverse of list); a line the
                                      subset refuses stops it with file:line. A WebAssembly listing (.ilk.wasm.htm) prints
                                      its module's bytes, one span per line, and `-o OUT.wasm` writes the module
  ilk.py fmt     [--check] LISTING... write a hand-edited listing (standard Arm assembly) in its canonical form, header included,
                                      or report every error as file:line with the nearest valid line and change nothing.
                                      A folder means every listing in it. Start a new one from `<ilk-mc>` and instructions.
                                      The extension names the ISA: .ilk.a64.htm (Arm), .ilk.wasm.htm (WebAssembly text).
                                      `ilk fmt --from MODULE.wasm [LISTING]` writes a WebAssembly module's listing
  ilk.py wasm    LISTING | --check LISTING... | --accept LISTING | --id LISTING   a WebAssembly cell (impl/wasm/<col>.ilk.wasm.htm):
                                      the gate (source <col>.wat == listing == bin/wasm32/<col>.wasm, by bytes), its identity
                                      (`wasm:` + 16 hex of the module's sha256), and the published module. ilk/mc/wasmgate.py
  ilk.py gloss   LISTING|PKG... [--check] [--again]  a listing's map in Topolect English, written by a language model: what sits
                                      where, what each stretch of lines is for, where it bites. Kept beside the listing as
                                      <name>.gloss.js until the code changes; the viewer shows it. ilk/mc/gloss.py
  ilk.py elf     PROGRAM OUT | --check PROGRAM | --sync PROGRAM   a whole program's listing (not a cell; cells it calls are
                                      embedded and checked against their own listings) -> a static AArch64 Linux ELF, no
                                      assembler, linker or libc. The convention is ilk/mc/elf.py's docstring
  ilk.py checks  [NAME]               each check's version, or the code under one check's version ("Checks" below)
  ilk.py migrate PKG [--dry-run]      give bin/ folders published before platform.toml their manifest and readable name
All commands take `--target T`. check, cap, bud and profile build into build/<NAME>/scratch/; only build writes bin/.

Sharing (UNRATIFIED, 2026-12-06; proto/notes/ilk-sharing-design.md). `@uses OTHER.ilk col col ...` in spec.ilk
imports those columns from the sibling package PKG/../OTHER.ilk (proto/common.ilk: gemm, softmax, colscale, expneg,
gelu, rope_heads), with the signature and text tiers OTHER declares (its laws see OTHER's law helpers) and its
cells. `@uses OTHER.ilk` with no columns lends only OTHER's tier folders, for the tiers this package has its own
folder for, so their _ files can be included (a machine-code package takes common.ilk's _abi.inc this way, 2026-12-11).
A block `-- col <imported>` without a signature may add \\ev lines and replace \\bud; nothing else (a
consumer tightens, never loosens). A tier is the union of the package's impl/<tier>/ and OTHER's: the package's own
file for an imported column overrides OTHER's in that tier, and the chain applies after that; a tier only OTHER has
(aarch64_amx) serves the imported cells alone. _ files of the two must not share a name. Each consumer checks the
imported cells in its own build, under its own name in the ledger; OTHER checks them alone too. A device tier's
_runtime names no model (ilk's device probe compiles it alone); a package's GPU handle (<NAME>_<kind>_open|close|
poison) is its own _ code in its own tier folder. ELF libraries link with -Bsymbolic, so two packages (both defining
ilk_gemm) can share a process.
Hooks. NAME.ilk/hooks.py, when present, is the only Python of a package that ilk loads (by path, as ilk_hooks_<NAME>);
it keeps the package's files where it likes (Mayaz: proto/ref, proto/golden, proto/mayaz_*.py), and ilk resolves no
other package file by convention. Every function is optional:
  law_helpers(np) -> dict      names added to the \\law namespace of the package's columns, over the general ones
                               (ln0 gelu softmax0 blk rope_heads_rows ceil32 inf null)
  law_sources() -> [Path]      files that define the laws (an executable spec): hashed, with hooks.py, into every cell
  unit_sources() -> [Path]     files a driver's end-to-end evidence runs through (binding, golden items): in the unit
  weights_file() -> Path       the weights checks run on (FileNotFoundError for a bad override)
  weights_index() -> Path      their layout (weights.toml), for a coreml graph builder
  golden(lib, symbol, handle, ev, weights) -> {cases, worst, fails}   one golden/golden-poisoned/pairs line
  workload(lib, symbol, ident, weights) -> (label, run, close)          one item to time (profile, bud)
Names are derived, never configured: lib<NAME>, lib<NAME>_<tier>, bin/<NAME>, the handle <NAME>_open|close|poison
(struct <NAME>_model; the coreml weightcheck is generated from them), <NAME>_<kind>_open|close|poison per handle kind.
Checks (2026-12-11). A CHECK is a function check_<name> of ilk.py: check_<name>(b, c, tier, lines) runs the \\ev lines
of kind <name> (the kind's first word, up to a `-`: golden-poisoned is golden's), check_<name>(b, c, tier) runs on
every cell. It returns (cases, worst excess over tolerance, failures, evidence lines); `judge` runs those a cell needs. There is no list to add it to.
  Version. A check's version is a hash of the code it can reach, worked out from the tool's source by checks.py; nobody
  bumps a number. Every check starts from `bench` (build, listing gate) and `judge` as well as its own function, so code
  that several checks share is in the version of each. Comments and docstrings are not in it. `bounded` has a version
  too: bounded/bounded.py and what it reaches. `ilk checks [NAME]` prints the versions, or the code under one.
  Record. `hash` says which cell the evidence is about (Identity, below) and `checks` {name: version} which checks it passed.
  Counting. Evidence counts while the hash is the cell's and the version is the check's. So:
    a new check          voids nothing; every cell that needs it lists it as missing (`check NAME (not run)`)
    an edit to a check   voids that check's evidence and the rungs resting on it (`check NAME (changed since its run)`)
    an edit to shared code (the build, run_cell, law_namespace, the native call)   does that for every check reaching it
    an edit to anything else in the tool voids nothing
  A record naming no checks earns nothing. `build` (and bounded, speed) wants every needed check at its current version, new ones included.
  Memos. A sweep's remembered verdicts are keyed by the code of run_exh and law_namespace only (exh_memo_key).
  What a version leaves out because the cell hash holds its result, not its code: checks.INPUTS (parse, cell_hash, the listing reader).
Identity. A cell's hash covers the column's signature, \\law, \\ev and \\cap, the cell's files, every file they include, the
package's law helpers (its hooks.py and law_sources), and the build identity (architecture, flags, compilers); a
device kernel adds its tier's runtime and the GPU driver. Ilk's own code is not in it: see Checks. A driver's end-to-end
evidence (golden, pairs) holds for a unit on a platform: the package's sources (spec.ilk and impl/, but not a tier's
own docs that no source includes), the binding, the golden data, the package's harness, the golden and pairs checks' versions
and the build identity. Records are keyed
<NAME>:<col>/<tier>@<os>-<arch>, so packages sharing a root keep their own evidence (a ledger written before that is
read as its `store`'s package). `build`
binds a column only to a cell that passed (Checks) at its current hash and is not held as slower (below), and refuses unless
every driver's evidence is for the unit it is about to publish, on that platform.
Held cells. A specialized tier must not ship slower than c99. ilk/bounded/speed.py --record measures a cell against c99
and writes `speed` {words, verdict, worst, at} into its ledger record. While the verdict is `slower` for the cell's
current contents, no build binds the cell; it is still checked, bounded and proved. This platform's own measurement
decides; without one, a `slower` from any other platform holds the cell here too. A cell nobody measured is not held.
How check calls a cell (2026-12-11). On AArch64 every cell of a CPU tier (c99 included) is called through
ilk/abicall.c (bounded/a64_call.h's trampoline): sentinels in x19..x29 and d8..d15, a stack of its own, and a case
fails if any of those, SP, FPCR or (Darwin) x18 differ after the call. Device tiers and x86-64 get a plain call.
Empty sizes: an int parameter that some \\ev rand line draws only from values >= 1 gets one more line, that line
with it 0 (min(N, 4) cases), unless \\cap gives it a floor on that tier: `NAME ≥ k`, `A, B ≥ k`, `k ≤ NAME` with
k >= 1 (>= and <= too), or `k ≤ x < NAME`, in a `pre (T1, T2):` clause for those tiers or anywhere else for all.
A size is an int that is a whole dimension in the signature or ends a slice from 0 in \\law (`:L`). A zero case
whose derived ints break a floor is outside \\cap and not run. So a cell that can't take 0 fails until its \\cap
says so. (cell_call, cap_floors, sizes, empty_lines; the calling convention is part of `rand` and `empty`.)
Exit codes: 0 ok, 1 a check failed or build refused, 2 usage or format error.
Paths. PKG is explicit. Everything ilk writes goes beside it, in the package root (PKG/..): build/<NAME>/ (scratch,
publish staging; probes and sweep memos are shared, keyed by content), ledger.json (every package's evidence), and
PKG/bin/ (published binaries, `build` only). A package's own data is wherever its hooks.py says. Nothing is written
beside ilk.py, so it runs from a read-only install (the Nix store).
Tests (stdlib only): python3 ilk/test_ilk.py
"""
from __future__ import annotations

import ctypes
import hashlib
import inspect
import json
import math
import os
import platform
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass, field
from pathlib import Path

MARK = 8                                  # width of the tier-marker field
TEXT_TIERS = ["in", "law", "ev", "bud", "cap"]
REQUIRED = ["in", "law", "ev", "cap"]
BASE = "c99"
SHADER_EXT = {".comp": "vulkan", ".metal": "metal"}   # a tier holding shaders is a device tier; the extension names its backend
GRAPH_EXT = {".py": "coreml"}             # ... and so is a tier whose shared code builds a graph (_*.py), run at build
DARWIN = platform.system() == "Darwin"
SO = ".dylib" if DARWIN else ".so"
ORIGIN = "@loader_path" if DARWIN else "$ORIGIN"
SYM = "_" if DARWIN else ""               # the object format's prefix for C symbol names
CPU_EXT = {".c": "c", ".s": "asm", ".S": "asm"}
DOC_EXT = {".md", ".txt", ".htm"}   # .htm: machine-code listings <col>.ilk.<isa>.htm (proto/notes/ilk-mc-listing-design.md)
TARGET: list | None = None                # --target


def die(msg: str, code: int = 2):
    print(f"ilk: {msg}", file=sys.stderr)
    raise SystemExit(code)


# ----------------------------------------------------------------------------------------------- the package

@dataclass
class Param:
    kind: str            # in | out | io | int | ptr
    name: str
    dtype: str = "f32"   # f32 | i32 | f16 (arrays); i64 for int
    dims: list = field(default_factory=list)
    optional: bool = False


@dataclass
class Impl:
    tier: str
    files: list          # the column's files in this tier; a kernel's .comp first
    kind: str            # c | asm (CPU tiers) · kernel | host (device tiers)
    listing: bool = False  # an asm cell that is only its machine-code listing (<col>.ilk.<isa>.htm), no .s or .c


@dataclass
class Column:
    name: str
    sentence: str
    sig: list
    ret: str | None
    line: int
    tiers: dict = field(default_factory=dict)   # text tier -> text
    impls: dict = field(default_factory=dict)   # tier -> Impl
    pkg: str = ""        # the package whose evidence this is (ledger keys): the one being parsed
    home: "Path | None" = None   # the package folder whose contract and law helpers it is (an import's: its owner)
    origin: "tuple | None" = None   # an imported column: (the shared Program, its Column there)

    def cell(self, tier):
        t = self.tiers.get(tier)
        return None if t is None else t.rstrip("\n")

    def impl(self, tier):
        return self.impls.get(tier)


@dataclass
class Tier:
    name: str
    dir: Path            # the first of dirs: the package's own folder for the tier, else a shared package's
    kind: str            # base | cpu | device | empty
    support: list        # the _-prefixed shared files (the package's, then each shared package's)
    backend: str = ""    # device tiers: vulkan (.comp), metal (.metal) or coreml (a _*.py graph builder)
    dirs: list = field(default_factory=list)   # every folder of the tier: the package's, then the shared packages'

    def find(self, name: str) -> "Path | None":
        return next((d / name for d in self.dirs if (d / name).is_file()), None)


@dataclass
class Program:
    path: Path           # the package folder
    meta: dict
    sentences: dict      # name -> free translation
    columns: list
    tiers: dict = field(default_factory=dict)
    errors: list = field(default_factory=list)
    uses: list = field(default_factory=list)    # the shared packages (Programs) it imports columns from (@uses)

    @property
    def spec(self):
        return self.path / "spec.ilk"

    @property
    def name(self):
        return self.path.name.removesuffix(".ilk")

    @property
    def root(self):      # where build/, golden/ and ledger.json live
        return self.path.parent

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


def parse(path: str | Path, _stack: tuple = ()) -> Program:
    global ROOT
    path = Path(path).resolve()
    ROOT = path.parent
    if path.is_file():
        die(f"{path} is a single-file ILK 0.1 store; convert it with ilk/migrate01.py")
    spec = path / "spec.ilk"
    if not spec.is_file():
        die(f"{path}: no spec.ilk (an ILK package is a folder holding spec.ilk and impl/)")
    meta, sentences, columns, uses, tighten = {}, {}, [], [], []
    sentence, col, tier, last_meta = None, None, None, None
    for n, raw in enumerate(spec.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.rstrip()
        if not line or line.startswith("#"):
            if tier and col and not line:
                col.tiers[tier] += "\n"
            continue
        if line.startswith("@"):
            k, _, v = line[1:].partition(" ")
            meta[k.strip()] = v.strip()
            if k.strip() == "uses":            # @uses OTHER.ilk col col ...: one line (and its continuations) each
                uses.append([n, v.strip()])
            tier, last_meta = None, k.strip()
            continue
        if last_meta and col is None and sentence is None and line[:1].isspace():
            meta[last_meta] += " " + line.strip()
            if last_meta == "uses":
                uses[-1][1] += " " + line.strip()
            continue
        if line.startswith("== "):
            sentence = line[3:].strip().removeprefix("sentence").strip()
            sentences[sentence] = ""
            col, tier = None, None
            continue
        if line.startswith("-- "):
            head = line[3:].strip().removeprefix("col").strip()
            name, colon, sig = head.partition(":")
            params, ret = parse_sig(sig, f"{spec}:{n}")
            col = Column(name.strip(), sentence or "", params, ret, n, pkg=path.name.removesuffix(".ilk"), home=path)
            (columns if colon else tighten).append(col)   # no signature: a tightening block for an imported column
            tier = None
            continue
        if line.startswith("\\"):
            mark = line[1:MARK].strip()
            if mark not in TEXT_TIERS:
                die(f"{spec}:{n}: unknown tier \\{mark} (implementations live in impl/<tier>/, not in spec.ilk)")
            text = line[MARK:] if len(line) > MARK else ""
            if col is None:
                if mark != "in":
                    die(f"{spec}:{n}: only \\in may stand at sentence level")
                sentences[sentence] += text.strip() + " "
                tier = "@sentence"
                continue
            if mark in col.tiers:
                die(f"{spec}:{n}: column {col.name} has two \\{mark} tiers")
            col.tiers[mark] = text + "\n"
            tier = mark
            continue
        if line.startswith(" " * MARK) and tier == "@sentence":
            sentences[sentence] += line.strip() + " "
            continue
        if line.startswith(" " * MARK) and col is not None and tier is not None:
            col.tiers[tier] += line[MARK:] + "\n"
            continue
        die(f"{spec}:{n}: line belongs to no tier (continuations start with {MARK} spaces)")
    prog = Program(path, meta, sentences, columns)
    imports(prog, uses, tighten, _stack + (path,))
    discover(prog)
    return prog


def imports(prog: Program, uses: list, tighten: list, stack: tuple):
    """@uses OTHER.ilk col ...: the columns join this package, before its own, with the signature and text tiers
    OTHER.ilk declares (its \\law is evaluated with OTHER's law helpers: Column.home). A block `-- col <imported>`
    without a signature tightens one: its \\ev lines are added, its \\bud replaces the shared one; nothing else.
    OTHER.ilk is the sibling folder PKG/../OTHER.ilk: no search path. UNRATIFIED (2026-12-06)."""
    own = {c.name for c in prog.columns}
    got = []
    for n, text in uses:
        words = text.split()
        if len(words) < 1 or not words[0].endswith(".ilk") or "/" in words[0]:
            prog.errors.append(f"spec.ilk:{n}: @uses OTHER.ilk col col ... (OTHER.ilk is a sibling package folder)")
            continue
        where = prog.path.parent / words[0]
        if where.resolve() in stack:
            prog.errors.append(f"spec.ilk:{n}: @uses {words[0]}: a cycle ({' -> '.join(p.name for p in stack)} -> {words[0]})")
            continue
        if not (where / "spec.ilk").is_file():
            prog.errors.append(f"spec.ilk:{n}: @uses {words[0]}: no package {where}")
            continue
        other = parse(where, stack)
        prog.uses.append(other)
        prog.errors += [f"{words[0]}: {e}" for e in align(other)]
        for name in words[1:]:
            src = next((c for c in other.columns if c.name == name), None)
            if src is None:
                prog.errors.append(f"spec.ilk:{n}: @uses {words[0]}: it has no column {name}")
            elif name in own:
                prog.errors.append(f"spec.ilk:{n}: column {name} is both imported from {words[0]} and declared here")
            elif any(c.name == name for c in got):
                prog.errors.append(f"spec.ilk:{n}: column {name} imported twice")
            else:
                c = Column(src.name, other.name, list(src.sig), src.ret, src.line, dict(src.tiers), {}, pkg=prog.name,
                           home=src.home)
                c.origin = (other, src)
                got.append(c)
                prog.sentences.setdefault(other.name, f"imported from {words[0]} (@uses)")
    by = {c.name: c for c in got}
    for t in tighten:
        c = by.get(t.name)
        if c is None:
            prog.errors.append(f"spec.ilk:{t.line}: column {t.name} has no signature, and is not imported (@uses)")
            continue
        bad = sorted(set(t.tiers) - {"ev", "bud"})
        if bad or t.sig or t.ret:
            found = ", ".join("\\" + b for b in bad) or "a signature"
            prog.errors.append(f"spec.ilk:{t.line}: the block for imported column {t.name} may only add \\ev and "
                               f"replace \\bud (found {found})")
            continue
        if "ev" in t.tiers:
            c.tiers["ev"] = c.tiers["ev"].rstrip("\n") + "\n" + t.tiers["ev"]
        if "bud" in t.tiers:
            c.tiers["bud"] = t.tiers["bud"]
    prog.columns[:0] = got


def mc():
    """The machine-code modules (ilk/mcgate.py, which imports ilk/mc/mclist.py), imported on first use."""
    sys.path.insert(0, str(HERE))
    import mcgate
    return mcgate


def discover(prog: Program):
    """Tiers and implementations from the file tree alone. A tier is the union of the package's impl/<tier>/ and
    each shared package's (@uses): an imported column takes the shared package's cell in a tier unless the package
    has its own file for it there (an override). Reserve impl/wasm for `ilk wasm`: whole modules have no native cell ABI."""
    impl = prog.path / "impl"
    if not impl.is_dir():
        die(f"{prog.path}: no impl/ folder")
    by = {c.name: c for c in prog.columns}
    shared: dict = {}                          # tier -> the shared packages' Tiers of that name
    for other in prog.uses:
        for t, T in other.tiers.items():
            if not (impl / t).is_dir() and not any(c.origin and c.origin[0] is other for c in prog.columns):
                continue                       # @uses with no columns: only its tiers' _ files, in tiers this package has
            shared.setdefault(t, []).append(T)
    names = sorted({p.name for p in impl.iterdir() if p.is_dir()} | set(shared))
    for name in names:
        if name == "wasm":
            continue
        d = impl / name
        files = sorted(f for f in d.iterdir() if f.is_file() and not f.name.startswith(".")
                       and not f.name.endswith(NEVER_SOURCE)) if d.is_dir() else []   # proofs are never sources
        support = [f for f in files if f.name.startswith("_")]
        srcs = [f for f in files if not f.name.startswith("_") and f.suffix not in DOC_EXT]
        isa = mc().mclist.TIER_ISA.get(name)
        listings = {f.name[:-len(f".ilk.{isa}.htm")]: f for f in files   # <col>.ilk.<isa>.htm; <col>.<os>.ilk.… is not one
                    if isa and f.name.endswith(f".ilk.{isa}.htm") and "." not in f.name[:-len(f".ilk.{isa}.htm")]
                    and not f.name.startswith("_")}
        dirs = ([d] if d.is_dir() else []) + [x for T in shared.get(name, []) for x in T.dirs]
        sup_all = list(support)
        for T in shared.get(name, []):
            for f in T.support:
                if any(g.name == f.name for g in sup_all):
                    prog.errors.append(f"impl/{name}/{f.name}: the same shared-file name here and in "
                                       f"{rel(prog, f)} (a quoted include must mean one file)")
                else:
                    sup_all.append(f)
        imported = [c.origin[1].impls.get(name) for c in prog.columns if c.origin]
        backend = next((SHADER_EXT[f.suffix] for f in srcs if f.suffix in SHADER_EXT), "") or \
            next((GRAPH_EXT[f.suffix] for f in support if f.suffix in GRAPH_EXT), "") or \
            next((T.backend for T in shared.get(name, []) if T.backend), "")
        kind = "base" if name == BASE else "device" if backend else \
            "cpu" if srcs or listings or any(imported) or any(T.kind == "cpu" for T in shared.get(name, [])) else "empty"
        prog.tiers[name] = Tier(name, dirs[0], kind, sup_all, backend, dirs)
        for c in prog.columns:                 # imported cells first; the package's own files override them
            if c.origin and c.origin[1].impls.get(name):
                c.impls[name] = c.origin[1].impls[name]
        if not d.is_dir():
            continue
        groups: dict = {}
        for f in srcs:
            groups.setdefault(f.stem, []).append(f)
        for stem, fs in groups.items():
            where = f"impl/{d.name}/{fs[0].name}"
            c = by.get(stem)
            if c is None:
                prog.errors.append(f"{where}: no column {stem} in spec.ilk")
                continue
            exts = sorted(f.suffix for f in fs)
            if kind == "device":
                k = "host" if exts == [".c"] else "kernel" if len(exts) == 2 and ".c" in exts and \
                    next(e for e in exts if e != ".c") in SHADER_EXT and backend != "coreml" else None
                if k is None:
                    prog.errors.append(f"{where}: a device column is <col>.<shader> + <col>.c (its grid) or a lone <col>.c"
                                       + (" (a coreml tier holds host code only)" if backend == "coreml" else ""))
                    continue
            else:
                if len(fs) != 1 or fs[0].suffix not in CPU_EXT:
                    prog.errors.append(f"impl/{d.name}: column {stem} needs exactly one .c, .s or .S file, found {exts}")
                    continue
                k = CPU_EXT[fs[0].suffix]
            c.impls[d.name] = Impl(d.name, sorted(fs, key=lambda f: f.suffix not in SHADER_EXT), k)
        for stem, f in listings.items():       # a listing with no .s or .c beside it is the cell (design: section 8)
            if stem in groups:
                continue
            if stem not in by:
                prog.errors.append(f"impl/{d.name}/{f.name}: no column {stem} in spec.ilk")
                continue
            try:
                mc().listing_source(f, stem, d.name)        # reads it: a line the table refuses is refused here, file:line
            except mc().mclist.ListingError as ex:
                prog.errors.append(str(ex))
                continue
            by[stem].impls[d.name] = Impl(d.name, [f], "asm", listing=True)
    if BASE not in prog.tiers:
        if machine_code(prog):         # no impl/c99/, every cell a listing (docstring: machine-code packages)
            prog.tiers[BASE] = Tier(BASE, impl / BASE, "base", [], "", [])
        else:
            prog.errors.append(f"impl/{BASE}: missing (the base tier is required)")
    rank = {"base": 0, "cpu": 1, "device": 2, "empty": 3}
    prog.tiers = dict(sorted(prog.tiers.items(), key=lambda kv: (rank[kv[1].kind], kv[0])))


X86_LEVELS = [                            # the x86-64 psABI microarchitecture levels, as /proc/cpuinfo flags
    ("x86_64_v2", "cx16 lahf_lm popcnt sse4_1 sse4_2 ssse3"),
    ("x86_64_v3", "avx avx2 bmi1 bmi2 f16c fma abm movbe xsave"),
    ("x86_64_v4", "avx512f avx512bw avx512cd avx512dq avx512vl"),
]


def x86_levels(flags: set) -> list:
    """The psABI levels a CPU with these flags meets, highest first (each level includes the ones below it)."""
    met = []
    for name, need in X86_LEVELS:
        if not set(need.split()) <= flags:
            break
        met.append(name)
    return met[::-1]


def host_tokens() -> list:
    """Who this host is, most specific first: the device tree's compatible strings with the vendor dropped, on x86-64
    the psABI levels the CPU meets (x86_64_v3 before x86_64_v2), then the machine. Linux reads /proc/device-tree and
    /proc/cpuinfo; macOS reads the same Apple device tree through ioreg (the SoC is the arm-io node's compatible
    string, "arm-io,t8132")."""
    toks = []
    if DARWIN:
        out = subprocess.run(["ioreg", "-p", "IODeviceTree", "-n", "arm-io", "-r", "-d", "0"], capture_output=True,
                             text=True).stdout
        toks += re.findall(r'"compatible" = <"arm-io,([^"]+)">', out)
    else:
        try:
            toks += [s.split(",")[-1] for s in Path("/proc/device-tree/compatible").read_text().split("\0") if s]
        except OSError:
            pass
        if platform.machine() == "x86_64":
            try:
                flags = re.search(r"^flags\s*:(.*)$", Path("/proc/cpuinfo").read_text(), re.M)
                toks += x86_levels(set(flags.group(1).split()) if flags else set())
            except OSError:
                pass
    if platform.machine() == "arm64":          # macOS says arm64 for the architecture Linux calls aarch64
        toks.append("aarch64")
    return toks + [platform.machine()]


def cpu_probe(prog: Program, tier: str) -> tuple:
    """Does this CPU have what a probed CPU tier needs? The tier's _probe.c is a program: ilk builds it alone and runs
    it in a child process; exit 0 is yes, and anything else (a compile error, SIGILL, a wrong answer) is no.
    Returns (usable, why)."""
    src = prog.tiers[tier].find("_probe.c")
    key = ("cpu-probe", str(src))
    if key in _ONCE:
        return _ONCE[key]
    out = prog.root / "build" / "probe" / tier
    out.mkdir(parents=True, exist_ok=True)
    exe, stamp = out / "probe", out / "ident"
    cc = subprocess.run(["gcc", "--version"], capture_output=True, text=True).stdout
    ident = _sha(src.read_bytes() + platform.machine().encode() + cc.encode())    # rebuilt when either changes
    r = None
    if not (exe.exists() and stamp.exists() and stamp.read_text() == ident):
        stamp.unlink(missing_ok=True)
        r = subprocess.run(["gcc", "-O1", "-o", str(exe), str(src)], capture_output=True, text=True)
        if r.returncode == 0:
            stamp.write_text(ident)
    if r is not None and r.returncode:
        res = (False, f"its probe does not build here ({r.stderr.strip().splitlines()[-1] if r.stderr.strip() else 'gcc failed'})")
    else:
        try:
            p = subprocess.run([str(exe)], capture_output=True, text=True, timeout=60)
            res = (p.returncode == 0, "its probe passed" if p.returncode == 0 else
                   f"its probe failed ({'signal ' + str(-p.returncode) if p.returncode < 0 else 'exit ' + str(p.returncode)}"
                   + (f": {p.stderr.strip()}" if p.stderr.strip() else "") + ")")
        except subprocess.TimeoutExpired:
            res = (False, "its probe did not finish in 60 s")
    _ONCE[key] = res
    return res


def cpu_chain(prog: Program) -> list:
    """The CPU tiers used for this build, most specific first, ending in the base tier. A tier holding _probe.c is a
    feature tier: it is used where its probe passes, and goes first (its feature is measured, not named). Any other
    CPU tier is used where the host's identity (host_tokens) names it, in that order."""
    cpu = [t for t, T in prog.tiers.items() if T.kind == "cpu"]
    if TARGET is not None:
        bad = [t for t in TARGET if t != BASE and t not in cpu]
        if bad:
            die(f"--target: no CPU tier {', '.join(bad)} (CPU tiers: {', '.join(cpu) or 'none'})")
        chain = [t for t in TARGET if t != BASE]
    else:
        toks = host_tokens()
        probed = [t for t in cpu if prog.tiers[t].find("_probe.c")]
        chain = [t for t in probed if cpu_probe(prog, t)[0]]
        chain += sorted((t for t in cpu if t in toks and t not in probed), key=toks.index)
    return chain + [BASE]


def buildable_device_tiers(prog: Program) -> list:
    """Device tiers that can be built here: Vulkan where glslc and the headers are (not macOS), Metal on macOS, Core
    ML on macOS with a Python that has coremltools."""
    vulkan = not DARWIN and bool(shutil.which("glslc")) and (VK_INCLUDE / "vulkan" / "vulkan.h").exists()
    ok = {"vulkan": vulkan, "metal": DARWIN, "coreml": DARWIN and coreml_python(prog.root) is not None}
    return [t for t, T in prog.tiers.items() if T.kind == "device" and ok.get(T.backend)]


def coreml_python(root: "Path | None" = None) -> tuple | None:
    """A Python with coremltools, for a coreml tier's graph builder: $ILK_COREML_PYTHON, this interpreter, or
    .venv-coreml in the package root. -> (path, coremltools version), or None."""
    if "coreml" not in _ONCE:
        _ONCE["coreml"] = None
        for py in [os.environ.get("ILK_COREML_PYTHON"), sys.executable,
                   str((root or ROOT or Path.cwd()) / ".venv-coreml" / "bin" / "python")]:
            if not py or not Path(py).exists():
                continue
            r = subprocess.run([py, "-I", "-c", "import coremltools; print(coremltools.__version__)"], capture_output=True,
                               text=True)
            if r.returncode == 0:
                _ONCE["coreml"] = (py, r.stdout.strip())
                break
    return _ONCE["coreml"]


def device_sys_libs(T: Tier) -> list:
    return {"metal": ["-fobjc-arc", "-framework", "Metal", "-framework", "Foundation"],
            "coreml": ["-fobjc-arc", "-framework", "CoreML", "-framework", "Foundation"]}.get(
                T.backend, [f"-I{VK_INCLUDE}", "-lvulkan"])


def device_tiers(prog: Program) -> list:
    """Device tiers used here: buildable, holding a cell of some column, and their runtime finds a device for them
    (device_probe). A shared package's (@uses) device tier whose kernels this package does not import is not used."""
    return [t for t in buildable_device_tiers(prog)
            if any(c.impl(t) for c in prog.columns) and device_probe(prog, t)[0]]


def device_probe(prog: Program, tier: str) -> tuple:
    """Does this host have a device for the tier? A tier's runtime answers: <tier>_default() returns its context, or
    NULL when no device here suits it. ilk compiles the runtime alone (with empty kernel tables) into a small program
    and runs it in a child process, so a runtime that aborts instead also counts as no. Returns (usable, why)."""
    key = ("probe", tier)
    if key in _ONCE:
        return _ONCE[key]
    T, base = prog.tiers[tier], prog.tiers[BASE]
    out = prog.root / "build" / "probe" / tier
    out.mkdir(parents=True, exist_ok=True)
    tabs = {"vulkan": [f"const uint32_t *ilk_{tier}_spv[1]; const size_t ilk_{tier}_spv_bytes[1];"],
            "metal": [f"const char *ilk_{tier}_src[1];"],
            "coreml": [f"const unsigned char *ilk_{tier}_data[1]; const size_t ilk_{tier}_sizes[1]; "
                       f"const char ilk_{tier}_graph[1];"]}[T.backend]
    stub = "\n".join([f"/* generated by ilk: is there a device for the {tier} tier here? (exit 0: yes) */",
                      "#include <stdio.h>", '#include "_runtime.h"', *tabs,
                      f"const char *ilk_{tier}_names[1]; const int ilk_{tier}_count = 0;",
                      f"int main(void) {{ return {tier}_default() ? 0 : 3; }}", ""])
    srcs = [f for f in T.support if f.suffix in (".c", ".m") and f.stem == "_runtime"]   # the runtime alone
    sys_libs = device_sys_libs(T)
    ident = _sha(stub.encode() + b"".join(f.read_bytes() for f in closure(prog, srcs)) + json.dumps(sys_libs).encode())
    exe, stamp = out / "probe", out / "ident"
    if not (exe.exists() and stamp.exists() and stamp.read_text() == ident):     # compile once per runtime source
        (out / "probe.c").write_text(stub)
        _run(["gcc", "-O1", *[f"-I{d}" for d in T.dirs + base.dirs], "-o", exe, out / "probe.c", *srcs, *sys_libs, "-lm", "-lpthread"],
             f"the {tier} runtime's device probe")
        stamp.write_text(ident)
    try:
        r = subprocess.run([str(exe)], capture_output=True, text=True, timeout=120)
        res = (r.returncode == 0, "a device for it here" if r.returncode == 0 else
               f"no device for it here ({tier}_default " + ("returned NULL" if r.returncode == 3 else
                                                            f"exited {r.returncode}") + ")")
    except subprocess.TimeoutExpired:
        res = (False, f"no device for it here ({tier}_default did not return in 120 s)")
    _ONCE[key] = res
    return res


def checked_tiers(prog: Program) -> list:
    return cpu_chain(prog) + device_tiers(prog)


def machine_code(prog: Program) -> bool:
    """A machine-code package (docstring): no impl/c99/ folder, and every column has cells, all of them listings."""
    cells = [i for c in prog.columns for i in c.impls.values()]
    return (not (prog.path / "impl" / BASE).is_dir() and bool(cells) and all(i.listing for i in cells)
            and all(c.impls for c in prog.columns))


def align(prog: Program) -> list[str]:
    errs = list(prog.errors)
    seen = set()
    for c in prog.columns:
        if c.name in seen:
            errs.append(f"column {c.name} defined twice")
        seen.add(c.name)
        for t in REQUIRED:
            if t not in c.tiers:
                errs.append(f"column {c.name} (spec.ilk:{c.line}): missing \\{t}")
        hosted = any(i.kind == "host" for i in c.impls.values())
        if BASE not in c.impls and not hosted and not machine_code(prog):
            errs.append(f"column {c.name}: no impl/{BASE}/{c.name}.c (the base tier is complete; only a device "
                        f"tier's host code may stand without it)")
    return errs


# ----------------------------------------------------------------------------------------------- lenses

def rel(prog, f: Path) -> str:
    """A file's name for messages and identities: relative to the package; a shared package's as ../OTHER.ilk/...,
    by the package's name, wherever it sits on disk."""
    todo = [prog]
    while todo:
        p = todo.pop(0)
        if p.path == f or p.path in f.parents:
            return str(f.relative_to(p.path)) if p is prog else f"../{p.path.name}/{f.relative_to(p.path)}"
        todo += p.uses
    return os.path.relpath(f, prog.path)


def lens(prog: Program, tier: str) -> str:
    out = []
    for s, free in prog.sentences.items():
        out.append(f"== {s}" + (f"\n   {free.strip()}" if free.strip() and tier == "in" else ""))
        for c in prog.columns:
            if c.sentence != s:
                continue
            if tier in TEXT_TIERS:
                cell = c.cell(tier)
                if cell is not None:
                    out.append(f"-- {c.name}\n" + "\n".join("   " + l for l in cell.strip("\n").splitlines()))
                continue
            imp = c.impl(tier)
            if imp is None:
                out.append(f"-- {c.name}  ({BASE})" if tier in prog.tiers and prog.tiers[tier].kind == "cpu" else "")
                continue
            for f in imp.files:
                out.append(f"-- {c.name}  {rel(prog, f)}\n" + "\n".join("   " + l for l in f.read_text().splitlines()))
    return "\n".join(o for o in out if o)


def entry_line(f: Path, sym: str) -> int:
    for n, l in enumerate(f.read_text().splitlines(), 1):
        if (sym + "(" in l or l.startswith(sym + ":") or l.startswith("void main(")) and not l.lstrip().startswith(("//", "/*", "*")):
            return n
    return 1


def across(prog: Program, sentence: str) -> str:
    cols = [c for c in prog.columns if c.sentence == sentence]
    if not cols:
        die(f"no sentence {sentence} (sentences: {', '.join(prog.sentences)})")
    out = []
    for c in cols:
        out.append(f"-- {c.name}")
        for t in ("law", "ev"):
            lines = (c.cell(t) or "").strip("\n").splitlines()
            for i, l in enumerate(lines if t == "law" else lines[:1]):
                out.append(f"   \\{t:<5} {l.strip()[:110]}" if i == 0 else f"          {l.strip()[:110]}")
        for t in prog.tiers:
            imp = c.impl(t)
            if imp is None:
                continue
            parts = []
            for f in imp.files:
                sym = f"ilk_{c.name}__{t}" if f.suffix != ".c" or imp.kind != "kernel" else f"ilk_grid_{c.name}"
                parts.append(f"{rel(prog, f)}:{entry_line(f, sym)} ({len(f.read_text().splitlines())} lines)")
            out.append(f"   {t:<6} " + " + ".join(parts))
    return "\n".join(out)


# ----------------------------------------------------------------------------------------------- the generated ABI

NEVER_SOURCE = (".ilk.lean", ".gloss.js")       # laws and proofs (only `ilk prove` reads them); a model's map of a listing (ilk/mc/gloss.py)
HERE = Path(__file__).resolve().parent         # the tool: ilk.py, its helpers and the headers it vendors
VK_INCLUDE = HERE / "third_party" / "vulkan-headers-1.4.363" / "include"
ROOT: "Path | None" = None                      # the package root parse() last read: build/, ledger.json
GLSLC = ["glslc", "-O", "--target-env=vulkan1.3"]
GEN_VERSION = ("ilk-gen 3 (ILK 0.2): unity builds per library; kernels are native .comp files with a C grid; push "
               "constants pc.<name> (buffer references, readonly inputs, has_ flags); canary-guarded sync wrappers")
CTYPE = {"f32": "float", "i32": "int32_t", "f16": "_Float16"}


def c_params(c: Column) -> str:
    ps = []
    for p in c.sig:
        if p.kind == "int":
            ps.append(f"long {p.name}")
        elif p.kind == "ptr":
            ps.append(f"void *{p.name}")
        else:
            ps.append(f"{'const ' if p.kind == 'in' else ''}{CTYPE[p.dtype]} *{p.name}")
    return ", ".join(ps) or "void"


def c_ret(c: Column) -> str:
    return {"long": "long", None: "void", "int": "int"}.get(c.ret, c.ret)


def c_proto(c: Column, sym: str) -> str:
    return f"{c_ret(c)} {sym}({c_params(c)})"


def gen_ilk_h(prog) -> str:
    out = [f"/* generated by ilk from {prog.path.name}/spec.ilk: every column's C ABI. Do not edit; edit the spec. */",
           "#ifndef ILK_H", "#define ILK_H", "#include <stdint.h>"]
    for c in prog.columns:
        out.append(f"\n/* {c.name}: the bound name, then each tier's cell */")
        out.append(c_proto(c, f"ilk_{c.name}") + ";")
        out += [c_proto(c, f"ilk_{c.name}__{t}") + ";" for t in c.impls]
    return "\n".join(out + ["#endif", ""])


def pc_parts(c: Column):
    arrays = [p for p in c.sig if p.kind not in ("int", "ptr")]
    ints = [p for p in c.sig if p.kind == "int"]
    return arrays, ints, [p for p in arrays if p.optional]


def rec_proto(c: Column, tier: str = "agx") -> str:
    arrays, ints, _ = pc_parts(c)
    ps = [f"{tier}_cmd *ilk__k"] + [f"uint64_t {p.name}" for p in arrays] + [f"long {p.name}" for p in ints]
    return f"void ilk_rec_{c.name}({', '.join(ps)})"


def kernels(prog, tier):
    return [c for c in prog.columns if c.impl(tier) and c.impl(tier).kind == "kernel"]


def grid_proto(c: Column, backend: str) -> str:
    """Vulkan kernels declare their workgroup size in the shader; Metal takes the threadgroup size at dispatch."""
    extra = ", uint32_t t[3]" if backend == "metal" else ""
    return f"void ilk_grid_{c.name}(const ilk_{c.name}_pc *p, uint32_t g[3]{extra})"


def gen_device_h(prog, tier) -> str:
    g, be = f"ILK_{tier.upper()}_H", prog.tiers[tier].backend
    out = [f"/* generated by ilk from {prog.path.name}/spec.ilk: the {tier} tier's kernel ABI ({be}). Do not edit. */",
           f"#ifndef {g}", f"#define {g}", "#include <stdint.h>", f"typedef struct {tier}_cmd {tier}_cmd;"]
    for c in kernels(prog, tier):
        arrays, ints, opts = pc_parts(c)
        fields = [f"uint64_t {p.name};" for p in arrays] + [f"int32_t {p.name};" for p in ints] + \
                 [f"int32_t has_{p.name};" for p in opts]
        out += [f"\n/* {c.name}: push constants (as in its generated shader header), grid ({c.name}.c), recorder */",
                f"typedef struct {{ {' '.join(fields)} }} ilk_{c.name}_pc;", grid_proto(c, be) + ";", rec_proto(c, tier) + ";"]
    return "\n".join(out + ["#endif", ""])


def gen_glsl_h(prog, c: Column) -> str:
    arrays, ints, opts = pc_parts(c)
    out = [f"// generated by ilk from {prog.path.name}/spec.ilk: the push constants of {c.name}.comp. Do not edit.",
           "#extension GL_EXT_buffer_reference : require",
           "#extension GL_EXT_shader_explicit_arithmetic_types_int64 : require",
           "#extension GL_KHR_cooperative_matrix : enable",
           "#extension GL_KHR_memory_scope_semantics : enable",
           "#extension GL_KHR_shader_subgroup_basic : enable",
           "layout(buffer_reference, std430, buffer_reference_align = 4) buffer F32 { float v[]; };",
           "layout(buffer_reference, std430, buffer_reference_align = 4) readonly buffer RF32 { float v[]; };",
           "layout(buffer_reference, std430, buffer_reference_align = 4) buffer I32 { int v[]; };",
           "layout(buffer_reference, std430, buffer_reference_align = 4) readonly buffer RI32 { int v[]; };",
           "layout(buffer_reference, std430, buffer_reference_align = 16) readonly buffer RV4 { vec4 v; };",
           "layout(push_constant) uniform PC {"]
    out += [f"  {'R' if p.kind == 'in' else ''}{'I32' if p.dtype == 'i32' else 'F32'} {p.name};" for p in arrays]
    out += [f"  int {p.name};" for p in ints] + [f"  int has_{p.name};" for p in opts]
    return "\n".join(out + ["} pc;", ""])


def gen_metal_h(prog, c: Column) -> str:
    """A Metal kernel's arguments: one struct of GPU addresses and integers, bound at buffer(0) with setBytes."""
    arrays, ints, opts = pc_parts(c)
    out = [f"// generated by ilk from {prog.path.name}/spec.ilk: the arguments of {c.name}.metal. Do not edit.",
           f"struct ilk_{c.name}_pc {{"]
    out += [f"  device {'const ' if p.kind == 'in' else ''}{'int' if p.dtype == 'i32' else 'float'} *{p.name};" for p in arrays]
    out += [f"  int {p.name};" for p in ints] + [f"  int has_{p.name};" for p in opts]
    return "\n".join(out + ["};", ""])


def inline_includes(f: Path, dirs: list, seen=None) -> str:
    """Metal compiles source at run time, where no file system is visible: resolve the package's quoted includes."""
    seen = set() if seen is None else seen
    out = []
    for line in f.read_text().splitlines():
        m = re.match(r'\s*#\s*include\s+"([^"]+)"', line)
        if not m:
            out.append(line)
            continue
        src = next((d / m.group(1) for d in [f.parent, *dirs] if (d / m.group(1)).is_file()), None)
        if src is None:
            die(f"{f}: cannot find include {m.group(1)}", 1)
        if src not in seen:
            seen.add(src)
            out.append(f"// ---- {m.group(1)}\n" + inline_includes(src, dirs, seen))
    return "\n".join(out)


def coreml_graph(prog, tier) -> dict:
    """Run a coreml tier's graph builder (cached by its source, the golden weights and coremltools' version) and
    return what the library embeds: the package's files, graph.txt, and coremltools' weight file (for weightcheck)."""
    T = prog.tiers[tier]
    py, ver = coreml_python(prog.root)
    builders = [f for f in T.support if f.suffix in GRAPH_EXT]
    if len(builders) != 1:
        die(f"impl/{tier}: a coreml tier holds one graph builder (_*.py), found {len(builders)}", 1)
    w, index = weights_file(prog), hook(prog, "weights_index")
    if w is None or index is None:
        die(f"the {tier} graph builder needs the package's weights_file and weights_index hooks ({prog.path.name}/{HOOKS})", 1)
    index = Path(index())
    key = _sha(builders[0].read_bytes() + ver.encode() + index.read_bytes() + weights_id(w).encode())[:16]
    out = prog.root / "build" / "graph" / tier / key
    golden = index.parent                           # the builder reads GOLDEN/weights.toml and GOLDEN/weights.f32
    if index.name != "weights.toml" or w != (golden / "weights.f32").resolve():   # stage the weights in use
        golden = prog.root / "build" / "graph" / tier / f"golden-{key}"
        golden.mkdir(parents=True, exist_ok=True)
        for name, src in (("weights.toml", index), ("weights.f32", w)):
            (golden / name).unlink(missing_ok=True)
            (golden / name).symlink_to(src)
    if not (out / "graph.txt").exists():
        shutil.rmtree(out, ignore_errors=True)
        r = subprocess.run([py, "-I", str(builders[0]), str(golden), str(out)], capture_output=True, text=True)
        if r.returncode or not (out / "graph.txt").exists():
            print(r.stdout[-2000:] + r.stderr[-4000:], file=sys.stderr)
            shutil.rmtree(out, ignore_errors=True)
            die(f"the {tier} graph builder ({rel(prog, builders[0])}) failed", 1)
    pkg = out / "pkg"
    files = [(str(f.relative_to(pkg)), f.read_bytes()) for f in sorted(pkg.rglob("*")) if f.is_file()]
    return {"files": files, "graph": (out / "graph.txt").read_text(), "weight.bin": out / "weight.bin"}


def c_bytes(b: bytes) -> str:
    return "\n".join("  " + ",".join(str(x) for x in b[i:i + 64]) + "," for i in range(0, len(b), 64))


def c_string(text: str) -> str:
    return "\n".join('  "' + l.replace("\\", "\\\\").replace('"', '\\"') + '\\n"' for l in text.splitlines())


def gen_device_c(prog, tier, payload: dict) -> str:
    """The backend's generated code. Per kernel: the compiled shader (Vulkan: SPIR-V words; Metal: source, compiled
    at run time), a recorder ilk_rec_<col> (arguments, the hand-written grid, one dispatch) for drivers, and a
    synchronous wrapper ilk_<col>__<tier> with the column's C ABI for the checker: it copies the arrays into
    canary-guarded GPU buffers, runs the kernel, and copies out/io back. The tier's _runtime provides <tier>_*."""
    ks, p, P, be = kernels(prog, tier), tier, tier.upper(), prog.tiers[tier].backend
    out = [f"/* ---- generated by ilk: the {tier} tier ({be}; {GEN_VERSION.split(':')[0]}) ---- */", '#include "_runtime.h"']
    if be == "coreml":                     # the graph: the package's files (no weights) and graph.txt
        fs = payload["files"]
        for i, (_, data) in enumerate(fs):
            out.append(f"static const unsigned char ilk_{p}_f{i}[] = {{\n{c_bytes(data)}\n}};")
        out.append(f"const char *ilk_{p}_names[] = {{ " + ", ".join(f'"{n}"' for n, _ in fs) + " };")
        out.append(f"const unsigned char *ilk_{p}_data[] = {{ " + ", ".join(f"ilk_{p}_f{i}" for i in range(len(fs))) + " };")
        out.append(f"const size_t ilk_{p}_sizes[] = {{ " + ", ".join(f"sizeof ilk_{p}_f{i}" for i in range(len(fs))) + " };")
        out.append(f"const int ilk_{p}_count = {len(fs)};")
        out.append(f"const char ilk_{p}_graph[] =\n{c_string(payload['graph'])};")
        return "\n".join(out) + "\n"
    if be == "vulkan":
        for c in ks:
            w = payload[c.name]
            arr = ", ".join(f"0x{int.from_bytes(w[i:i + 4], 'little'):08x}u" for i in range(0, len(w), 4))
            out.append(f"static const uint32_t ilk_spv_{c.name}[] = {{ {arr} }};")
        out.append(f"const uint32_t *ilk_{p}_spv[] = {{ " + ", ".join(f"ilk_spv_{c.name}" for c in ks) + " };")
        out.append(f"const size_t ilk_{p}_spv_bytes[] = {{ " + ", ".join(f"sizeof ilk_spv_{c.name}" for c in ks) + " };")
    else:
        for c in ks:
            out.append(f"static const char ilk_src_{c.name}[] =\n{c_string(payload[c.name])};")
        out.append(f"const char *ilk_{p}_src[] = {{ " + ", ".join(f"ilk_src_{c.name}" for c in ks) + " };")
    out.append(f"enum {{ {', '.join(f'ILK_{P}_{c.name.upper()} = {i}' for i, c in enumerate(ks))}, ILK_{P}_N = {len(ks)} }};")
    out.append(f"const char *ilk_{p}_names[] = {{ " + ", ".join(f'"{c.name}"' for c in ks) + " };")
    out.append(f"const int ilk_{p}_count = ILK_{P}_N;")
    for c in ks:
        arrays, ints, opts = pc_parts(c)
        init = [p_.name for p_ in arrays] + [f"(int32_t){p_.name}" for p_ in ints] + [f"{p_.name} != 0" for p_ in opts]
        tg = ", ilk__t" if be == "metal" else ""
        out.append(f"{rec_proto(c, tier)} {{\n  ilk_{c.name}_pc ilk__pc = {{ {', '.join(init)} }};\n"
                   f"  uint32_t ilk__g[3]{', ilk__t[3]' if be == 'metal' else ''};\n  ilk_grid_{c.name}(&ilk__pc, ilk__g{tg});\n"
                   f"  {p}_dispatch(ilk__k, ILK_{P}_{c.name.upper()}, &ilk__pc, sizeof ilk__pc, ilk__g[0], ilk__g[1], ilk__g[2]"
                   + (", ilk__t[0], ilk__t[1], ilk__t[2]" if be == "metal" else "") + ");\n}")
        w = [f"{c_proto(c, f'ilk_{c.name}__{tier}')} {{", f"  {p}_ctx *ilk__g = {p}_default();",
             f"  if (!ilk__g) {{ fprintf(stderr, \"ilk: no {tier} device\\n\"); abort(); }}",
             f"  {p}_tmp ilk__t[{max(len(arrays), 1)}]; int ilk__n = 0;"]
        for i, p_ in enumerate(arrays):
            size = " * ".join(f"(size_t)({d.replace('//', '/')})" for d in p_.dims) + " * 4"
            alias = " else ".join(f"if ((const void *){p_.name} == (const void *){q.name}) ilk__t[{i}] = ilk__t[{j}];"
                                  for j, q in enumerate(arrays[:i]))
            w.append(f"  {{ {alias + ' else ' if alias else ''}{p}_tmp_in(ilk__g, &ilk__t[{i}], {p_.name}, {size}, 1); ilk__n = {i + 1}; }}")
        args = ", ".join([f"ilk__t[{i}].addr" for i in range(len(arrays))] + [p_.name for p_ in ints])
        w.append(f"  {p}_cmd *ilk__k = {p}_begin(ilk__g);\n  ilk_rec_{c.name}(ilk__k{', ' + args if args else ''});\n  {p}_submit_wait(ilk__k);")
        w += [f"  {p}_tmp_out(&ilk__t[{i}], (void *){p_.name});" for i, p_ in enumerate(arrays) if p_.kind in ("out", "io")]
        w.append(f"  int ilk__dup[{max(len(arrays), 1)}] = {{0}};")       # mark aliases first, then free each buffer once
        w.append("  for (int ilk__i = 0; ilk__i < ilk__n; ilk__i++) for (int ilk__j = 0; ilk__j < ilk__i; ilk__j++) "
                 "if (ilk__t[ilk__i].owned && ilk__t[ilk__j].b.buf == ilk__t[ilk__i].b.buf) ilk__dup[ilk__i] = 1;")
        w.append(f"  for (int ilk__i = 0; ilk__i < ilk__n; ilk__i++) if (!ilk__dup[ilk__i]) {p}_tmp_free(ilk__g, &ilk__t[ilk__i]);")
        w.append("}")
        out.append("\n".join(w))
    return "\n".join(out) + "\n"


# ----------------------------------------------------------------------------------------------- building

CFLAGS = ["-O2", "-ffp-contract=off", "-fno-math-errno"]   # portable: no -march, so a build runs on the whole arch
# ELF: a library's own calls bind to its own definitions, so two packages' libraries (both defining ilk_gemm, agx_*)
# can share a process even when one was loaded with global scope. Mach-O's two-level namespace does this already.
LDFLAGS = [] if DARWIN else ["-Wl,-Bsymbolic"]


def cflags() -> list:
    return [*CFLAGS, "-dynamiclib"] if DARWIN else [*CFLAGS, "-shared", "-fPIC", *LDFLAGS]


def os_arch() -> str:
    return f"{platform.system().lower()}-{platform.machine()}"


def lkey(c: "Column", tier: str) -> str:
    """A ledger record's key: <package>:<col>/<tier>@<os>-<arch>. A PASS holds for one build identity, so records are
    kept per os and arch; and for the package that earned it, so packages sharing a root (and a column name, such as
    an imported gemm) keep separate evidence."""
    return f"{c.pkg}:{c.name}/{tier}@{os_arch()}"


def platform_name(prog) -> str:
    """A build's platform identity: os-arch, then the CPU tiers it binds (linux-aarch64-aarch64_amx-aarch64). Driver evidence is
    kept per identity (a record's units), and the manifest records it as `id`; the folder name is for browsing
    (platform_folder)."""
    return os_arch() + "".join(f"-{t}" for t in cpu_chain(prog)[:-1])


def build_identity() -> bytes:
    """What turns a cell's text into machine code: the architecture, the flags and the compilers."""
    tools = {k: v for k, v in toolchain().items() if k in ("gcc", "as", "glslc") or (k == "metal" and v)}
    return json.dumps({"machine": platform.machine(), "cflags": CFLAGS, "ldflags": LDFLAGS, "tools": tools, "gen": GEN_VERSION},
                      sort_keys=True).encode()


def scratch(prog) -> Path:
    return prog.root / "build" / prog.name / "scratch"


def _run(cmd, what):
    r = subprocess.run([str(x) for x in cmd], capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-4000:], file=sys.stderr)
        die(f"{what} failed", 1)


def write_build(prog, bind: dict, out: Path, profile: bool = False, devices: list | None = None) -> dict:
    """Build every library of the package into `out` from the binding {column: tier}: lib<NAME>.so|.dylib (the CPU
    chain) and lib<NAME>_<device> per device tier used here (or per tier in `devices`). Each library is one unity
    translation unit per language that #includes / .includes the package's files, so a column's name can alias its
    bound cell (ELF: alias attributes and .set; Mach-O: the linker's -alias). Returns the paths."""
    out.mkdir(parents=True, exist_ok=True)
    gen = out / "gen"
    gen.mkdir(exist_ok=True)
    (gen / "ilk.h").write_text(gen_ilk_h(prog))
    chain, base = cpu_chain(prog), prog.tiers[BASE]
    head = f"/* generated by ilk from {prog.path.name}: a unity build. Do not edit; edit the package. */\n"
    c_src, s_src = [head + '#include "ilk.h"'], [head.replace("/*", "//").replace(" */", "") + ".text"]
    if DARWIN:                             # the object format, for cells that serve both (.ifdef ILK_MACHO)
        s_src.append(".set ILK_MACHO, 1")
    for t in reversed(chain):              # the base tier's cells first, then each override tier's
        for c in prog.columns:
            imp = c.impl(t)
            if imp is None:
                continue
            src = imp.files[0]
            if imp.listing:                # the cell is its listing: assemble its words (mcgate.listing_source)
                src = gen / "listing" / f"{c.name}.{t}.s"
                src.parent.mkdir(exist_ok=True)
                src.write_text(mc().listing_source(imp.files[0], c.name, t))
            (c_src if imp.kind == "c" else s_src).append(f'{"#" if imp.kind == "c" else "."}include "{src}"')
    c_src += [f'#include "{f}"' for f in base.support if f.suffix == ".c"]
    cpu_cols = [c for c in prog.columns if bind.get(c.name) in chain]
    links = []                             # Mach-O has no symbol aliases: the linker makes them
    if profile:
        c_src += ["#include <time.h>", "/* profile lens: each bound name times its cell. Not a shipped build. */",
                  f"double ilk_prof_ns[{len(cpu_cols)}]; long ilk_prof_calls[{len(cpu_cols)}];",
                  "static inline double ilk_now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); "
                  "return t.tv_sec * 1e9 + t.tv_nsec; }"]
        for i, c in enumerate(cpu_cols):
            args = ", ".join(p.name for p in c.sig)
            ret = "" if c_ret(c) == "void" else f"{c_ret(c)} r = "
            tail = "" if c_ret(c) == "void" else " return r;"
            c_src.append(f"{c_proto(c, f'ilk_{c.name}')} {{ double t = ilk_now(); {ret}ilk_{c.name}__{bind[c.name]}({args}); "
                         f"ilk_prof_ns[{i}] += ilk_now() - t; ilk_prof_calls[{i}]++;{tail} }}")
    else:
        c_src.append("/* the binding: each column's name aliases its checked cell */")
        s_src.append("// the binding: each column's name aliases its checked cell")
        for c in cpu_cols:
            t = bind[c.name]
            if DARWIN:
                links.append(f"-Wl,-alias,_ilk_{c.name}__{t},_ilk_{c.name}")
            elif c.impl(t).kind == "c":
                c_src.append(f'{c_proto(c, f"ilk_{c.name}")} __attribute__((alias("ilk_{c.name}__{t}")));')
            else:
                s_src.append(f".globl ilk_{c.name}\n.type ilk_{c.name}, %function\n.set ilk_{c.name}, ilk_{c.name}__{t}")
    stem = f"{prog.name}_prof" if profile else prog.name
    (out / f"{stem}.c").write_text("\n".join(c_src) + "\n")
    srcs = [out / f"{stem}.c"]
    if any(l.startswith(".include") for l in s_src):
        (out / f"{stem}.s").write_text("\n".join(s_src) + "\n")
        srcs.append(out / f"{stem}.s")
    inc = [f"-I{gen}"] + [f"-I{d}" for d in tier_dirs(prog, chain)]
    inc += [] if DARWIN else [f"-Wa,-I{d}" for d in tier_dirs(prog, chain)]
    libs = {"cpu": out / f"lib{stem}{SO}", "device": {}}
    name = ["-Wl,-install_name,@rpath/" + libs["cpu"].name] if DARWIN else []
    _run(["gcc", *cflags(), *inc, "-o", libs["cpu"], *srcs, *links, *name, "-lm"], f"{stem} build")
    (out / "binding.json").write_text(json.dumps({c.name: bind.get(c.name) for c in prog.columns}, indent=1) + "\n")
    if profile:
        return libs
    for t in device_tiers(prog) if devices is None else devices:
        T = prog.tiers[t]
        dgen = gen / t
        dgen.mkdir(exist_ok=True)
        (gen / f"ilk_{t}.h").write_text(gen_device_h(prog, t))
        (out / t).mkdir(exist_ok=True)
        payload = {}
        if T.backend == "coreml":
            payload = coreml_graph(prog, t)
        for c in kernels(prog, t):
            src = c.impl(t).files[0]
            if T.backend == "vulkan":
                (dgen / f"ilk_{c.name}.glsl").write_text(gen_glsl_h(prog, c))
                _run(GLSLC + [f"-I{d}" for d in T.dirs] + [f"-I{dgen}", "-o", out / t / f"{c.name}.spv", src], f"glslc on {rel(prog, src)}")
                payload[c.name] = (out / t / f"{c.name}.spv").read_bytes()
            else:
                (dgen / f"ilk_{c.name}.h").write_text(gen_metal_h(prog, c))
                payload[c.name] = inline_includes(src, [*T.dirs, dgen])
                (out / t / f"{c.name}.metal").write_text(payload[c.name])
        d_src = [head + f'#include <stdio.h>\n#include <stdlib.h>\n#include "ilk.h"\n#include "ilk_{t}.h"']
        d_src += [f'#include "{f}"' for f in T.support if f.suffix == ".c"]
        d_src.append(gen_device_c(prog, t, payload))
        for c in prog.columns:
            imp = c.impl(t)
            if imp is not None:
                d_src.append(f'#include "{[f for f in imp.files if f.suffix == ".c"][0]}"')
        hosts = [c for c in prog.columns if bind.get(c.name) == t and c.impl(t).kind == "host"]
        d_links = [f"-Wl,-alias,_ilk_{c.name}__{t},_ilk_{c.name}" for c in hosts] if DARWIN else []
        if not DARWIN:
            d_src.append("/* the binding: each driver's name aliases its checked cell */")
            d_src += [f'{c_proto(c, f"ilk_{c.name}")} __attribute__((alias("ilk_{c.name}__{t}")));' for c in hosts]
        (out / f"{prog.name}_{t}.c").write_text("\n".join(d_src) + "\n")
        libs["device"][t] = out / f"lib{prog.name}_{t}{SO}"
        objc = [f for f in T.support if f.suffix == ".m"]
        sys_libs = device_sys_libs(T)
        _run(["gcc", *cflags(), f"-I{gen}", *[f"-I{d}" for d in T.dirs + base.dirs], "-o", libs["device"][t],
              out / f"{prog.name}_{t}.c", *objc, *d_links, f"-L{out}", f"-l{prog.name}", f"-Wl,-rpath,{ORIGIN}", *sys_libs, "-lm"],
             f"{prog.name}_{t} build")
        if T.backend == "coreml":          # the weight file the library writes must be the one coremltools wrote
            chk = out / t / "weightcheck"
            (out / t / "weightcheck.c").write_text(
                '#include <stdio.h>\n#include <stdlib.h>\n#include <string.h>\n'
                f'typedef struct {prog.name}_model {prog.name}_model; {prog.name}_model *{prog.name}_open(const char *path);\n'
                f'long {t}_weights(const {prog.name}_model *m, unsigned char **out);\n'
                f'int main(int argc, char **argv) {{\n  {prog.name}_model *m = {prog.name}_open(argv[1]); unsigned char *w = NULL;\n'
                f'  long n = m ? {t}_weights(m, &w) : -9;\n  FILE *f = fopen(argv[2], "rb"); if (n <= 0 || !f) return 2;\n'
                '  unsigned char *r = malloc(n + 1); long got = (long)fread(r, 1, n + 1, f);\n'
                '  if (got != n || memcmp(r, w, n)) { long i = 0; while (i < n && i < got && r[i] == w[i]) i++;\n'
                '    fprintf(stderr, "%ld bytes written, %ld expected; first difference at byte %ld\\n", n, got, i); return 1; }\n'
                '  return 0; }\n')
            _run(["gcc", "-O1", "-o", chk, out / t / "weightcheck.c", libs["device"][t], libs["cpu"], f"-Wl,-rpath,{out}"],
                 "weightcheck build")
            _run([chk, weights_file(prog), payload["weight.bin"]],
                 f"the {t} tier's weight file against coremltools' (weightcheck)")
        if T.backend == "metal":           # compile every kernel now, with the runtime's own options, to fail here
            chk = out / t / "metalcheck"
            (out / t / "metalcheck.c").write_text(
                '#include <stdio.h>\nint metal_compile_check(const char *path, char *msg, unsigned long n);\n'
                'int main(int argc, char **argv) { int bad = 0; char m[8192];\n'
                '  for (int i = 1; i < argc; i++) if (metal_compile_check(argv[i], m, sizeof m)) { fprintf(stderr, "%s:\\n%s\\n", argv[i], m); bad = 1; }\n'
                '  return bad; }\n')
            _run(["gcc", "-O1", "-o", chk, out / t / "metalcheck.c", libs["device"][t], f"-Wl,-rpath,{out}"], "metalcheck build")
            _run([chk, *[out / t / f"{c.name}.metal" for c in kernels(prog, t)]], f"Metal compile of the {t} kernels")
    return libs


def lib_for(libs: dict, tier: str):
    """The library that holds a tier's cells (a device library also reaches the CPU library it links)."""
    path = libs["device"].get(tier, libs["cpu"])
    return ctypes.CDLL(str(path))


# ----------------------------------------------------------------------------------------------- identity and binding

INCLUDE = re.compile(r'^\s*(?:#\s*include|\.include)\s+"([^"]+)"', re.M)
_ONCE: dict = {}


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


HOOKS = "hooks.py"                        # NAME.ilk/hooks.py: the package's own Python for ilk (optional)


def hooks(pkg) -> "object | None":
    """The package's hooks module (NAME.ilk/hooks.py), or None. `pkg` is a Program or a package folder. Loaded by path
    under a name of its own (ilk_hooks_<name>), so two packages' hooks never shadow each other; ilk loads no other
    Python of a package. Every hook is optional: law_helpers(np), law_sources(), unit_sources(), weights_file(),
    weights_index(), golden(lib, symbol, handle, ev, weights), workload(lib, symbol, ident, weights)."""
    path = Path(getattr(pkg, "path", pkg))
    key = ("hooks", str(path))
    if key not in _ONCE:
        f = path / HOOKS
        mod = None
        if f.is_file():
            import importlib.util
            name = "ilk_hooks_" + re.sub(r"\W", "_", path.name.removesuffix(".ilk"))
            spec_ = importlib.util.spec_from_file_location(name, f)
            mod = importlib.util.module_from_spec(spec_)
            sys.modules[name] = mod
            spec_.loader.exec_module(mod)
        _ONCE[key] = mod
    return _ONCE[key]


def hook(pkg, name: str):
    """One hook of the package, or None."""
    return getattr(hooks(pkg), name, None)


def weights_file(prog) -> "Path | None":
    """The weights the checks run on: the package's weights_file hook (its own search order and overrides), or None
    for a package without weights. A bad override is an error here, not a silent fall-back."""
    fn = hook(prog, "weights_file")
    if fn is None:
        return None
    try:
        return Path(fn())
    except FileNotFoundError as e:
        die(str(e), 2)


def hook_files(pkg, name: str) -> list:
    """The files a package's law_sources or unit_sources hook names (existing ones, in its order)."""
    fn = hook(pkg, name)
    return [Path(f) for f in (fn() if fn else []) if Path(f).is_file()]


def weights_id(w: Path) -> str:
    """The weights' identity for evidence: the sha256 of their bytes, so it follows the content, not the path."""
    return _ONCE.setdefault(("weights", str(w), w.stat().st_size, w.stat().st_mtime_ns), _sha(w.read_bytes()))


def tier_dirs(prog, tiers) -> list:
    """The include folders of these tiers, in order, each tier's own folder before a shared package's."""
    out = []
    for t in tiers:
        out += [d for d in prog.tiers[t].dirs if d not in out]
    return out


def closure(prog, files) -> list:
    """The files plus every package file they include (quoted includes), transitively."""
    seen, todo = [], list(files)
    while todo:
        f = todo.pop()
        if f in seen:
            continue
        seen.append(f)
        for name in INCLUDE.findall(f.read_text(errors="replace")):
            for d in [f.parent] + tier_dirs(prog, [t for t in prog.tiers if f.parent in prog.tiers[t].dirs] + [BASE]) + \
                    tier_dirs(prog, list(prog.tiers)):
                if (d / name).is_file():
                    todo.append(d / name)
                    break
    return sorted(seen)


def law_identity(home) -> bytes:
    """What a law's names mean besides ilk's own helpers: the contract's owner's hooks.py and the files its law_sources
    hook names (Mayaz: its executable spec). Package files, so they're in the cell hash; ilk's code is in the checks' versions."""
    key = ("law", str(home))
    if home is None:
        return b""
    if key not in _ONCE:
        f = Path(home) / HOOKS
        _ONCE[key] = b"".join(x.name.encode() + b"\0" + x.read_bytes() + b"\0"
                              for x in ([f] if f.is_file() else []) + hook_files(home, "law_sources"))
    return _ONCE[key]


CHECK = "check_"                          # the one rule: a function of this module named check_<name> is the check <name>
EVERY_CHECK = ["bench", "judge"]          # what every check goes through: roots of every version


def code_version(*roots) -> str:
    """The version of the tool's code that `roots` can reach (ilk/checks.py), computed once per process."""
    sys.path.insert(0, str(HERE))
    import checks
    tool = _ONCE.get("tool") or _ONCE.setdefault("tool", checks.Tool(HERE))
    return _ONCE.get(("code", roots)) or _ONCE.setdefault(("code", roots), tool.version(roots))


def version_roots(name: str) -> list:
    """Where a check's code starts. `bounded` is the one that isn't a check_ function here: its harness is a script of its own."""
    return ["bounded/bounded.py:*"] if name == "bounded" else [*EVERY_CHECK, CHECK + name]


def needed_versions(c: Column) -> dict:
    """{check: its version now} for every check the cells of this column need (checks_of)."""
    return {n: code_version(*version_roots(n)) for n in checks_of(c)}


def version_gaps(rec: dict, needs: dict) -> dict:
    """{check: why} for each needed check that this record's evidence doesn't count for: "changed since its run" when
    the record names another version of it, "not run" when it names none."""
    had = rec.get("checks", {})
    return {n: "changed since its run" if n in had else "not run" for n, v in needs.items() if had.get(n) != v}


def bounded_identity(c: Column) -> dict:
    """What a `bounded` entry rests on besides the cell: the version of the shared harness, and the column's own harness
    files (laws/<col>_bounded.* of the contract's owner, not the result)."""
    h = hashlib.sha256()
    for f in sorted((Path(c.home) / "laws").glob(f"{c.name}_bounded.*")) if c.home else []:
        if not f.name.endswith(".result.json"):
            h.update(f.name.encode() + b"\0" + f.read_bytes() + b"\0")
    return {"version": code_version(*version_roots("bounded")), "harness": h.hexdigest()[:16]}


ABI_SOURCES = [HERE / "abicall.c", HERE / "bounded" / "a64_call.h"]   # the call `ilk check` makes on AArch64


def abi_library(root: Path):
    """The ctypes library of ilk/abicall.c, built once per content into the folder `root` (AArch64 only; else None)."""
    if platform.machine().lower() not in ("arm64", "aarch64"):
        return None
    key = ("abicall", str(root))
    if key not in _ONCE:
        tag = _sha(b"".join(f.read_bytes() for f in ABI_SOURCES) + build_identity())[:12]
        so = Path(root) / f"abicall-{tag}{SO}"
        if not so.is_file():
            so.parent.mkdir(parents=True, exist_ok=True)
            tmp = so.with_suffix(f".{os.getpid()}.tmp")
            _run(["gcc", "-O2", "-Wno-unused-function", *(["-dynamiclib"] if DARWIN else ["-shared", "-fPIC"]),
                  f"-I{HERE / 'bounded'}", "-o", tmp, ABI_SOURCES[0]], "abicall build")
            tmp.replace(so)
        lib = ctypes.CDLL(str(so))
        lib.ilk_abi_call.restype = ctypes.c_char_p
        lib.ilk_abi_call.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_uint64), ctypes.c_int,
                                     ctypes.POINTER(ctypes.c_uint64)]
        _ONCE[key] = lib
    return _ONCE[key]


def cell_hash(prog, c: Column, tier: str) -> str:
    """What a record's evidence is about: the cell and everything it was judged by that is not ilk's code (hash rule 3,
    2026-12-11; before, the checker's code was in here too, and an edit to it voided every record)."""
    h = hashlib.sha256(b"cell 3\0" + law_identity(c.home))
    h.update(build_identity())
    for t in ("law", "ev", "cap"):
        h.update((t + "\0" + (c.cell(t) or "") + "\0").encode())
    h.update(json.dumps([p.__dict__ for p in c.sig]).encode())
    imp = c.impl(tier)
    lst = mc().listing_path(imp, c.name, tier) if imp.kind == "asm" and tier in mc().mclist.TIER_ISA else None
    if lst is not None and lst.is_file():
        # a listed assembly cell (listing-only, or a .s under the listing gate): the gate makes the built words the
        # listing's, so the hash covers those words and their code/data kinds, plus the ABI file every cell is wrapped
        # in, not the source text. A .s cell and a listing-only cell with the same words get the same hash; a comment
        # in the .s changes nothing. (Hash rule 2, 2026-12-10; before, a .s cell's hash covered its source closure.)
        abi = [d / "_abi.inc" for d in tier_dirs(prog, [tier]) if (d / "_abi.inc").is_file()]
        files = closure(prog, abi[:1])
        try:
            blob = mc().words_blob(lst)
        except mc().mclist.ListingError as ex:
            die(str(ex))
        h.update(b"listing\0" + rel(prog, lst).encode() + b"\0" + blob + b"\0")
    else:
        files = closure(prog, imp.files)
    if prog.tiers[tier].kind == "device":            # a kernel runs through its tier's runtime and generated code
        files = sorted(set(files) | set(closure(prog, prog.tiers[tier].support)))
        h.update(GEN_VERSION.encode())
        h.update(device_identity(prog, tier).encode())   # ... on this GPU driver and its shader compiler
        if prog.tiers[tier].backend == "coreml":       # ... and a graph runs as coremltools built it
            h.update(str(toolchain().get("coremltools")).encode())
    for f in files:
        h.update(rel(prog, f).encode() + b"\0" + f.read_bytes() + b"\0")
    return h.hexdigest()[:16]


def toolchain() -> dict:
    """The generator pin: every tool whose output or judgement a PASS depends on."""
    if "tools" in _ONCE:
        return _ONCE["tools"]

    def first(cmd):
        try:
            return subprocess.run(cmd, capture_output=True, text=True).stdout.splitlines()[0].strip()
        except Exception:  # noqa: BLE001
            return None
    pin = {"gcc": first(["gcc", "--version"]), "as": first(["as", "--version"]), "glslc": first(["glslc", "--version"]),
           "kernel": first(["uname", "-r"]), "host": " ".join(host_tokens()), "python": sys.version.split()[0]}
    if DARWIN:                                # Metal compiles shaders at run time, inside the OS
        pin["metal"] = f"macOS {platform.mac_ver()[0]} runtime compiler, MSL 3.1, safe math"
        if coreml_python():                   # a coreml tier's graph comes from coremltools; Core ML compiles it in the OS
            pin["coremltools"] = f"{coreml_python()[1]} (graph builder); Core ML of macOS {platform.mac_ver()[0]}"
    for mod in ("numpy", "scipy", "onnxruntime"):
        try:
            pin[mod] = __import__(mod).__version__
        except ImportError:
            pass
    pin["ilk.py"] = _sha((HERE / "ilk.py").read_bytes())[:16]
    _ONCE["tools"] = pin
    return pin


VK_ICD_DIRS = ["/etc/vulkan/icd.d", "/usr/local/share/vulkan/icd.d", "/usr/share/vulkan/icd.d",
               "~/.local/share/vulkan/icd.d"]
LIB_DIRS = ["/usr/lib", "/usr/lib64", "/usr/local/lib", "/usr/lib/x86_64-linux-gnu", "/usr/lib/aarch64-linux-gnu"]


def _find_lib(name: str) -> "Path | None":
    if os.path.isabs(name):
        return Path(name) if os.path.isfile(name) else None
    for d in LIB_DIRS:
        if os.path.isfile(os.path.join(d, name)):
            return Path(d, name)
    return None


def device_identity(prog, tier: str) -> str:
    """What runs a device tier's code besides the package: the GPU driver and its compiler. A driver update can
    change a kernel's results with every source unchanged, so this is part of a device cell's identity.
    vulkan: the Vulkan loader and each ICD manifest ($VK_DRIVER_FILES / $VK_ICD_FILENAMES, else the standard
    folders) with the bytes of the driver library it names (Mesa compiles shaders inside it), plus the NVIDIA
    kernel module's version when there is one. metal and coreml: the macOS build, whose OS holds the compiler.
    Returns a readable summary ending in a digest of everything read."""
    key = ("device", tier)
    if key in _ONCE:
        return _ONCE[key]
    backend = prog.tiers[tier].backend
    h, names = hashlib.sha256(backend.encode()), []
    if backend == "vulkan":
        env = os.environ.get("VK_DRIVER_FILES") or os.environ.get("VK_ICD_FILENAMES")
        manifests = [Path(f) for f in env.split(os.pathsep) if f] if env else \
            sorted(f for d in VK_ICD_DIRS for f in Path(os.path.expanduser(d)).glob("*.json"))
        loader = _find_lib("libvulkan.so.1")
        for f in ([loader] if loader else []) + manifests:
            if not f.is_file():
                continue
            h.update(str(f).encode() + b"\0" + f.read_bytes())
            if f.suffix == ".json":
                try:
                    icd = json.loads(f.read_text()).get("ICD", {})
                except ValueError:
                    icd = {}
                lib = _find_lib(icd.get("library_path", ""))
                if lib:
                    h.update(str(lib.resolve()).encode() + b"\0" + _ONCE.setdefault(("lib", lib), _sha(lib.read_bytes())).encode())
                names.append(f"{lib.name if lib else icd.get('library_path')} (api {icd.get('api_version')})")
        nv = Path("/proc/driver/nvidia/version")
        if nv.exists():
            first = nv.read_text().splitlines()[0]
            h.update(first.encode())
            m = re.search(r"Kernel Module\s+(\S+)", first)
            names.append(f"nvidia {m.group(1)}" if m else first)
    elif backend in ("metal", "coreml") and DARWIN:
        build = subprocess.run(["sw_vers", "-buildVersion"], capture_output=True, text=True).stdout.strip()
        h.update(f"{platform.mac_ver()[0]} {build}".encode())
        names.append(f"macOS {platform.mac_ver()[0]} ({build})")
    _ONCE[key] = f"{backend}: {', '.join(names) or 'no driver found'} · {h.hexdigest()[:16]}"
    return _ONCE[key]


def end_to_end(c: Column) -> bool:
    return any(e["kind"].startswith(("golden", "pairs")) for e in parse_ev(c.cell("ev") or ""))


def unit_sources(prog) -> list:
    """The files under impl/ a unit's identity holds: every file, except a tier's own docs (impl/<tier>/*.md, *.txt
    not starting with _, which discover ignores) that no hashed file includes. A doc a source does include is an
    input and stays. Files in subfolders are kept: no rule here says what reads them."""
    every = sorted(p for p in (prog.path / "impl").rglob("*") if p.is_file() and not p.name.endswith(NEVER_SOURCE))
    docs = {f for f in every if f.suffix in DOC_EXT and not f.name.startswith("_") and f.parent.parent == prog.path / "impl"}
    used = set(closure(prog, [f for f in every if f not in docs]))
    lonely = {i.files[0] for c in prog.columns for i in c.impls.values() if i.listing and prog.path in i.files[0].parents}
    own = [f for f in every if f not in docs or f in used or f in lonely]
    # a shared package's (@uses): its spec, and the files of it this package builds (imported cells, tier code)
    theirs = [o.spec for o in prog.uses] + closure(prog, [f for c in prog.columns if c.origin for i in c.impls.values()
                                                         for f in i.files] + [f for T in prog.tiers.values() for f in T.support])
    return own + sorted({f for f in theirs if prog.path not in f.parents})


def unit_hash(prog, bind: dict) -> str:
    """What a driver's end-to-end evidence holds for: the package's sources (spec.ilk and impl/ as unit_sources
    reads it; not demo/ or bin/, which consume the library), the binding, the golden data, the harness that runs it,
    and the build identity."""
    h = hashlib.sha256(build_identity())
    h.update(b"unit 3\0")                     # the identity algorithm: 2 leaves a tier's unconsumed docs out; 3 takes the
    for n in ("golden", "pairs"):             # end-to-end checks' versions (the build included), not all of ilk.py
        h.update(code_version(*version_roots(n)).encode() + b"\0")
    lonely = {i.files[0] for c in prog.columns for i in c.impls.values() if i.listing}
    for f in [prog.spec] + unit_sources(prog):
        h.update(rel(prog, f).encode() + b"\0" + (mc().words_blob(f) if f in lonely else f.read_bytes()) + b"\0")
    devs = device_tiers(prog)
    h.update(json.dumps({"bind": bind, "chain": cpu_chain(prog), "devices": devs}, sort_keys=True).encode())
    for t in devs:                            # the drivers the end-to-end evidence ran through
        h.update(device_identity(prog, t).encode())
    if any(prog.tiers[t].backend == "coreml" for t in devs):
        h.update(str(toolchain().get("coremltools")).encode())
    hk = prog.path / HOOKS                    # the harness: the package's hooks and the files they name
    for f in ([hk] if hk.is_file() else []) + hook_files(prog, "law_sources") + \
            hook_files(prog, "unit_sources"):
        h.update(f.name.encode() + b"\0" + f.read_bytes())
    w = weights_file(prog)
    if w is not None and w.exists():
        h.update(weights_id(w).encode())
    return h.hexdigest()[:16]


def ledger_path(prog):
    return prog.root / "ledger.json"


def load_ledger(prog):
    p = ledger_path(prog)
    return ledger_v2(json.loads(p.read_text()) if p.exists() else {"cells": {}, "history": []}, prog.name)


def ledger_v2(led: dict, default: str) -> dict:
    """A ledger with package-qualified records (<package>:<col>/<tier>@<platform>; bud keys <package>:<col> ...;
    `packages` holding each package's store). A ledger written before (unqualified keys and a single `store`) holds
    one package's evidence: its store's, else `default` (the package reading it)."""
    if "store" not in led and all(":" in k.split("/")[0] for k in led.get("cells", {})):
        led.setdefault("packages", {})
        return led
    store = led.pop("store", None) or {}
    name = (store.get("package") or default + ".ilk").removesuffix(".ilk")
    q = lambda k: k if ":" in k.split("/")[0].split(" ")[0] else f"{name}:{k}"
    led["cells"] = {q(k): v for k, v in led.get("cells", {}).items()}
    if "bud" in led:
        led["bud"] = {q(k): v for k, v in led["bud"].items()}
    for h in led.get("history", []):
        h.setdefault("package", name)
    led.setdefault("packages", {})
    if store:
        led["packages"].setdefault(name, store)
    return led


def save_ledger(prog, led):
    p = ledger_path(prog)
    tmp = p.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(led, indent=1, ensure_ascii=False) + "\n")
    os.replace(tmp, p)


def candidates(prog, c: Column) -> list:
    """Tiers that can stand behind the name ilk_<col>, best first: the CPU chain, then device host code."""
    return [t for t in cpu_chain(prog) if c.impl(t)] + \
           [t for t in device_tiers(prog) if c.impl(t) and c.impl(t).kind == "host"]


def passed(prog, led, c: Column, tier: str) -> bool:
    """Has this cell passed every check it needs, each at its version now? Stricter than its label: a label keeps old
    evidence when a check is added, but a build publishes only what today's checks have seen."""
    rec = led["cells"].get(lkey(c, tier))
    return bool(rec and rec.get("status") == "pass" and rec.get("hash") == cell_hash(prog, c, tier)
                and not version_gaps(rec, needed_versions(c)))


def cell_words(imp) -> str:
    """The identity a speed verdict is for: the cell's own contents, the same on every platform (cell_hash is not)."""
    return _sha(b"".join(mc().words_blob(f) if imp.listing else f.read_bytes() for f in imp.files))[:16]


def held(prog, led, c: Column, tier: str) -> "dict | None":
    """The `slower` verdict that keeps this cell out of builds here, or None ("Held cells" above)."""
    stem, words = lkey(c, tier).rsplit("@", 1)[0] + "@", cell_words(c.impl(tier))
    got = {k: r["speed"] for k, r in led["cells"].items() if k.startswith(stem) and r.get("speed", {}).get("words") == words}
    own = got.get(lkey(c, tier))
    return next((v for v in ([own] if own else got.values()) if v["verdict"] == "slower"), None)


def binding(prog, led) -> dict:
    """column -> tier, only among cells that passed every check (passed) and are not held as slower."""
    bind = {}
    for c in prog.columns:
        for t in candidates(prog, c):
            if passed(prog, led, c, t) and not held(prog, led, c, t):
                bind[c.name] = t
                break
    return bind


def effective(prog, bind: dict) -> dict:
    """The binding a diagnostic build runs under: checked cells where there are any, else the best candidate."""
    return {c.name: bind.get(c.name) or candidates(prog, c)[0] for c in prog.columns if candidates(prog, c)}


def stale_drivers(prog, led, bind: dict, unit: str) -> list:
    """Bound drivers whose end-to-end evidence on this platform is not for this unit."""
    plat = platform_name(prog)
    return [c.name for c in prog.columns if c.name in bind and end_to_end(c)
            and led["cells"].get(lkey(c, bind[c.name]), {}).get("units", {}).get(plat) != unit]


def gate_listings(prog, lib, cols=None):
    """The listing gate (ilk/mcgate.py): every assembly cell of a tier with an ISA table that this build holds must have a
    committed listing with exactly the built words. Refuses, with the listing diff, when not: `ilk list PKG` shows it
    again, `ilk list PKG --accept` writes the new listing for review in `git diff`."""
    bad = mc().check(prog, lib, cpu_chain(prog), cols)
    if bad:
        print("\n".join(bad), file=sys.stderr)
        die(gate_hint(prog, bad), 1)


def gate_hint(prog, bad) -> str:
    return (f"refusing: {len(bad)} cell(s) whose built words are not the committed listing's (diff above). If the change "
            f"is meant: `ilk list {mc().shown(prog.path)} --accept`, review `git diff`, commit the listing")


def cmd_build(prog):
    """Publish this platform's checked build into the package: bin/<platform>/ holds the libraries, the native demo
    programs (demo/*.c, linked to them) and a PLATFORM file (what the folder needs, and where it came from)."""
    led = load_ledger(prog)
    bind = binding(prog, led)
    plat = platform_name(prog)
    # a device tier ships when a driver is bound to it (with two tiers for one GPU, the first that passed)
    shipped = [t for t in device_tiers(prog) if any(bind.get(c.name) == t for c in prog.columns)]
    refuse = [f"no checked cell for {c.name}" for c in prog.columns if candidates(prog, c) and c.name not in bind]
    refuse += [f"kernel {c.name}/{t} has not passed at its current hash" for t in shipped
               for c in kernels(prog, t) if not passed(prog, led, c, t)]
    if refuse:                             # nothing to link these with (Mach-O refuses undefined names)
        die("refusing to publish:\n  " + "\n  ".join(refuse), 1)
    unit = unit_hash(prog, bind)
    stage = prog.root / "build" / prog.name / "publish" / plat
    libs = write_build(prog, bind, stage, devices=shipped)     # built first: the listing gate reads it
    drift = mc().check(prog, libs["cpu"], cpu_chain(prog))
    if drift:
        print("\n".join(drift), file=sys.stderr)
        refuse.append(gate_hint(prog, drift).removeprefix("refusing: "))
    stale = stale_drivers(prog, led, bind, unit)
    if stale:
        tgt = f" --target {','.join(cpu_chain(prog))}" if TARGET else ""
        refuse.append(f"the end-to-end evidence of {', '.join(stale)} is not for this unit on {plat} (the sources, the "
                      f"binding, the golden data or the toolchain changed since): run `ilk check{tgt} --col {','.join(stale)}`")
    if refuse:
        die("refusing to publish:\n  " + "\n  ".join(refuse), 1)
    # a device library is published as lib<NAME>_<tier>.<engine class><SO> (libmayaz_agx.gpu.so): its tier and the
    # kind of engine it serves at a glance. Nothing links it by name; the manifest names it for every consumer.
    names = {libs["cpu"]: libs["cpu"].name}
    names |= {p: f"lib{prog.name}_{t}.{device_class(prog, bind, t)}{SO}" for t, p in libs["device"].items()}
    files = [libs["cpu"], *libs["device"].values()]
    for src in sorted((prog.path / "demo").glob("*.c")):
        exe = stage / src.stem
        _run(["gcc", *CFLAGS, f"-I{stage / 'gen'}", "-o", exe, src, f"-L{stage}", f"-l{prog.name}", f"-Wl,-rpath,{ORIGIN}",
              "-lm", "-lpthread", "-ldl"], f"demo {src.name}")
        files.append(exe)
        names[exe] = exe.name
    folder = platform_folder(prog)
    dest = prog.path / "bin" / folder
    if dest.exists() and read_manifest(dest).get("id") not in (plat, None):
        die(f"refusing to publish: bin/{folder}/ holds another platform ({read_manifest(dest)['id']}), not {plat}; "
            f"two CPU tiers share a README label", 1)
    tmp = dest.with_name(dest.name + ".tmp")
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True)
    for f in files:
        shutil.copy2(f, tmp / names[f])
    glibc = [] if DARWIN else sorted({tuple(map(int, v.split("."))) for f in files for v in
                    re.findall(r"GLIBC_(\d+\.\d+(?:\.\d+)?)", subprocess.run(["objdump", "-T", str(f)], capture_output=True, text=True).stdout)})
    pin = toolchain()
    floor = {"macos": (re.findall(r"minos (\S+)", subprocess.run(["otool", "-l", str(libs["cpu"])], capture_output=True,
                                                                  text=True).stdout) or [""])[0]} if DARWIN else \
            {"glibc": ".".join(map(str, glibc[-1])) if glibc else ""}
    rec = {"format": MANIFEST_FORMAT, "package": prog.name, "id": plat, "folder": folder,
           "host": {"os": platform.system().lower(), "arch": platform.machine(), "names": cpu_chain(prog)[:-1], **floor},
           "engine": engine_routes(prog, bind, {t: names[p] for t, p in libs["device"].items()}, libs["cpu"].name),
           "provenance": {"unit": unit, "binding": " ".join(f"{c}={t}" for c, t in bind.items()),
                          "built": time.strftime("%Y-%m-%d %H:%M"), "gcc": pin["gcc"], "glslc": pin.get("glslc") or ""},
           "sha256": {names[f]: _sha((tmp / names[f]).read_bytes()) for f in files}}
    bad = verify_routes(tmp, rec)
    if bad:
        shutil.rmtree(tmp, ignore_errors=True)
        die("refusing to publish: the routes do not reach their libraries:\n  " + "\n  ".join(bad), 1)
    (tmp / MANIFEST).write_text(manifest_toml(rec, prog))
    old = dest.with_name(dest.name + ".old")
    shutil.rmtree(old, ignore_errors=True)
    if dest.exists():
        dest.rename(old)
    tmp.rename(dest)
    shutil.rmtree(old, ignore_errors=True)
    for other in sorted((prog.path / "bin").iterdir()):   # the same identity under an older name: this replaces it
        if other != dest and other.is_dir() and read_manifest(other).get("id") == plat:
            shutil.rmtree(other)
            print(f"removed {rel_root(prog, other)}/ (the same platform, {plat}, under its old name)")
    floor_s = f"macOS ≥ {floor['macos']}" if DARWIN else f"glibc ≥ {floor['glibc']}"
    print(f"published {rel_root(prog, dest)}/ ({plat}): " + ", ".join(sorted(names.values())) + f" (unit {unit}, {floor_s})")
    for c in prog.columns:
        print(f"  ilk_{c.name:14s} <- {bind.get(c.name, '(none: kernel only)')}")
    for e, r in rec["engine"].items():
        print(f"  engine {e:5s} -> {r['lib']}: {r['driver']} ({r['tier']}" + (f"; handle {r['handle']})" if r["handle"] else ")"))
    return 0


# ----------------------------------------------------------------------------------------------- platform manifests
# bin/<folder>/platform.toml: what a published folder needs (host), how each engine is reached (engine.<name>), where
# it came from (provenance) and the sha256 of every file. It is TOML a stdlib parser reads (tomllib), written in a
# subset small enough for the runner's awk and bench.c's reader: [table] headers, then `key = value` lines whose value
# is a string, a number or a one-line array of strings, with no comment after the value. Consumers read it through
# one resolver per language (bin/<runner>, demo/bench.c, <package>_ctypes.py), never by hand: routing_lint enforces
# that. Folders published before it hold PLATFORM (key=value lines); the resolvers still read those, and
# `ilk migrate` writes their manifest without touching a binary.

MANIFEST, LEGACY_MANIFEST, MANIFEST_FORMAT = "platform.toml", "PLATFORM", "ilk-platform/1"


def drivers(prog) -> list:
    """The decision drivers and their engines, in spec order: the end-to-end columns. One that takes only the model
    handle is a base driver; every other is <base>_<engine> and takes that base driver's arguments plus one handle
    after the model. The first base driver in spec order is the package's primary entry point: its engines are cpu
    and <engine>. A package may declare further base drivers (dllm: denoise, then generate, UNRATIFIED 2026-12-06);
    their engines are named <base> and <base>_<engine>. -> [(column, engine)]"""
    cols = [c for c in prog.columns if end_to_end(c)]
    if not cols:                              # a package of cells only (common.ilk): no drivers, no engines
        return []
    ptrs = {c.name: [p for p in c.sig if p.kind == "ptr"] for c in cols}
    base = [c for c in cols if len(ptrs[c.name]) == 1]
    if not base:
        die("routing: no base driver (an end-to-end column taking only the model)")
    out = []
    for c in cols:
        if c in base:
            out.append((c, "cpu" if c is base[0] else c.name))
            continue
        fam = [b for b in base if c.name.startswith(b.name + "_")]
        b = max(fam, key=lambda b: len(b.name)) if fam else None
        if b is None or len(ptrs[c.name]) != 2 or [p.__dict__ for p in c.sig if p is not ptrs[c.name][1]] != \
                [p.__dict__ for p in b.sig] or c.sig[1] is not ptrs[c.name][1]:
            die(f"routing: driver {c.name} is not <base>_<engine> with a base driver's arguments and one handle after "
                f"the model (base drivers: {[b.name for b in base]})")
        e = c.name[len(b.name) + 1:]
        out.append((c, e if b is base[0] else f"{b.name}_{e}"))
    return out


def handle_kinds(prog) -> dict:
    """column -> the kind of handle its driver takes (None for the base driver). Drivers whose handle parameter has
    the same name share a kind, named after the first such driver's engine: decide_gpu's and decide_auto's `ag` is a
    gpu handle, decide_npu's `an` an npu handle. Its calls are <NAME>_<kind>_open, _close and _poison."""
    first, kinds = {}, {}
    for c, e in drivers(prog):
        hp = [p.name for p in c.sig if p.kind == "ptr"][1:]
        kinds[c.name] = first.setdefault(hp[0], e) if hp else None
    return kinds


def handle_syms(prog, kind) -> dict:
    return {k: f"{prog.name}_{kind}_{k}" if kind else "" for k in ("open", "close", "poison")}


def device_class(prog, bind: dict, tier: str) -> str:
    """The kind of engine a device tier's library serves (gpu, npu): the handle kind of the drivers bound to it."""
    kinds = {handle_kinds(prog)[c.name] for c, _ in drivers(prog) if bind.get(c.name) == tier} - {None}
    if len(kinds) != 1:
        die(f"routing: the {tier} tier serves {len(kinds)} handle kinds ({', '.join(sorted(map(str, kinds)))}), not one")
    return kinds.pop()


def engine_routes(prog, bind: dict, device_libs: dict, cpu_lib: str) -> dict:
    """engine -> its route: the library file, the driver symbol, the tier bound behind it, its handle's kind and
    calls, the engine whose self-test admits it (the handle's owner), and its golden tolerance. Derived from the
    binding and the spec's driver signatures; never from tier names or their order."""
    kinds, out = handle_kinds(prog), {}
    for c, e in drivers(prog):
        t = bind.get(c.name)
        if t is None or (t not in device_libs and t in prog.tiers and prog.tiers[t].kind == "device"):
            continue
        tol = [ev["tol"]["abs"] for ev in parse_ev(c.cell("ev") or "") if ev["kind"].split()[0] == "golden"]
        out[e] = {"column": c.name, "driver": f"ilk_{c.name}", "tier": t,
                  "lib": device_libs.get(t, cpu_lib), "handle": kinds[c.name] or "", **handle_syms(prog, kinds[c.name]),
                  "selftest": kinds[c.name] or "cpu", "tol": tol[0] if tol else 0.0}
    return out


def verify_routes(folder: Path, rec: dict) -> list:
    """Every route's driver and handle calls are defined in the library it names (not merely reachable through the
    CPU library it links). For the host that built the folder; returns the problems."""
    bad = []
    for e, r in rec["engine"].items():
        path = folder / r["lib"]
        try:
            lib = ctypes.CDLL(str(path))
        except OSError as x:
            bad.append(f"engine {e}: {x}")
            continue
        for sym in [r["driver"]] + [r[k] for k in ("open", "close", "poison") if r[k]]:
            where = defining_object(lib, sym)
            if where is None or Path(where).resolve() != path.resolve():
                bad.append(f"engine {e}: {sym} is {'not in ' + r['lib'] if where is None else 'defined in ' + where + ', not ' + r['lib']}")
    return bad


def defining_object(lib, sym: str):
    """The file that defines `sym` as `lib` resolves it (dladdr), or None."""
    class Info(ctypes.Structure):
        _fields_ = [("fname", ctypes.c_char_p), ("fbase", ctypes.c_void_p), ("sname", ctypes.c_char_p),
                    ("saddr", ctypes.c_void_p)]
    try:
        addr = ctypes.cast(getattr(lib, sym), ctypes.c_void_p)
    except AttributeError:
        return None
    dladdr = ctypes.CDLL(None).dladdr
    dladdr.argtypes = [ctypes.c_void_p, ctypes.POINTER(Info)]
    info = Info()
    return info.fname.decode() if dladdr(addr, ctypes.byref(info)) and info.fname else None


RETIRED_LABELS = {"t8103": "apple-m1", "t8132": "apple-m4"}   # CPU tiers since merged into aarch64 and aarch64_amx;
                                                                # folders published with them keep their names


def tier_label(prog, tier: str) -> str:
    """A CPU tier's name for browsing: its README's heading says `# <tier>: the <Label> tier ...`, slugged
    (aarch64_amx -> apple-amx, x86_64_v3 -> x86-64-v3); a retired tier's recorded label; else the tier's own name."""
    if tier not in prog.tiers:
        return RETIRED_LABELS.get(tier, tier)
    readme = prog.tiers[tier].find("README.md")
    head = readme.read_text().splitlines()[0] if readme else ""
    m = re.match(rf"#\s*{re.escape(tier)}\s*:\s*the\s+(.+?)\s+tier\b", head, re.I)
    return re.sub(r"[^a-z0-9]+", "-", (m.group(1) if m else tier).lower()).strip("-")


def folder_name(prog, osname: str, arch: str, cpu_tiers: list) -> str:
    """<os>-<arch>-<CPU build>: os as people say it (macos for darwin), then the CPU tiers' labels, or generic for
    the portable c99 build (linux-aarch64-apple-amx-neon, macos-arm64-generic)."""
    label = "-".join(tier_label(prog, t) for t in cpu_tiers) or "generic"
    return f"{'macos' if osname == 'darwin' else osname}-{arch}-{label}"


def platform_folder(prog) -> str:
    return folder_name(prog, platform.system().lower(), platform.machine(), cpu_chain(prog)[:-1])


def _toml_value(v) -> str:
    if isinstance(v, (list, tuple)):
        return "[" + ", ".join(json.dumps(str(x), ensure_ascii=False) for x in v) + "]"
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return repr(float(v))
    return json.dumps(str(v), ensure_ascii=False)


def _toml_key(k: str) -> str:
    return k if re.fullmatch(r"[A-Za-z0-9_-]+", k) else json.dumps(k, ensure_ascii=False)


def manifest_toml(rec: dict, prog=None) -> str:
    """The manifest in the subset above. Top-level scalars first, then each table; engine routes as engine.<name>."""
    name = (prog.name if prog else rec.get("package", "NAME"))
    lines = [f"# {rec['folder']} ({rec['id']}): published by `ilk build` from checked cells only. TOML (`{MANIFEST_FORMAT}`):",
             f"# bin/{name} matches [host], and every consumer reaches an engine through its [engine.<name>] route.",
             *[f"{k} = {_toml_value(v)}" for k, v in rec.items() if not isinstance(v, dict)]]
    for k, v in rec.items():
        if not isinstance(v, dict):
            continue
        subs = {s: r for s, r in v.items() if isinstance(r, dict)}
        if len(subs) < len(v):
            lines += ["", f"[{k}]", *[f"{_toml_key(s)} = {_toml_value(x)}" for s, x in v.items() if s not in subs]]
        for s, r in subs.items():
            lines += ["", f"[{k}.{_toml_key(s)}]", *[f"{_toml_key(a)} = {_toml_value(x)}" for a, x in r.items()]]
    return "\n".join(lines) + "\n"


def toml_loads(text: str) -> dict:
    """TOML: tomllib where Python has it (3.11+), else a reader of the subset `ilk build` writes ([table] headers,
    then `key = value` lines with a JSON-compatible string, array of strings or number)."""
    try:
        import tomllib
        return tomllib.loads(text)
    except ImportError:
        pass
    out = cur = {}
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        if s.startswith("["):
            cur = out
            for part in s[1:s.rindex("]")].split("."):
                cur = cur.setdefault(json.loads(part) if part.startswith('"') else part.strip(), {})
            continue
        k, v = (x.strip() for x in s.split(" = ", 1))
        cur[json.loads(k) if k.startswith('"') else k] = json.loads(v) if v[:1] in '"[' else float(v)
    return out


def read_manifest(folder: Path) -> dict:
    """A folder's manifest as a dict: platform.toml, or a legacy PLATFORM's fields (`legacy`: True), or {}."""
    if (folder / MANIFEST).is_file():
        return toml_loads((folder / MANIFEST).read_text())
    if (folder / LEGACY_MANIFEST).is_file():
        f = {}
        for line in (folder / LEGACY_MANIFEST).read_text().splitlines():
            if line.startswith("sha256 "):
                _, h, name = line.split(maxsplit=2)
                f.setdefault("sha256", {})[name] = h
            elif "=" in line and not line.startswith("#"):
                k, _, v = line.partition("=")
                f[k] = v
        return {"legacy": True, "id": folder.name, **f}
    return {}


def migrate_folder(prog, folder: Path, taken: set) -> dict:
    """The manifest for a folder published before platform.toml, from its PLATFORM: host and provenance as recorded,
    routes from its binding line and today's spec (driver names, handle kinds). The binaries and PLATFORM stay as they
    are, so the folder's own bench still runs; only the manifest is added and the folder gets its readable name."""
    old = read_manifest(folder)
    for name, h in old.get("sha256", {}).items():
        if not (folder / name).is_file() or _sha((folder / name).read_bytes()) != h:
            die(f"migrate: {folder.name}/{name} does not match the sha256 its PLATFORM records; rebuild it instead", 1)
    bind = dict(kv.split("=", 1) for kv in old.get("binding", "").split())
    so = ".dylib" if old["os"] == "darwin" else ".so"
    names = old.get("host", "").split()
    devs = {t: f"lib{prog.name}_{t}{so}" for t in old.get("devices", "").split()}
    if not bind:                         # a CPU-only folder that recorded no binding: its CPU tiers drive it
        bind = {c.name: (names or [BASE])[0] for c, e in drivers(prog) if e == "cpu"}
    folder_new = folder_name(prog, old["os"], old["arch"], names)
    if folder_new in taken:
        routes = engine_routes(prog, bind, devs, f"lib{prog.name}{so}")
        folder_new += "-cpu" if list(routes) == ["cpu"] else "-" + folder.name
    floor = {k: old[k] for k in ("glibc", "macos") if old.get(k)}
    prov = {k: old[k] for k in ("unit", "source", "binding", "built", "gcc", "glslc") if k in old}
    prov["migrated"] = f"from {LEGACY_MANIFEST} by `ilk migrate`, {time.strftime('%Y-%m-%d %H:%M')}; binaries unchanged"
    return {"format": MANIFEST_FORMAT, "package": prog.name, "id": folder.name, "folder": folder_new,
            "host": {"os": old["os"], "arch": old["arch"], "names": names, **floor},
            "engine": engine_routes(prog, bind, devs, f"lib{prog.name}{so}"),
            "provenance": prov, "sha256": old.get("sha256", {})}


def cmd_migrate(prog, dry: bool = False):
    """Give every folder under bin/ that has only a PLATFORM file its platform.toml and its readable name."""
    bindir = prog.path / "bin"
    done = {d.name for d in bindir.iterdir() if (d / MANIFEST).is_file()}
    todo = [p for p in bindir.iterdir() if (p / LEGACY_MANIFEST).is_file() and not (p / MANIFEST).is_file()]
    # the builds `ilk build` publishes (a binding, device libraries) claim their names first; strays get a suffix
    full = lambda p: (not read_manifest(p).get("binding"), -len(read_manifest(p).get("devices", "").split()), p.name)
    for d in sorted(todo, key=full):
        rec = migrate_folder(prog, d, done)
        done.add(rec["folder"])
        print(f"{d.name} -> {rec['folder']}: engines " + ", ".join(f"{e} ({r['tier']}, {r['lib']})" for e, r in rec["engine"].items()))
        if dry:
            continue
        (d / MANIFEST).write_text(manifest_toml(rec, prog))
        if rec["folder"] != d.name:
            d.rename(bindir / rec["folder"])
    return 0


ROUTING_WORDS = r"\bPLATFORM\b|platform\.toml|devices="   # and <NAME>_<KIND> for each handle kind (MAYAZ_GPU)


def routing_lint(prog) -> list:
    """No consumer reads a platform manifest or names a library, a device driver or a handle call by itself: only
    the resolvers do, between a line holding `ROUTING RESOLVER` and one holding `END ROUTING RESOLVER`. Scans the
    runner (bin/<NAME>), demo/, the package's Python boundary beside it (<root>/*.py) and the Python consumers in the
    folders beside that (<root>/*/*.py: servers, checks, adapters), not ilk itself, references or vendored code."""
    kinds = handle_kinds(prog)
    words = [ROUTING_WORDS, rf"\blib{prog.name}_", *[rf"\bilk_{c}\b" for c, k in kinds.items() if k],
             *[rf"\b{prog.name.upper()}_{k.upper()}\b" for k in set(kinds.values()) if k],
             *[rf"\b{prog.name}_{k}_(?:open|close|poison)\b" for k in set(kinds.values()) if k]]
    pat = re.compile("|".join(words))
    skip = {"ref", "refs", "third_party", "build", "notes"}   # references, vendored code (the tool lives outside)
    files = [prog.path / "bin" / prog.name, *sorted((prog.path / "demo").glob("*")), *sorted(prog.root.glob("*.py")),
             *sorted(f for f in prog.root.glob("*/*.py") if f.parent.name not in skip and not f.parent.name.startswith("."))]
    errs = []
    for f in files:
        if not f.is_file() or f.suffix in DOC_EXT:
            continue
        inside = False
        for n, line in enumerate(f.read_text(errors="replace").splitlines(), 1):
            if "END ROUTING RESOLVER" in line:
                inside = False
            elif "ROUTING RESOLVER" in line:
                inside = True
            elif not inside and (m := pat.search(line)):
                errs.append(f"{rel_root(prog, f)}:{n}: routing outside a resolver ({m.group(0)!r}): go through the "
                            f"ROUTING RESOLVER section of this file")
    return errs


def rel_root(prog, p: Path) -> str:
    return str(p.relative_to(prog.root))


# ----------------------------------------------------------------------------------------------- the glossing checker
# What a law means, how evidence runs, and the checks themselves (check_<name>). Which checks an edit here voids is worked
# out from the code ("Checks" in the docstring; `ilk checks` prints it), so there is no number to bump.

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


def law_namespace(home=None):
    """The names a \\law and an \\ev line may use: the general helpers below, then, for a column whose contract the
    package `home` owns, whatever that package's law_helpers hook adds (Mayaz: its executable spec, rope_rows,
    mask_bias). A package's own names win over the general ones."""
    import numpy as np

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
        return 0.5 * x * (1.0 + np.vectorize(math.erf)(x / np.sqrt(2.0)))

    def softmax0(s):
        s = s - s.max(0, keepdims=True)
        e = np.exp(s)
        return e / e.sum(0, keepdims=True)

    def rope_heads_rows(x, cos, sin, heads, hd):
        """x: [heads*hd, L] feature-major; cos, sin: [hd/2, L]. Rotate-half within each head of hd features."""
        y = x.copy()
        h2 = hd // 2
        for h in range(heads):
            a, b = x[h * hd: h * hd + h2], x[h * hd + h2: h * hd + hd]
            y[h * hd: h * hd + h2] = a * cos - b * sin
            y[h * hd + h2: h * hd + hd] = b * cos + a * sin
        return y

    def blk(A, K, N, ld, b):
        """the K x N matrix held in 32-wide blocks: element (k, j) at j//32*b + k*ld + j%32"""
        A = np.asarray(A).ravel()
        out = np.empty((K, N), np.float64)
        k = np.arange(K)[:, None] * ld + np.arange(32)[None, :]
        for j0 in range(0, N, 32):
            w = min(32, N - j0)
            out[:, j0:j0 + w] = A[(j0 // 32) * b + k][:, :w]
        return out

    ns = dict(np=np, ln0=ln0, blk=blk, gelu=gelu, softmax0=softmax0, rope_heads_rows=rope_heads_rows, ceil32=ceil32,
              inf=np.inf, null=None)
    own = hook(home, "law_helpers") if home is not None else None
    return {**ns, **(own(np) if own else {})}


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


def cell_call(lib, sym: str, kind: str):
    """How `check` calls a cell: `call(args) -> (x0, broken or None)`. A cell of a CPU tier (base or cpu) on AArch64
    goes through ilk/abicall.c: sentinels in x19..x29 and d8..d15, its own stack, and FPCR, SP and (Darwin) x18
    compared after; `broken` names what changed. Elsewhere (x86-64, device tiers, whose host code runs the GPU
    runtime) it's a plain ctypes call and `broken` is always None."""
    fn = getattr(lib, sym)
    abi = abi_library(Path(lib._name).parent) if kind in ("base", "cpu") else None   # built beside the cell's library
    if abi is None:
        fn.restype = ctypes.c_long
        return lambda args: (fn(*args), None)
    addr = ctypes.cast(fn, ctypes.c_void_p).value

    def call(args):
        words = (ctypes.c_uint64 * max(1, len(args)))(*[(a.value or 0) & (2 ** 64 - 1) for a in args])
        x0 = ctypes.c_uint64()
        broke = abi.ilk_abi_call(addr, words, len(args), ctypes.byref(x0))
        return ctypes.c_long(x0.value).value, (broke.decode() if broke else None)
    return call


FLOOR_GE = re.compile(r"((?:[A-Za-z_]\w*\s*,\s*)*[A-Za-z_]\w*)\s*(?:≥|>=)\s*(\d+)\b")
FLOOR_LE = re.compile(r"\b(\d+)\s*(?:≤|<=)\s*([A-Za-z_]\w*)")
FLOOR_LT = re.compile(r"\b(\d+)\s*(?:≤|<=)\s*[A-Za-z_]\w*\s*<\s*([A-Za-z_]\w*)\b")   # 0 ≤ ids < V: V ≥ 1


def cap_floors(c: Column, tier: str) -> dict:
    """{int: floor} for the ints \\cap gives a floor of at least 1 on this tier: `NAME ≥ k`, `A, B ≥ k`, `k ≤ NAME`
    (or >=, <=), k ≥ 1, and `k ≤ x < NAME` (NAME ≥ k + 1: `0 ≤ ids < V` says V ≥ 1). Text after `pre (T1, T2):` holds for those tiers only, up to the next `pre`; all other text
    holds for every tier."""
    parts = re.split(r"\bpre\s*(\([^)]*\))?\s*:", c.cell("cap") or "")
    scoped = [(None, parts[0])] + [(parts[i], parts[i + 1]) for i in range(1, len(parts) - 1, 2)]
    out = {}
    for scope, text in scoped:
        if scope and tier not in re.split(r"[,\s]+", scope.strip("()").strip()):
            continue
        found = [(n.strip(), int(m.group(2))) for m in FLOOR_GE.finditer(text) for n in m.group(1).split(",")]
        found += [(m.group(2), int(m.group(1))) for m in FLOOR_LE.finditer(text)]
        found += [(m.group(2), int(m.group(1)) + 1) for m in FLOOR_LT.finditer(text)]
        for n, k in found:
            if k >= 1:
                out[n] = max(k, out.get(n, 0))
    return out


def sizes(c: Column) -> set:
    """The int parameters that size something: a whole dimension of an array in the signature (`y[R, ld]`: R, ld),
    or the end of a slice from 0 in \\law (`y[:R, :L]`: R, L). Offsets, steps and counts of other things are not."""
    ints = {p.name for p in c.sig if p.kind == "int"}
    dims = {d.strip() for p in c.sig for d in p.dims}
    law = c.cell("law") or ""
    return {n for n in ints if n in dims or re.search(r"[\[,]\s*:\s*" + re.escape(n) + r"\b", law)}


def empty_lines(c: Column, tier: str, evs: list) -> list:
    """Empty sizes. For each size (sizes) that a `rand` line draws only from values ≥ 1, and that \\cap gives no
    floor of 1 on this tier (cap_floors), one more line: the first such `rand` line with that size set to 0,
    min(N, 4) cases. A case whose derived ints break a floor of \\cap is outside the contract and is not run
    (bias: L = 0 makes Lq = 0, and aarch64 asks Lq ≥ 4). A cell that can't take 0 fails here until \\cap says so."""
    ints = sizes(c)
    floors = cap_floors(c, tier)
    out, seen = [], set()
    for i, ev in enumerate(evs):
        m = re.match(r"rand\s+(\d+)", ev["kind"])
        if not m:
            continue
        for j, d in enumerate(ev["domain"]):
            if "∈" not in d:
                continue
            k, v = (s.strip() for s in d.split("∈", 1))
            if k not in ints or k in seen or k in floors:
                continue
            try:
                vals = [int(eval(x.strip(), {}, {})) for x in v.strip("{}").split(",")]
            except Exception:  # noqa: BLE001  (a value only the law namespace knows: not a plain size)
                continue
            if not vals or min(vals) < 1:
                continue
            seen.add(k)
            dom = list(ev["domain"])
            dom[j] = f"{k} ∈ {{0}}"
            out.append({"kind": f"rand {min(int(m.group(1)), 4)}", "domain": dom, "tol": ev["tol"],
                        "line": f"empty: {k} = 0 in \\ev line {i + 1}", "floors": floors})
    return out


def run_empty(lib, c: Column, tier: str, impl: str, evs: list, ns: dict, guarded: bool = False, call_kind=None):
    """The empty-size lines of a cell (empty_lines), run as `rand` lines: (cases, worst, failures, evidence lines)."""
    cases, worst, fails, kinds = 0, -math.inf, [], []
    for j, ev in enumerate(empty_lines(c, tier, evs)):
        n, w, f = run_cell(lib, c, impl, ev, ns, seed=3000 + j, guarded=guarded, call_kind=call_kind)
        cases, worst, fails = cases + n, max(worst, w), fails + f
        kinds.append(ev["line"] + f"  [{n} cases]")
    return cases, worst, fails, kinds


def run_cell(lib, c: Column, impl: str, ev: dict, ns: dict, seed: int, guarded: bool = False, call_kind: "str | None" = None):
    """One evidence line: returns (cases, worst excess, failures list). call_kind: the tier's kind, which picks how
    the cell is called (cell_call); `check` always passes it. None: a plain ctypes call."""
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
    call = cell_call(lib, f"ilk_{c.name}__{impl}", call_kind)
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
    n_cases, skipped = len(plan), 0
    for case in range(n_cases):
        ints = {k: plan[case][k] for k in enum}
        env = dict(ns, **ints)
        for k, v in derived:
            ints[k] = env[k] = eval(v, {}, env)
        if any(k in ints and ints[k] < f for k, f in ev.get("floors", {}).items()):
            skipped += 1                        # an empty-size case outside \cap (empty_lines)
            continue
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
        viol0 = ctypes.c_long.in_dll(lib, "ilk_guard_violations").value if guarded else 0
        ret, broke = call(args)
        ret = ret if c.ret == "long" else None
        if broke:
            fails.append(f"case {case} {ints}: the cell broke the calling convention: {broke}")
        if guarded and ctypes.c_long.in_dll(lib, "ilk_guard_violations").value != viol0:
            fails.append(f"case {case} {ints}: the GPU cell wrote outside a buffer (canary)")
        lenv = dict(env)
        for k, a in arrs.items():
            lenv[k] = None if a is None else (before[k].astype(np.float64) if before[k].dtype.kind == "f" else before[k].astype(np.int64))
        lenv["ret"] = ret
        for lhs, rhs in laws:
            try:
                with np.errstate(over="ignore", divide="ignore", invalid="ignore"):   # Accelerate's matmul raises
                    want = np.asarray(eval(rhs, {}, lenv), np.float64)                # spurious flags on macOS
            except Exception as e:  # noqa: BLE001
                return case, worst, [f"law '{lhs} = {rhs}' did not evaluate: {e!r}"]
            name = re.match(r"[A-Za-z_]\w*", lhs).group(0)
            got = np.asarray(eval(lhs, {}, dict(lenv, **{name: arrs[name].a.astype(np.float64)})), np.float64)
            if got.size == 0 and want.size == 0:     # an empty size: no value to compare, whatever the shapes
                continue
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
    return n_cases - skipped, worst, fails



EXH_CHUNK = 1 << 20        # floats per sweep chunk: the unit a verdict is computed, shared and remembered for
EXH_NEAR = 4               # near-misses kept per chunk and output (the largest share of the tolerance used)


def exh_domain(ev) -> tuple:
    dom = " ".join([ev["kind"]] + ev["domain"])
    m = re.search(r"\[([^,\]]+),\s*([^\]]+)\]", dom)
    return (float(m.group(1)), float(m.group(2))) if m else (-math.inf, math.inf)


def exh_inputs(ev, start):
    """The chunk of the domain that starts at float32 bit pattern `start`, in bit-pattern order."""
    import numpy as np
    lo, hi = exh_domain(ev)
    x = np.arange(start, start + EXH_CHUNK, dtype=np.uint64).astype(np.uint32).view(np.float32)
    with np.errstate(invalid="ignore"):
        return x[np.isfinite(x) & (x >= lo) & (x <= hi)]


def exh_starts(ev) -> list:
    """The chunks that can hold a float of the domain: float32 bit patterns are monotone in |x| within each sign,
    so [lo, hi] is at most two runs of patterns. Each run is widened by a chunk on both sides (lo and hi are
    compared in float64); exh_inputs still filters every float."""
    import numpy as np
    lo, hi = exh_domain(ev)
    big = float(np.finfo(np.float32).max)

    def bits(v):
        return int(np.array([min(max(v, -big), big)], np.float32).view(np.uint32)[0])
    runs = []
    if hi >= 0:
        runs.append((0, bits(max(lo, 0.0)), bits(hi), 0x7F800000))
    if lo <= 0:
        runs.append((0x80000000, bits(-0.0) if hi >= 0 else bits(hi), bits(lo), 0xFF800000))
    starts = set()
    for floor, a, b, ceil in runs:
        a, b = min(a, b), max(a, b)
        first = max(floor, (a // EXH_CHUNK - 1) * EXH_CHUNK)
        last = min(ceil, (b // EXH_CHUNK + 1) * EXH_CHUNK)
        starts.update(range(first, last + 1, EXH_CHUNK))
    return sorted(x for x in starts if x < 1 << 32)


def exh_want(c: Column, ns: dict, xs):
    """The law's right-hand side on xs, in float64: the reference, the same for every tier."""
    import numpy as np
    rhs = c.cell("law").strip().splitlines()[0].partition("=")[2]
    return np.asarray(eval(rhs.strip().replace("[:n]", ""), {}, dict(ns, x=xs.astype(np.float64))), np.float64)


def exh_judge(xs, got32, want, tol) -> dict:
    """One chunk's verdict and figures: a pure function of the inputs, the output bits, the reference and the
    tolerance, which is what lets a remembered verdict stand for the same output bits."""
    import numpy as np
    got = got32.astype(np.float64)
    with np.errstate(invalid="ignore"):
        err = np.abs(got - want)
        t = tol["abs"] + tol["rel"] * np.where(np.isfinite(want), np.abs(want), 0.0)
        ok = (err <= t) | ((got == want) & np.isinf(want))
    margin = np.where(np.isfinite(err), err - t, np.where(ok, -np.inf, np.inf))
    fin = np.isfinite(err)
    with np.errstate(over="ignore"):
        ulp = np.spacing(np.abs(want).astype(np.float32)).astype(np.float64)
    big = fin & (np.abs(want) > tol["abs"])      # relative and ulp figures only where the relative bound applies
    with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
        rel_ = np.where(big & (want != 0), err / np.abs(want), 0.0)
        ul = np.where(big & (ulp > 0), err / ulp, 0.0)
        used = np.where(fin, err / np.maximum(t, 1e-300), np.where(ok, 0.0, np.inf))
    bad = np.flatnonzero(~ok)
    k = int(np.argmax(rel_))
    near = np.argpartition(used, -EXH_NEAR)[-EXH_NEAR:] if used.size > EXH_NEAR else range(used.size)
    return {"n": int(xs.size), "worst": float(margin.max()), "nbad": int(bad.size),
            "fail": f"x={float(xs[bad[0]])!r}: got {got[bad[0]]!r} want {want[bad[0]]!r}" if bad.size else None,
            "max_abs": float(np.where(fin, err, 0.0).max()), "max_rel": float(rel_[k]), "at": float(xs[k]),
            "max_ulp": float(ul.max()), "nan": int(np.isnan(got).sum()), "near": sorted(float(xs[i]) for i in near)}


def exh_memo_key(c: Column, ev) -> str:
    """What a remembered chunk verdict depends on besides the chunk and its output bits: the code of the sweep and of
    ilk's law names (not the build, the call or another check), the package's law sources, the law, the evidence line
    (domain and tolerance), and the interpreter and libraries the reference is evaluated with."""
    import numpy as np
    libs = {"python": sys.version.split()[0], "numpy": np.__version__}
    try:
        import scipy
        libs["scipy"] = scipy.__version__
    except ImportError:  # pragma: no cover
        pass
    h = hashlib.sha256(law_identity(c.home))
    for part in ("exh memo 2", code_version("run_exh", "law_namespace"), c.cell("law") or "", ev["line"],
                 json.dumps(libs, sort_keys=True)):
        h.update(part.encode() + b"\0")
    return h.hexdigest()[:16]


def run_exh(cells: dict, c: Column, ev: dict, ns: dict, mfile=None, jobs=None) -> dict:
    """`exh f32 [lo, hi]` (or `exh f32 finite`): every float32 in the range, through each unary cell
    `out y[n] · in x[n] · int n` of `cells` ({tier: (lib, guarded, serial)}), in one sweep over chunks on threads.
    In each chunk every cell runs (its canaries, and a GPU cell's guards, are checked on every call); the reference
    is computed at most once, and only if some output is new; each distinct output is judged once. With mfile (a
    Path named by exh_memo_key), an output whose bits (blake2b-128) were judged before for that chunk reuses that
    verdict. NaN where the law is finite fails. A serial cell (a device tier's) runs one call at a time.
    Returns {tier: (count, worst excess, fails, stats)}, plus the sweep's counts under the key None."""
    import threading
    from concurrent.futures import ThreadPoolExecutor
    import numpy as np
    memo = json.loads(mfile.read_text()) if mfile and mfile.exists() else {}
    fns, locks = {}, {}
    for t, (lib, guarded, serial) in cells.items():
        fns[t] = getattr(lib, f"ilk_{c.name}__{t}")
        fns[t].restype = None
        locks[t] = threading.Lock() if serial else None
    count_lock = threading.Lock()
    info = {"judged": 0, "reused": 0, "references": 0}

    def call(t, xs):
        lib, guarded = cells[t][0], cells[t][1]
        n = xs.size
        pad = (-n) % 4
        xa = Arr((n + pad,), np.float32, fill=0.0)
        xa.a[:n] = xs
        if pad:
            xa.a[n:] = xs[0]
        y = Arr((n + pad,), np.float32)
        if locks[t]:
            locks[t].acquire()
        try:
            viol0 = ctypes.c_long.in_dll(lib, "ilk_guard_violations").value if guarded else 0
            fns[t](y.ptr(), xa.ptr(), ctypes.c_long(n + pad))
            gpu = guarded and ctypes.c_long.in_dll(lib, "ilk_guard_violations").value != viol0
        finally:
            if locks[t]:
                locks[t].release()
        out = ["the GPU cell wrote outside a buffer (canary)"] if gpu else []
        if not y.guards_ok():
            out.append("wrote outside y")
        return y.a[:n].copy(), out

    def chunk(start):
        xs = exh_inputs(ev, start)
        if xs.size == 0:
            return start, {}
        seen = dict(memo.get(str(start), {}))
        want, res, now = None, {}, {"judged": 0, "reused": 0, "references": 0}
        for t in cells:
            y, guard = call(t, xs)
            dig = hashlib.blake2b(y.tobytes(), digest_size=16).hexdigest()
            if dig in seen:
                now["reused"] += 1
            else:
                if want is None:
                    want = exh_want(c, ns, xs)
                    now["references"] += 1
                seen[dig] = exh_judge(xs, y, want, ev["tol"])
                now["judged"] += 1
            res[t] = (seen[dig], guard)
        with count_lock:
            for k, v in now.items():
                info[k] += v
            memo[str(start)] = seen
        return start, res

    with ThreadPoolExecutor(jobs or int(os.environ.get("ILK_JOBS", "0")) or min(8, os.cpu_count() or 1)) as ex:
        done = dict(ex.map(chunk, exh_starts(ev)))
    if mfile:                                  # every output judged per chunk, the 8 newest
        mfile.parent.mkdir(parents=True, exist_ok=True)
        tmp = mfile.with_suffix(".tmp")
        tmp.write_text(json.dumps({k: dict(list(v.items())[-8:]) for k, v in memo.items() if v}))
        os.replace(tmp, mfile)
    out = {None: info}
    for t in cells:
        count, worst, fails = 0, -math.inf, []
        st = {"max_abs": 0.0, "max_rel": 0.0, "max_ulp": 0.0, "at": None, "nan": 0}
        for start in sorted(done):              # domain order: the figures and failures run_exh always reported
            if t not in done[start]:
                continue
            r, guard = done[start][t]
            count += r["n"]
            worst = max(worst, r["worst"])
            st["nan"] += r["nan"]
            st["max_abs"] = max(st["max_abs"], r["max_abs"])
            st["max_ulp"] = max(st["max_ulp"], r["max_ulp"])
            if r["max_rel"] > st["max_rel"]:
                st["max_rel"], st["at"] = r["max_rel"], r["at"]
            fails += [f for f in guard if f not in fails]
            if r["fail"] and len(fails) < 3:
                fails.append(r["fail"])
        out[t] = (count, worst, fails, st)
    return out


@dataclass
class Bench:
    """One build of a package, ready for its checks: the libraries, and what the checks of a column share."""
    prog: Program
    libs: dict
    memos: "Path | None"                             # the sweep memos' folder; None: judge every output again
    names: dict = field(default_factory=dict)        # law namespaces, per package owning a contract
    sweeps: dict = field(default_factory=dict)       # (column, line) -> run_exh's result for every tier

    def lib(self, tier: str):
        return lib_for(self.libs, tier)

    def how(self, c: Column, tier: str) -> dict:
        """How run_cell calls this cell: a GPU kernel's guards, and the tier's kind."""
        return {"guarded": c.impl(tier).kind == "kernel", "call_kind": self.prog.tiers[tier].kind}


def law_names(b: Bench, c: Column) -> dict:
    """The column's law namespace, made once per bench. A function, not a method of Bench: a class is in a version whole,
    and the end-to-end checks don't use the law's helpers."""
    if c.home not in b.names:
        b.names[c.home] = law_namespace(c.home)
    return b.names[c.home]


def bench(prog, eff: dict, only=None, memos=None) -> Bench:
    """Build the package under the binding `eff`, and refuse when a built cell isn't its committed listing."""
    libs = write_build(prog, eff, scratch(prog))
    gate_listings(prog, libs["cpu"], only)
    return Bench(prog, libs, memos)


def checks_of(c: Column) -> dict:
    """{check: its \\ev lines [(index, line)], or None for a check that runs on every cell} for the checks this column's
    cells need. The first word of a line's kind, up to a `-`, names its check (golden-poisoned: golden)."""
    asked = {}
    for i, ev in enumerate(parse_ev(c.cell("ev") or "")):
        asked.setdefault(re.split(r"[\s-]", ev["kind"], maxsplit=1)[0], []).append((i, ev))
    out = {}
    for name, fn in list(globals().items()):
        if name.startswith(CHECK) and inspect.isfunction(fn):
            n = name.removeprefix(CHECK)
            if "lines" not in inspect.signature(fn).parameters:
                out[n] = None
            elif n in asked:
                out[n] = asked[n]
    return out


def judge(b: Bench, c: Column, tier: str) -> dict:
    """Every check the cell needs, and the verdict: it passes when none failed, every \\ev line has a check, and some case ran.
    Returns {cases, worst, fails, evidence}."""
    need = checks_of(c)
    cases, worst, fails, kinds = 0, -math.inf, [], []
    for n, lines in need.items():
        fn = globals()[CHECK + n]
        k, w, f, e = fn(b, c, tier) if lines is None else fn(b, c, tier, lines)
        cases, worst, fails, kinds = cases + k, max(worst, w), fails + f, kinds + e
    ran = {i for lines in need.values() if lines for i, _ in lines}
    for i, ev in enumerate(parse_ev(c.cell("ev") or "")):
        if i not in ran:
            fails.append(f"evidence kind '{ev['kind'].split()[0] if ev['kind'] else ev['kind']}' is not one ilk check runs")
            kinds.append(ev["line"] + "  [not run]")
    if not cases:
        fails.append("no evidence case ran")
    return {"cases": cases, "worst": worst, "fails": fails, "evidence": kinds}


def check_rand(b: Bench, c: Column, tier: str, lines: list):
    """Drawn cases against \\law: values, canaries, inputs left alone and, on AArch64, the calling convention (run_cell)."""
    cases, worst, fails, kinds = 0, -math.inf, [], []
    for i, ev in lines:
        n, w, f = run_cell(b.lib(tier), c, tier, ev, law_names(b, c), seed=1000 + i, **b.how(c, tier))
        cases, worst, fails = cases + n, max(worst, w), fails + f
        kinds.append(ev["line"] + f"  [{n} cases]")
    return cases, worst, fails, kinds


def check_empty(b: Bench, c: Column, tier: str):
    """Each size that \\cap lets be 0, at 0 (run_empty)."""
    return run_empty(b.lib(tier), c, tier, tier, parse_ev(c.cell("ev") or ""), law_names(b, c), **b.how(c, tier))


def check_exh(b: Bench, c: Column, tier: str, lines: list):
    """Every float32 of a range against \\law: one sweep for every tier (run_exh), the reference shared."""
    cases, worst, fails, kinds = 0, -math.inf, [], []
    for i, ev in lines:
        if (c.name, i) not in b.sweeps:
            t0 = time.time()
            here = {t: (b.lib(t), c.impl(t).kind == "kernel", b.prog.tiers[t].kind == "device")
                    for t in checked_tiers(b.prog) if c.impl(t) is not None}
            mfile = b.memos / f"{c.name}-{exh_memo_key(c, ev)}.json" if b.memos else None
            m = (b.sweeps.setdefault((c.name, i), run_exh(here, c, ev, law_names(b, c), mfile)))[None]
            print(f"     sweep {c.name}: {', '.join(here)} in {time.time() - t0:.1f}s · {m['references']} reference "
                  f"chunks · {m['judged']} outputs judged, {m['reused']} reused" + ("" if b.memos else " (fresh)"))
        n, w, f, st = b.sweeps[c.name, i][tier]
        cases, worst, fails = cases + n, max(worst, w), fails + f
        kinds.append(ev["line"] + f"  [{n} floats; max abs {st['max_abs']:.3g}, max rel {st['max_rel']:.3g} "
                     f"at x={st['at']}, max {st['max_ulp']:.1f} ulp, {st['nan']} NaN]")
        print(f"     exhaustive {n} floats: max abs {st['max_abs']:.3g} · max rel {st['max_rel']:.3g} "
              f"(x={st['at']}) · max {st['max_ulp']:.1f} ulp · {st['nan']} NaN")
    return cases, worst, fails, kinds


def check_golden(b: Bench, c: Column, tier: str, lines: list):
    """A driver end to end, by the package's golden hook (golden_check): golden N and golden-poisoned N."""
    cases, worst, fails, kinds = 0, -math.inf, [], []
    for _, ev in lines:
        f = golden_check(b.lib(tier), b.prog, c, tier, ev)
        want = re.match(r"\S+\s+(\d+)", ev["kind"])
        if want and int(want.group(1)) != f["cases"]:
            f["fails"].append(f"{ev['kind'].split()[0]}: {f['cases']} decisions ran, the evidence line promises {want.group(1)}")
        cases, worst, fails = cases + f["cases"], max(worst, f["worst"]), fails + f["fails"]
        kinds.append(ev["line"])
    return cases, worst, fails, kinds


def check_pairs(b: Bench, c: Column, tier: str, lines: list):
    """pairs N: the same items through one handle, back to back (the golden hook again)."""
    return check_golden(b, c, tier, lines)


def cmd_check(prog, only=None, fresh=False):
    """Run every check on every cell and record what was checked and by which version. The verdicts are judge's; here is
    only the ledger and what is printed."""
    led = load_ledger(prog)
    pin = toolchain()
    pin_id = _sha(json.dumps(pin, sort_keys=True).encode())[:12]
    led.setdefault("toolchains", {})[pin_id] = pin
    led.pop("toolchain", None)
    bind = binding(prog, led)
    eff = effective(prog, bind)
    unit = unit_hash(prog, eff)
    led["packages"][prog.name] = {"package": prog.path.name, "spec_sha256": _sha(prog.spec.read_bytes())[:16],
                                  "generator": prog.meta.get("generator"), "ratified": prog.meta.get("ratified")}
    unknown = sorted(set(only or []) - {c.name for c in prog.columns})
    if unknown:
        die(f"--col: no column {', '.join(unknown)}")
    b = bench(prog, eff, only, None if fresh else prog.root / "build" / "exh-memo")
    total_fail = 0
    for c in prog.columns:
        if only and c.name not in only:
            continue
        for tier in checked_tiers(prog):
            if c.impl(tier) is None:
                continue
            h, needs, key, t0 = cell_hash(prog, c, tier), needed_versions(c), lkey(c, tier), time.time()
            v = judge(b, c, tier)
            fails = v["fails"]
            total_fail += bool(fails)
            rec = {"status": "fail" if fails else "pass", "hash": h, "checks": needs, "cases": v["cases"], "worst_excess": v["worst"],
                   "evidence": v["evidence"], "fails": fails[:3], "checked": time.strftime("%Y-%m-%d %H:%M"), "toolchain": pin_id}
            if prog.tiers[tier].kind == "device":     # readable: which driver the evidence ran on
                rec["driver"] = device_identity(prog, tier)
            if end_to_end(c):                        # end-to-end evidence holds for one unit, per platform
                prev = led["cells"].get(key, {}).get("units", {})
                rec["units"] = {**prev, platform_name(prog): unit}
            if "bounded" in led["cells"].get(key, {}):   # earned by `ilk bounded`; valid while its hash and checks are the cell's
                rec["bounded"] = led["cells"][key]["bounded"]
            if "speed" in led["cells"].get(key, {}):     # bounded/speed.py; valid while its words are the cell's
                rec["speed"] = led["cells"][key]["speed"]
            led["cells"][key] = rec
            import labels
            pk = labels.proof_earns(prog.path, c.name, tier, led["cells"].get(labels.proof_key(prog.path, c.name, tier)))[0]
            top, missing, note = labels.earn_cell(rec if not fails else None, h, pk,
                                                  labels.current_law_label(prog.path, c.name) if pk else "draft",
                                                  checks=needs, bounded=bounded_identity(c))
            print(f"{'FAIL' if fails else top:10s} {key:34s} {v['cases']:5d} cases  worst excess over tol {v['worst']:+.2e}"
                  f"  ({time.time() - t0:.1f}s)" + ("" if fails else f"  missing: {', '.join(missing)}"))
            for f in fails[:3]:
                print(f"     {f}")
    if only is None:                          # a full check forgets cells whose implementation no longer exists
        live = {lkey(c, t) for c in prog.columns for t in c.impls}
        here = f"@{os_arch()}"                # another platform's records, and another package's, are their own
        for k in [k for k in led["cells"] if k.startswith(prog.name + ":") and k not in live
                  and (k.endswith(here) or "@" not in k)]:
            del led["cells"][k]
    led["history"].append({"at": time.strftime("%Y-%m-%d %H:%M:%S"), "cmd": "check", "package": prog.name, "only": only,
                           "generator": prog.meta.get("generator"), "failed": total_fail, "unit": unit, "platform": platform_name(prog),
                           "toolchain": pin_id})
    save_ledger(prog, led)
    return 1 if total_fail else 0


def cmd_checks(name=None) -> int:
    """Each check's version and what it covers, or (with NAME) every definition and file under that check's version."""
    names = [n.removeprefix(CHECK) for n, f in globals().items() if n.startswith(CHECK) and inspect.isfunction(f)] + ["bounded"]
    if name is not None and name not in names:
        die(f"checks: no check {name} (there are: {', '.join(names)})")
    for n in names if name is None else [name]:
        ver = code_version(*version_roots(n))
        cover = _ONCE["tool"].cover(version_roots(n))
        what = (inspect.getdoc(globals()[CHECK + n]) if CHECK + n in globals() else "the bounded harness (ilk/bounded)").splitlines()[0]
        print(f"{n:8s} {ver}  {len(cover):3d} definitions and files  {what}")
        if name is not None:
            print("\n".join(f"  {k}" for k in sorted(cover)))
    return 0


def golden_check(lib, prog, c, tier, ev):
    """End-to-end evidence for a driver column, run by the package's golden hook (its binding, its golden data, its
    comparison): golden N, golden-poisoned N (every arena NaN before each call), pairs N (one handle, back to back).
    The hook gets the cell's symbol, its handle calls ({kind, open, close, poison} or None), the evidence line and
    the weights, and returns {cases, worst, fails}."""
    fn = hook(prog, "golden")
    if fn is None:
        return {"cases": 0, "worst": -math.inf,
                "fails": [f"{ev['kind'].split()[0]}: the package has no golden hook ({prog.path.name}/{HOOKS})"]}
    kind = handle_kinds(prog)[c.name]
    return fn(lib, f"ilk_{c.name}__{tier}", {"kind": kind, **handle_syms(prog, kind)} if kind else None, ev,
              weights_file(prog))


# ----------------------------------------------------------------------------------------------- cage lint


# ----------------------------------------------------------------------------------------------- cage lint

def cmd_cap(prog):
    """Static cage lint of every CPU-tier assembly cell: a leaf (AArch64: no bl/blr/br/svc/hvc/smc, no system-register
    writes; x86-64: no call, syscall, sysenter, int or hlt, no indirect jump, and no MXCSR load unless \\cap declares
    `mxcsr`), no jump or tail call out of the cell,
    and no reach into global data (AArch64: adrp; x86-64: a %rip-relative operand) unless \\cap declares `globals`.
    Constants live inside the cell (AArch64: a table read with adr) or on its own stack (x86-64: immediates)."""
    led = load_ledger(prog)
    libs = write_build(prog, effective(prog, binding(prog, led)), scratch(prog))
    dis = subprocess.run(["objdump", "-d", "--no-show-raw-insn", str(libs["cpu"])], capture_output=True, text=True).stdout
    funcs, cur = {}, None
    for line in dis.splitlines():
        m = re.match(r"^[0-9a-f]+ <([^>]+)>:", line)
        if m:
            cur = m.group(1).removeprefix(SYM)
            funcs[cur] = []
            continue
        m = re.match(r"^\s*[0-9a-f]+:\s+(.*)$", line)
        if cur and m:
            funcs[cur].append(m.group(1).replace("\t", " ").strip())
    words, cur = {}, None                  # AArch64: each function's raw 32-bit words, to count AMX by its encoding
    if platform.machine() != "x86_64":
        for line in subprocess.run(["objdump", "-d", str(libs["cpu"])], capture_output=True, text=True).stdout.splitlines():
            m = re.match(r"^[0-9a-f]+ <([^>]+)>:", line)
            if m:
                cur = m.group(1).removeprefix(SYM)
                words[cur] = []
                continue
            m = re.match(r"^\s*[0-9a-f]+:\s+([0-9a-f]{8})\b", line)
            if cur and m:
                words[cur].append(int(m.group(1), 16))
    bad_any = 0
    x86 = platform.machine() == "x86_64"
    for t in cpu_chain(prog)[:-1]:
        for c in prog.columns:
            imp = c.impl(t)
            if imp is None or imp.kind != "asm":
                continue
            sym = f"ilk_{c.name}__{t}"
            ins = funcs.get(sym) or funcs.get(f"ilk_{c.name}") or []
            cap = c.cell("cap") or ""
            own = re.compile(rf"<{SYM}(?:{re.escape(sym)}|ilk_{re.escape(c.name)})[+>]")
            bad = []
            for i in ins:
                op = i.split()[0] if i.split() else ""
                if x86:
                    if op.startswith(("call", "syscall", "sysenter", "int", "hlt", "iret", "wrmsr")) or \
                            (op.startswith("j") and "*" in i):
                        bad.append(i)
                    if "%rip" in i and "globals" not in cap:
                        bad.append(i + "   (global reach)")
                    if op in ("ldmxcsr", "fldcw") and "mxcsr" not in cap:
                        bad.append(i + "   (floating-point control: \\cap must declare mxcsr)")
                    if op.startswith("j") and "<" in i and not own.search(i):
                        bad.append(i + "   (jump out)")
                    continue
                if op in ("bl", "blr", "br", "svc", "hvc", "smc", "eret") or op.startswith("msr"):
                    bad.append(i)
                if op == "adrp" and "globals" not in cap:
                    bad.append(i + "   (global reach)")
                if op == "b" and "<" in i and not own.search(i):
                    bad.append(i + "   (tail call out)")
            if x86:                                # what the cell is made of: 256-bit (AVX) instructions
                wide, unit = sum(1 for i in ins if "%ymm" in i), "ymm insns"
            else:
                # AMX: 0x00201000 + (op << 5) + register (corsix/amx); a cell's constant tables are not AMX words
                wide, unit = sum(1 for w in words.get(sym) or words.get(f"ilk_{c.name}") or [] if w & 0xFFFFFC00 == 0x00201000), "AMX words"
                if wide and "amx" not in t.split("_"):   # a tier's name is its requirement: only an amx tier needs AMX
                    bad.append(f"{wide} AMX words in the {t} tier, whose requirement does not include AMX")
            bad_any += bool(bad)
            led["cells"].setdefault(lkey(c, t), {})["cap"] = {
                "status": "fail" if bad else "pass", "hash": cell_hash(prog, c, t), "insns": len(ins),
                ("ymm" if x86 else "amx"): wide, "violations": bad[:5]}
            print(f"{'PASS' if not bad else 'FAIL'} cap {c.name:16s} {len(ins):5d} insns, {wide:4d} {unit}, leaf" +
                  ("" if not bad else f"; violations: {bad[:3]}"))
    save_ledger(prog, led)
    return 1 if bad_any else 0


# ----------------------------------------------------------------------------------------------- profile lens

def cmd_profile(prog, ids):
    led = load_ledger(prog)
    bind = effective(prog, binding(prog, led))
    libs = write_build(prog, bind, scratch(prog) / "prof", profile=True)
    lib = ctypes.CDLL(str(libs["cpu"]))
    work = hook(prog, "workload")
    if work is None:
        die(f"profile: the package has no workload hook ({prog.path.name}/{HOOKS})")
    base = next(c.name for c, e in drivers(prog) if e == "cpu")
    names = [c.name for c in prog.columns if bind.get(c.name) in cpu_chain(prog)]
    ns = (ctypes.c_double * len(names)).in_dll(lib, "ilk_prof_ns")
    calls = (ctypes.c_long * len(names)).in_dll(lib, "ilk_prof_calls")
    for ident in ids:
        label, run, close = work(lib, f"ilk_{base}", ident, weights_file(prog))
        for _ in range(3):
            run()
        for i in range(len(names)):
            ns[i], calls[i] = 0.0, 0
        reps = 10
        for _ in range(reps):
            run()
        close()
        tot = ns[names.index(base)] / reps
        print(f"{ident}: {label} · {base} {tot / 1000:.1f} µs per call (in C)")
        rows = sorted(((ns[i] / reps, calls[i] // reps, names[i]) for i in range(len(names)) if names[i] != base), reverse=True)
        for t, n, name in rows:
            if n:
                print(f"   {name:12s} {bind[name]:6s} {n:4d} calls {t / 1000:9.1f} µs  {100 * t / tot:5.1f}%")
        rest = tot - sum(r[0] for r in rows)
        print(f"   {'(driver)':12s} {'':6s} {'':4s}       {rest / 1000:9.1f} µs  {100 * rest / tot:5.1f}%")
    return 0


# ----------------------------------------------------------------------------------------------- merging evidence

def cmd_list(prog, cols=None, tiers=None, accept=False):
    """Compare each assembly cell's machine-code listing with the words this host's build produces (ilk/mcgate.py: the
    gate that check, build and prove run); exit 1 and print the listing diff on any difference. With --accept, write the
    listings instead (ilk/mc/mclist.py TIER_ISA tiers; from the ELF library of an AArch64 Linux host, a64cell.built_words),
    beside each cell's source. An existing listing's notes and annotations stay with their words (mclist.carry); one the
    subset refuses stops the command with file:line. A listing-only cell has nothing to accept."""
    import platform
    sys.path.insert(0, str(HERE))
    sys.path.insert(0, str(HERE / "mc"))
    import a64cell
    import mclist
    bad = [t for t in (tiers or []) if t not in mclist.TIER_ISA]
    if bad:
        die(f"list: no ISA table for tier {', '.join(bad)} (tiers with one: {', '.join(mclist.TIER_ISA)})")
    want = tiers or list(mclist.TIER_ISA)
    if not accept:
        os.nice(10)
        with tempfile.TemporaryDirectory() as tmp:
            libs = write_build(prog, effective(prog, binding(prog, load_ledger(prog))), Path(tmp) / "build")
            cells = mc().gated_cells(prog, [t for t in cpu_chain(prog) if t in want], cols)
            msgs = mc().check(prog, libs["cpu"], [t for t in cpu_chain(prog) if t in want], cols)
        if not cells:
            die(f"list: no assembly cell in {', '.join(want)} that this host builds" + (f" for column {', '.join(cols)}" if cols else ""))
        print("\n".join(msgs) if msgs else f"{len(cells)} listing(s) hold exactly the built words")
        return 1 if msgs else 0
    if sys.platform != "linux" or platform.machine() not in ("aarch64", "arm64"):
        die("list --accept: reads the AArch64 ELF library of this host's build (kinds need its mapping symbols); run it on an AArch64 Linux host")
    cells = [(c, t, c.impl(t)) for c in prog.columns if cols is None or c.name in cols for t in want
             if c.impl(t) and c.impl(t).kind == "asm" and not c.impl(t).listing]
    if not cells:
        die(f"list: no assembly cell in {', '.join(want)}" + (f" for column {', '.join(cols)}" if cols else ""))
    os.nice(10)                                   # a light build, kept out of the way of the desk it runs on
    words = a64cell.built_words(prog, [(c.name, t) for c, t, _ in cells])
    rc = 0
    for c, t, imp in cells:
        w, kinds = words[(c.name, t)]
        path = mc().listing_path(imp, c.name, t)
        try:
            changed, msgs = mclist.write_cell(path, f"ilk_{c.name}__{t}", w, kinds, mclist.TIER_ISA[t])
        except mclist.ListingError as ex:
            print(f"ilk: {ex}", file=sys.stderr)
            rc = 1
            continue
        print(f"{rel(prog, path)}: {len(w)} words ({kinds.count('d')} data), {'written' if changed else 'unchanged'}")
        for m in msgs:
            print(f"  carried: {m}")
    return rc


def cmd_words(path: str, kinds: bool = False):
    """A listing's words, one hex word per line: the reverse direction of `list`."""
    sys.path.insert(0, str(HERE / "mc"))
    import mclist
    try:
        lst = mclist.read_file(path)
    except mclist.ListingError as ex:
        print(f"ilk: {ex}", file=sys.stderr)
        return 1
    for w, k in zip(lst.words, lst.kinds):
        print(f"{w:08x} {k}" if kinds else f"{w:08x}")
    return 0


def cmd_merge(path: str, other: str, base: "str | None" = None):
    """Bring another ledger's evidence into the one beside PKG (or in the folder PKG), choosing per record and judging
    against the files of this checkout. The rule, and the git merge driver that shares it: ledgermerge.py."""
    sys.path.insert(0, str(HERE))
    import ledgermerge
    p = Path(path)
    root, name = (p.parent, p.name.removesuffix(".ilk")) if p.name.endswith(".ilk") else (p, "")
    mine = root / "ledger.json"
    read = lambda f: ledger_v2(json.loads(Path(f).read_text()), name)
    ours = read(mine) if mine.exists() else {"cells": {}, "history": [], "packages": {}}
    theirs = read(other)
    judge = ledgermerge.Judge(HERE, root, {**theirs.get("toolchains", {}), **ours.get("toolchains", {})})
    led, report, ok = ledgermerge.merge(ours, theirs, read(base) if base else None, judge)
    tmp = mine.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(led, indent=1, ensure_ascii=False) + "\n")
    os.replace(tmp, mine)
    ledgermerge.describe(report, ok)
    return 0 if ok else 1


# ----------------------------------------------------------------------------------------------- main

def summary(prog) -> str:
    chain = cpu_chain(prog)
    parts = []
    for t, T in prog.tiers.items():
        cells = [c.impl(t) for c in prog.columns if c.impl(t)]
        if T.kind == "device":
            what = f"{sum(i.kind == 'kernel' for i in cells)} kernels, {sum(i.kind == 'host' for i in cells)} host"
            what += f"; {device_probe(prog, t)[1]}" if t in buildable_device_tiers(prog) else "; not buildable here"
        elif T.kind == "empty":
            what = "no cells"
        else:
            what = f"{len(cells)} cells" + ("; used here" if t in chain and T.kind == "cpu" else "")
            if T.kind == "cpu" and T.find("_probe.c") and TARGET is None:
                what += f"; {cpu_probe(prog, t)[1]}"
        parts.append(f"{t} ({T.kind}: {what})")
    return (f"{prog.path.name}: {len(prog.columns)} columns in {len(prog.sentences)} sentences, aligned\n"
            f"  tiers: {', '.join(parts)}\n  CPU chain on this host: {' > '.join(chain)}"
            f"\n  device tiers used here: {', '.join(device_tiers(prog)) or 'none'}")


def main(argv):
    global TARGET
    argv = list(argv)
    if "--target" in argv:
        i = argv.index("--target")
        TARGET = argv[i + 1].split(",")
        del argv[i:i + 2]
    if argv[1:2] == ["checks"]:          # about the tool: no package
        return cmd_checks(argv[2] if len(argv) > 2 else None)
    if len(argv) < 3:
        print(__doc__)
        return 2
    cmd, path = argv[1], argv[2]
    if cmd == "wasm":    # a WebAssembly cell: gate, identity, published module (ilk/mc/wasmgate.py documents the convention)
        sys.path.insert(0, str(HERE / "mc"))
        import wasmgate
        return wasmgate.main(argv[2:])
    if cmd == "gloss":   # a listing's map, by a language model, cached beside it (ilk/mc/gloss.py documents the convention)
        sys.path.insert(0, str(HERE / "mc"))
        import gloss
        return gloss.main(argv[2:])
    if cmd == "elf":     # a program listing -> a static Linux ELF (ilk/mc/elf.py documents the convention)
        sys.path.insert(0, str(HERE / "mc"))
        import elf
        return elf.main(argv[2:])
    if cmd == "fmt":     # listings are files, not packages
        if path == "--from":
            return mc().mclist.main(["mclist"] + argv[1:])
        return mc().mclist.cmd_fmt([a for a in argv[2:] if a != "--check"], "--check" in argv)
    if cmd == "prove":   # proof files need no spec.ilk; the package only has to be a folder
        sys.path.insert(0, str(HERE))
        import prove
        return prove.run(path, argv[argv.index("--col") + 1].split(",") if "--col" in argv else None, fresh="--fresh" in argv)
    if cmd == "status":  # reads the ledger and the files; runs nothing
        sys.path.insert(0, str(HERE))
        import labels
        return labels.run_status(path)
    if cmd == "bounded":
        sys.path.insert(0, str(HERE))
        import labels
        return labels.run_bounded(path, argv)
    if cmd == "ratify":  # laws need no spec.ilk to be gated; the ledger beside the package is the only state
        sys.path.insert(0, str(HERE))
        import ratify
        cols = argv[argv.index("--col") + 1].split(",") if "--col" in argv else None
        return ratify.run(path, cols, sys.modules[__name__])
    if cmd == "merge":   # evidence, not a package: a package that doesn't align still takes its evidence
        return cmd_merge(path, argv[3], argv[argv.index("--base") + 1] if "--base" in argv else None)
    if cmd == "words":   # a listing is a file, not a package
        if path.endswith(".ilk.wasm.htm"):     # its own spans and -o (ilk/mc/wasm.py)
            return mc().mclist.main(["mclist"] + argv[1:])
        return cmd_words(path, "--kinds" in argv)
    prog = parse(path)
    errs = align(prog)
    errs += [] if errs else routing_lint(prog)
    if errs and cmd != "view":
        for e in errs:
            print(f"ilk: {e}", file=sys.stderr)
        return 2
    if cmd == "align":
        print(summary(prog))
        return 0
    if cmd == "view":
        print(lens(prog, argv[argv.index("--tier") + 1] if "--tier" in argv else "in"))
        return 0
    if cmd == "across":
        print(across(prog, argv[3]))
        return 0
    if cmd == "build":
        return cmd_build(prog)
    if cmd == "check":
        return cmd_check(prog, argv[argv.index("--col") + 1].split(",") if "--col" in argv else None,
                         fresh="--fresh" in argv)
    if cmd == "cap":
        return cmd_cap(prog)
    if cmd == "profile":
        return cmd_profile(prog, argv[3:])
    if cmd == "list":
        return cmd_list(prog, argv[argv.index("--col") + 1].split(",") if "--col" in argv else None,
                        argv[argv.index("--tier") + 1].split(",") if "--tier" in argv else None, "--accept" in argv)
    if cmd == "migrate":
        return cmd_migrate(prog, "--dry-run" in argv)
    if cmd == "bud":
        sys.path.insert(0, str(HERE))
        import bud
        return bud.run(prog, sys.modules[__name__])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
