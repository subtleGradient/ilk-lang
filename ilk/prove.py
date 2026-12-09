"""ilk prove: check a package's formal laws and proofs with Lean. Stdlib only; writes nothing to the ledger.

    ilk.py prove PKG [--col C[,C2]]

Files (design: proto/notes/ilk-multifile-design.md §3):
    PKG/laws/<col>.ilk.lean         the column's formal law, agent-written, hardware-neutral, trusted through
                                    lean/RATIFY.md (artifacts in PKG/laws/<col>.ratify/). Shared definitions are
                                    in PKG/laws/_*.ilk.lean. Each law is a parameterless `def NAME : Prop := ...`.
    PKG/impl/<tier>/<col>.ilk.lean  the proof about that tier's cell, AI-owned. For every law NAME it defines
                                    `theorem NAME_proof : NAME`. Lemmas are in PKG/impl/<tier>/_*.ilk.lean.

Lean files never import each other (a double extension is not a module name). For each proof ilk assembles ONE
generated file, in this order, and runs `lake env lean` on it from ilk/lean/:

    import IlkLean                          the ilk/lean library prelude (the only import)
    PKG/laws/_*.ilk.lean
    namespace <pkg>.<col> ... end           PKG/laws/<col>.ilk.lean
    cell_hook(...)                          the cell's words (ilk/a64cell.py's generated file), if it has any
    PKG/impl/<tier>/_*.ilk.lean
    open <pkg>.<col>                        then PKG/impl/<tier>/<col>.ilk.lean, the proof
    example : <pkg>.<col>.NAME := NAME_proof    one per law, generated here: the proof is checked against the law's
                                            own statement, so a proof that restates a weaker law fails to typecheck.

Lean errors are mapped back to the file:line they came from. A law file's first line is its status. lean/RATIFY.md
defines it: `-- status: UNRATIFIED`, or `-- status: RATIFIED procedure v<N> <date> evidence:<16 hex of sha256(MANIFEST)>`,
which holds only while the ledger record `<pkg>:<col>/law@ratify` passes with that evidence hash. No person signs a law.
Until `ilk ratify` lands (.tasks/task-lawdd-ratify-tool.md), this reader still checks only the interim form
`RATIFIED <date> sha256:<16 hex of the rest of the file>`. It reports every other line as UNRATIFIED, including the
v1 form, and does the same when a RATIFIED law's text no longer matches its digest. Display only: proofs are checked
either way. Lean is found on PATH, then in ~/.elan/bin.
Exit 0: every proof passed (and there was one). 1: a proof failed. 2: usage or toolchain problem (no Lean, none found).

The subset gate (subset_gate.py; lists in lean/subset.toml, charter lean/SUBSET.md) runs first and needs no Lean: every
source file of the proof is checked in scope `pkg`, and the ILK library (lean/*.lean) in scope `lib`; a finding is
printed as file:line:col and fails the proof (exit 1) without running Lean. After Lean accepts a proof the driver's
`#print axioms` lines for each law and `<law>_proof` are judged against the exact axiom allowlist."""
from __future__ import annotations

import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import subset_gate

LEAN_DIR = Path(__file__).resolve().parent / "lean"
EXT = ".ilk.lean"
PRELUDE = "import IlkLean\n"
LAW_DEF = re.compile(r"^def\s+([A-Za-z_][\w']*)\s*:\s*Prop\b", re.M)


def find_tool(name):
    found = shutil.which(name)
    if found:
        return found
    cand = Path.home() / ".elan" / "bin" / name
    return str(cand) if cand.exists() else None


def ident(s):
    return re.sub(r"\W", "_", s)


def cell_hook(pkg, col, tier):
    """The cell's machine words for this column and tier, as Lean text spliced after the law and before the proof:
    the file ilk/a64cell.py generated (namespace IlkLean.A64.Cell.<Name>: `words`, `lines`, `sha256`; the naming rule
    is a64cell.cell_name). Empty when there is none: not an AArch64 assembly cell, or not generated yet. The
    library's root does not import these files, so the text is declared once. Annotations are not bound yet."""
    import a64cell
    f = a64cell.cell_file(pkg, col, tier)
    return f.read_text() if f.is_file() else ""


def law_check(ns, law):
    """The line that pins a proof to its law. The a64 lane may turn it into `Ilk.Holds cell pre law`."""
    return f"example : {ns}.{law} := {law}_proof"


def law_status(text):
    """('RATIFIED'|'UNRATIFIED', note) from the law file's first line."""
    first, _, rest = text.partition("\n")
    m = re.match(r"--\s*status:\s*RATIFIED\s+\S+\s+sha256:([0-9a-f]{16})\s*$", first)
    if not m:
        return "UNRATIFIED", ""
    if hashlib.sha256(rest.encode()).hexdigest()[:16] != m.group(1):
        return "UNRATIFIED", "digest no longer matches the law text"
    return "RATIFIED", ""


def proof_files(pkg, cols=None):
    """(col, tier, proof path) for every impl/<tier>/<col>.ilk.lean, sorted; `_*` files are support, not proofs."""
    out = []
    for f in sorted(Path(pkg).glob("impl/*/*" + EXT)):
        col = f.name[:-len(EXT)]
        if not col.startswith("_") and (not cols or col in cols):
            out.append((col, f.parent.name, f))
    return out


def assemble(pkg, col, tier, proof):
    """-> (text, segments, laws, status) with segments = [(first generated line, source path, source first line)]
    and error text; raises ValueError for a missing law or a law file with no `def NAME : Prop`."""
    pkg = Path(pkg)
    law_path = pkg / "laws" / f"{col}{EXT}"
    if not law_path.is_file():
        raise ValueError(f"no formal law laws/{col}{EXT} for {col}/{tier}")
    law_text = law_path.read_text()
    laws = LAW_DEF.findall(law_text)
    if not laws:
        raise ValueError(f"laws/{col}{EXT} defines no law (`def NAME : Prop := ...`)")
    ns = f"{ident(pkg.name.removesuffix('.ilk'))}.{ident(col)}"
    out, segs = [], []

    def put(text, src=None):
        if src is not None:
            segs.append((len(out) + 1, src, 1))
        out.extend(text.rstrip("\n").split("\n") if text.strip() else [])

    put(PRELUDE)
    for f in sorted((pkg / "laws").glob("_*" + EXT)):
        put(f.read_text(), f)
    out.append(f"namespace {ns}")
    put(law_text, law_path)
    out.append(f"end {ns}")
    put(cell_hook(pkg, col, tier))
    for f in sorted((pkg / "impl" / tier).glob("_*" + EXT)):
        put(f.read_text(), f)
    out.append(f"open {ns}")
    put(proof.read_text(), proof)
    segs.append((len(out) + 1, "<law check generated by ilk prove>", 1))
    for law in laws:
        out.append(law_check(ns, law))
    return "\n".join(out) + "\n", segs, laws, law_status(law_text)


def remap(msg, gen, segs, base):
    """Rewrite `<gen>:LINE:COL` in Lean's output to `<source>:LINE:COL`."""
    def sub(m):
        n = int(m.group(2))
        for start, src, first in reversed(segs):
            if n >= start:
                if isinstance(src, Path):
                    src = src.relative_to(base) if base in src.parents else src
                    return f"{src}:{n - start + first}:{m.group(3)}"
                return f"{src}:{m.group(3)}"
        return m.group(0)
    return re.sub(rf"({re.escape(str(gen))}):(\d+):(\d+)", sub, msg)


def lib_files():
    """ILK's own Lean library: the root module and everything under IlkLean/ (scope `lib`)."""
    return [LEAN_DIR / "IlkLean.lean"] + sorted((LEAN_DIR / "IlkLean").rglob("*.lean"))


def proof_sources(pkg, col, tier, proof):
    """Every package file that `assemble` splices into the generated file for this proof."""
    pkg = Path(pkg)
    return (sorted((pkg / "laws").glob("_*" + EXT)) + [pkg / "laws" / f"{col}{EXT}"]
            + sorted((pkg / "impl" / tier).glob("_*" + EXT)) + [Path(proof)])


def run(pkg, cols=None, subset_path=None):
    """`subset_path`: another subset.toml, for tests only (there is deliberately no CLI flag)."""
    pkg = Path(pkg)
    lake = find_tool("lake")
    if not lake:
        print("ilk prove: Lean not found (PATH or ~/.elan/bin); install elan and the pin in ilk/lean/lean-toolchain",
              file=sys.stderr)
        return 2
    proofs = proof_files(pkg, cols)
    if not proofs:
        print(f"ilk prove: no impl/<tier>/<col>{EXT} proofs in {pkg}" + (f" for {','.join(cols)}" if cols else ""),
              file=sys.stderr)
        return 2
    env = dict(os.environ)
    env["PATH"] = str(Path(lake).parent) + os.pathsep + env.get("PATH", "")
    subset = subset_gate.load_subset(subset_path)
    t0 = time.monotonic()
    lib_bad = subset_gate.check_files(lib_files(), "lib", subset, LEAN_DIR.parent.parent)
    gate_t = time.monotonic() - t0
    if lib_bad:
        print("\n".join(f"  {f}" for f in lib_bad))
        print(f"prove: the ILK Lean library is outside the subset ({len(lib_bad)} finding(s)); nothing was run")
        return 1
    cache = {}
    b = subprocess.run([lake, "build"], cwd=LEAN_DIR, env=env, capture_output=True, text=True)
    if b.returncode:
        print(b.stdout + b.stderr, file=sys.stderr)
        print("ilk prove: building the IlkLean library failed", file=sys.stderr)
        return 2
    print(f"prove: IlkLean library ready ({time.monotonic() - t0:.2f}s)")
    bad = 0
    with tempfile.TemporaryDirectory(prefix="ilk-prove-") as tmp:
        for col, tier, f in proofs:
            t = time.monotonic()
            label = f"{col}/{tier}"
            try:
                text, segs, laws, (status, note) = assemble(pkg, col, tier, f)
            except ValueError as e:
                print(f"  FAIL  {label}  {e}")
                bad += 1
                continue
            tg = time.monotonic()
            bad_src = []
            for src in proof_sources(pkg, col, tier, f):
                if src not in cache:
                    cache[src] = (subset_gate.check_files([src], "pkg", subset, pkg.parent) if src.is_file() else [])
                bad_src.extend(cache[src])
            gate_t += time.monotonic() - tg
            if bad_src:
                print(f"  FAIL  {label}  outside the Lean subset ({len(bad_src)} finding(s)); Lean not run")
                print("\n".join(f"    {x}" for x in bad_src))
                bad += 1
                continue
            ns = f"{ident(pkg.name.removesuffix('.ilk'))}.{ident(col)}"
            audited = [x for law in laws for x in (f"{ns}.{law}", f"{law}_proof")]
            text += subset_gate.audit_text(audited)
            gen = Path(tmp) / f"{ident(pkg.name)}__{ident(col)}__{ident(tier)}.lean"
            gen.write_text(text)
            r = subprocess.run([lake, "env", "lean", str(gen)], cwd=LEAN_DIR, env=env, capture_output=True, text=True)
            dt = time.monotonic() - t
            out = remap((r.stdout + r.stderr).strip(), gen, segs, pkg)
            tg = time.monotonic()
            ax_bad = subset_gate.audit_axioms(r.stdout + r.stderr, audited, subset) if r.returncode == 0 else []
            gate_t += time.monotonic() - tg
            ok = r.returncode == 0 and not ax_bad and "sorry" not in out   # `sorry` is only a warning to Lean
            print(f"  {'PASS' if ok else 'FAIL'}  {label}  {dt:.2f}s  laws: {', '.join(laws)}  [{status}"
                  f"{': ' + note if note else ''}]")
            if not ok:
                bad += 1
                for n, why in ax_bad:
                    print(f"    axiom audit: {n}: {why}")
                if out:
                    print("\n".join("    " + ln for ln in out.splitlines()))
    print(f"prove: {len(proofs) - bad}/{len(proofs)} passed in {time.monotonic() - t0:.2f}s (subset gate {gate_t:.3f}s)")
    return 1 if bad else 0
