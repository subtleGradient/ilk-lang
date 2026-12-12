"""ilk prove: check a package's formal laws and proofs with Lean. Stdlib only. Lean accepting a proof is not a label: each
result prints what it earns for the cell (labels.py), and with a ledger beside the package the run is recorded there as
`<pkg>:<col>/<tier>@proof`. Nothing here says "proved" unless a proof about the cell's words earned it.

    ilk.py prove PKG [--col C[,C2]] [--fresh]

Files (design: proto/notes/ilk-multifile-design.md §3):
    PKG/laws/<col>.ilk.lean         the column's formal law, agent-written, hardware-neutral, trusted through
                                    lean/RATIFY.md (artifacts in PKG/laws/<col>.ratify/). Shared definitions are
                                    in PKG/laws/_*.ilk.lean. Each law is a parameterless `def NAME : Prop := ...`.
    PKG/laws/<col>.<tier>.ilk.lean  optional: the law bound to one tier's machine model (`def law_<tier> : Prop`), the
                                    statement a proof about that tier's cell proves (RATIFY.md v2, "Clauses").
    PKG/impl/<tier>/<col>.ilk.lean  the proof about that tier's cell, AI-owned. For every law NAME it defines
                                    `theorem NAME_proof : NAME`. Lemmas are in PKG/impl/<tier>/_*.ilk.lean.

Lean files never import each other (a double extension is not a module name). For each proof ilk assembles ONE
generated file, in this order, and runs `lake env lean` on it from ilk/lean/:

    import IlkLean                          the ilk/lean library prelude (the only import)
    PKG/laws/_*.ilk.lean
    namespace <pkg>.<col> ... end           PKG/laws/<col>.ilk.lean
    cell_hook(...)                          the cell's words (ilk/a64cell.py's generated file), if it has any
    namespace <pkg>.<col> ... end           PKG/laws/<col>.<tier>.ilk.lean, if present: the tier's machine-level law
                                            (`law_<tier>`, RATIFY.md v2), which may name the cell's words
    PKG/impl/<tier>/_*.ilk.lean
    open <pkg>.<col>                        then PKG/impl/<tier>/<col>.ilk.lean, the proof
    example : <pkg>.<col>.NAME := NAME_proof    one per law, generated here: the proof is checked against the law's
                                            own statement, so a proof that restates a weaker law fails to typecheck.

For direct calls, a tier law may start with `-- @calls a b` naming same-package, same-tier leaf cells.
Their laws and words precede the caller's tier law; their proofs follow shared lemmas, each in its own
`<pkg>.<callee>.Proof` namespace. Re-elaborate the sources so a caller never trusts a ledger entry or a
postulated callee theorem. The generated text and subset checks include the dependencies.

Nonreturning profiles (labels.toml) fix the entire pre-proof environment and a conjunction of typed
obligations. Introduce that type before any implementation, then kernel-check wholeProgram_proof against
it and audit the composed theorem. Record the ELF and assumption identity separately from cell evidence.

Proof records (`<pkg>:<col>/<tier>@proof`, in the ledger beside the package; labels.py reads them):
  * Identity. A record holds a hash of every part the verdict depends on (labels.PROOF_PARTS): the generated text (law,
    cell words, proof), the ILK Lean library (model, decoder, lemmas), the subset files, the toolchain pin, and this
    checker. The loader (a64cell.py) is not a part: its output, the words, is. A change to any part voids the record; `ilk status` then names the part.
  * Reuse. A passing record whose parts are all current is printed as `reused` and Lean is not run (nor needed). --fresh
    runs it anyway. A package with no ledger beside it keeps no records, so it always runs.
  * Platform. A proof is about words, so it holds on every platform: a record made on tosh (x86-64, which cannot build
    the cell) counts for the cell on linux-aarch64 and darwin-arm64. What ties it to a platform's cell is the listing:
    labels.listing_drift requires the Lean words to equal the committed listing's (any host), and the listing gate in
    `check` and `build` requires each platform's built words to equal the same listing.
  * Never a substitute. A proof adds a rung; it replaces no \\ev line, `rand` included, and `ilk build` does not read it.
    The \\ev run goes through the real toolchain, calling convention and chip, and is judged by the NumPy \\law. The proof
    assumes the model of the chip and the law's Lean translation. They fail in different ways, and `rand` takes seconds.

Lean errors are mapped back to the file:line they came from. A law file's first line is its status. lean/RATIFY.md
defines it: `-- status: UNRATIFIED`, or `-- status: RATIFIED procedure v<N> <date> evidence:<16 hex of sha256(MANIFEST)>`,
which holds only while the ledger record `<pkg>:<col>/law@ratify` passes with that evidence hash. No person signs a law.
`ilk ratify` writes it. This reader recomputes the MANIFEST from the current law and artifacts (ratify.py) and shows
`ratified vN` only when they, MANIFEST, the status line and the ledger record agree. Otherwise it shows the highest
label earned (`cross-checked` when G3 passed for the current inputs, else `draft`) and what is missing or changed;
an older procedure shows `ratified v<old> (current v<new>)`. The earlier `sha256:` form is a `draft`. Labels:
labels.toml (law rungs). Display only: proofs are checked either way. Lean is found on PATH, then in ~/.elan/bin.
Exit 0: every proof passed (and there was one). 1: a proof failed. 2: usage or toolchain problem (no Lean, none found).

The subset gate (subset_gate.py; lists in lean/subset.toml, charter lean/SUBSET.md) runs first and needs no Lean: every
source file of the proof is checked in scope `pkg`, and the ILK library (lean/*.lean) in scope `lib`; a finding is
printed as file:line:col and fails the proof (exit 1) without running Lean. After Lean accepts a proof the driver's
`#print axioms` lines for each law and `<law>_proof` are judged against the exact axiom allowlist."""
from __future__ import annotations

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


def reusable(pkg, col, tier):
    """The claim of a record that still holds for the current files ("Proof records"), or "" when Lean must run."""
    import labels
    ledger = Path(pkg).resolve().parent / "ledger.json"
    if not ledger.is_file():
        return ""
    import json
    rec = json.loads(ledger.read_text()).get("cells", {}).get(labels.proof_key(pkg, col, tier))
    if not rec or rec.get("status") != "pass":
        return ""
    cur = labels.proof_inputs(pkg, col, tier)
    if cur is None or cur[0] != rec.get("inputs"):
        return ""
    if profile := labels.program_profile(pkg, col, tier):
        if not labels.program_current(profile, cur, rec):
            return ""
    return claim(pkg, col, tier, rec, law_status(pkg, col)[0]) + f"  (checked {rec.get('checked', '?')})"


def claim(pkg, col, tier, rec, law_lbl):
    """What a passing record earns, as one line."""
    import labels
    if labels.program_profile(pkg, col, tier):
        return labels.program_claim(pkg, col, tier, rec)
    kinds, note = labels.proof_earns(pkg, col, tier, rec)
    if not kinds:
        return f"earns: nothing (a proof that proves nothing about the cell: {note}); the cell's label is unchanged"
    top = "proved" if "proof-functional" in kinds else "footprint-proved"
    if top == "proved" and not law_lbl.startswith("ratified"):
        top = f"proved ({law_lbl} law)"
    return f"earns: {top}"


def report(pkg, col, tier, laws, law_lbl, lean_ok, checked=None):
    """The claim a Lean run earns, as one line, and the ledger record of it (only when a ledger sits beside the package,
    the way ratify does). Lean accepting a proof is not a label: only a proof whose law statements mention the cell's
    words earns `footprint-proved` / `proved` (labels.py); a placeholder earns nothing."""
    import labels
    rec = labels.proof_record(pkg, col, tier, law_lbl, lean_ok)
    if labels.program_profile(pkg, col, tier) and (not rec or checked != rec["inputs"]):
        raise ValueError("nonreturning inputs changed during proof; no receipt written")
    if rec is None:
        return "earns: nothing (the proof could not be assembled)"
    ledger = Path(pkg).resolve().parent / "ledger.json"
    if ledger.is_file():
        import json
        led = json.loads(ledger.read_text())
        led.setdefault("cells", {})[labels.proof_key(pkg, col, tier)] = rec
        tmp = ledger.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(led, indent=1, ensure_ascii=False) + "\n")
        os.replace(tmp, ledger)
    if not lean_ok:
        return "earns: nothing (the proof did not check)"
    return claim(pkg, col, tier, rec, law_lbl)


def law_status(pkg, col):
    """(label, note): see ratify.law_label."""
    import ratify    # lazily: ratify imports this module
    return ratify.law_label(pkg, col)


def tier_law_file(pkg, col, tier):
    """laws/<col>.<tier>.ilk.lean: the tier's machine-level statement (`law_<tier>`, lean/RATIFY.md v2, "Clauses"),
    the only law text that names a machine model. Optional. It is spliced after the cell's words, in the law's namespace,
    so it can name both the shapes of laws/<col>.ilk.lean and the cell; each `def NAME : Prop` in it needs a proof."""
    return Path(pkg) / "laws" / f"{col}.{tier}{EXT}"


def proof_files(pkg, cols=None):
    """(col, tier, proof path) for every impl/<tier>/<col>.ilk.lean, sorted; `_*` files are support, not proofs."""
    out = []
    for f in sorted(Path(pkg).glob("impl/*/*" + EXT)):
        col = f.name[:-len(EXT)]
        if not col.startswith("_") and (not cols or col in cols):
            out.append((col, f.parent.name, f))
    return out


def assemble(pkg, col, tier, proof):
    """-> (text, segments, laws, status): `generate`, with the law's label (law_status) as the status."""
    return *generate(pkg, col, tier, proof), law_status(pkg, col)


def callees(pkg, col, tier):
    f = tier_law_file(pkg, col, tier)
    header = f.read_text().partition("\n")[0].split() if f.is_file() else []
    if header[:2] != ["--", "@calls"]:
        return []
    names = header[2:]
    if not names or len(set(names)) != len(names) or col in names:
        raise ValueError(f"{f}: expected distinct leaf callees")
    for name in names:
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", name):
            raise ValueError(f"{f}: invalid callee {name}")
        law = tier_law_file(pkg, name, tier)
        for src in [law, Path(pkg) / "laws" / f"{name}{EXT}", Path(pkg) / "impl" / tier / f"{name}{EXT}"]:
            if not src.is_file():
                raise ValueError(f"{f}: missing callee source {src}")
        if law.read_text().partition("\n")[0].split()[:2] == ["--", "@calls"]:
            raise ValueError(f"{f}: {name} is not a leaf")
    return names


def generate(pkg, col, tier, proof):
    """-> (text, segments, laws) with segments = [(first generated line, source path, source first line)]
    and error text; raises ValueError for a missing law or a law file with no `def NAME : Prop`."""
    pkg = Path(pkg)
    law_path = pkg / "laws" / f"{col}{EXT}"
    if not law_path.is_file():
        raise ValueError(f"no formal law laws/{col}{EXT} for {col}/{tier}")
    law_text = law_path.read_text()
    laws = LAW_DEF.findall(law_text)
    tier_law = tier_law_file(pkg, col, tier)
    tier_text = tier_law.read_text() if tier_law.is_file() else ""
    if not laws and not LAW_DEF.findall(tier_text):
        raise ValueError(f"laws/{col}{EXT} defines no law (`def NAME : Prop := ...`)"
                         + (f", and neither does laws/{tier_law.name}" if tier_text else ""))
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
    deps = callees(pkg, col, tier)
    for name in deps:
        dep = f"{ident(pkg.name.removesuffix('.ilk'))}.{name}"
        path = pkg / "laws" / f"{name}{EXT}"
        binding = tier_law_file(pkg, name, tier)
        put(cell_hook(pkg, name, tier))
        out.append(f"namespace {dep}")
        put(path.read_text(), path)
        put(binding.read_text(), binding)
        out.append(f"end {dep}")
    if tier_text:
        out.append(f"namespace {ns}")
        put(tier_text, tier_law)
        out.append(f"end {ns}")
        laws = laws + LAW_DEF.findall(tier_text)
    import labels
    profile = labels.program_profile(pkg, col, tier)
    if profile:
        if labels.sha("\n".join(out) + "\n") != profile["contract"]:
            raise ValueError("nonreturning law, model binding or machine words changed; review the contract")
        statement = " ∧ ".join(f"_root_.{ns}.{name}" for name in profile["obligations"])
        out.append(f"def {profile['statement']} : Prop := {statement}")
    for f in sorted((pkg / "impl" / tier).glob("_*" + EXT)):
        put(f.read_text(), f)
    for name in deps:
        dep = f"{ident(pkg.name.removesuffix('.ilk'))}.{name}.Proof"
        path = pkg / "impl" / tier / f"{name}{EXT}"
        out.append(f"namespace {dep}")
        put(path.read_text(), path)
        out.append(f"end {dep}")
    out.append(f"open {ns}")
    put(proof.read_text(), proof)
    segs.append((len(out) + 1, "<law check generated by ilk prove>", 1))
    for law in laws:
        out.append(law_check(ns, law))
    if profile:
        out.append(f"theorem _root_.checkedProgram : _root_.{profile['statement']} := _root_.wholeProgram_proof")
    return "\n".join(out) + "\n", segs, laws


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


def lib_files(lean_dir=LEAN_DIR):
    """ILK's own Lean library: the root module and everything under IlkLean/ (scope `lib`)."""
    return [lean_dir / "IlkLean.lean"] + sorted((lean_dir / "IlkLean").rglob("*.lean"))


def proof_sources(pkg, col, tier, proof):
    """Every package file that `assemble` splices into the generated file for this proof."""
    pkg = Path(pkg)
    tier_law = tier_law_file(pkg, col, tier)
    deps = [src for name in callees(pkg, col, tier)
            for src in (pkg / "laws" / f"{name}{EXT}", tier_law_file(pkg, name, tier),
                        pkg / "impl" / tier / f"{name}{EXT}")]
    return (sorted((pkg / "laws").glob("_*" + EXT)) + deps + [pkg / "laws" / f"{col}{EXT}"]
            + ([tier_law] if tier_law.is_file() else [])
            + sorted((pkg / "impl" / tier).glob("_*" + EXT)) + [Path(proof)])


def listing_gate(pkg, proofs):
    """The listing gate (ilk/mcgate.py) for the cells being proved: each one's committed listing must hold the words this
    host builds, or the proof would be about words nobody built. Returns 0 (all hold, or nothing to gate), or 1 after
    printing the listing diff. A package without spec.ilk (the hello experiment) has no build, so no gate; a tier this
    host does not build (aarch64 on x86-64) is named and skipped."""
    pkg = Path(pkg)
    if not (pkg / "spec.ilk").is_file():
        return 0
    import ilk
    import mcgate
    prog = ilk.parse(str(pkg))
    want = {(c, t) for c, t, _ in proofs if t in mcgate.mclist.TIER_ISA}
    cells = [(c, t, i) for c, t, i in mcgate.gated_cells(prog, sorted({t for _, t in want})) if (c.name, t) in want]
    if not cells:
        return 0
    chain = ilk.cpu_chain(prog)
    skipped = sorted({f"{c.name}/{t}" for c, t, _ in cells if t not in chain})
    if skipped:
        print(f"prove: listing gate skipped for {', '.join(skipped)}: this host does not build that tier")
    cells = [x for x in cells if x[1] in chain]
    if not cells:
        return 0
    os.nice(10)
    with tempfile.TemporaryDirectory(prefix="ilk-gate-") as tmp:
        libs = ilk.write_build(prog, ilk.effective(prog, ilk.binding(prog, ilk.load_ledger(prog))), Path(tmp))
        bad = mcgate.check(prog, libs["cpu"], sorted({t for _, t, _ in cells}), sorted({c.name for c, _, _ in cells}))
    if bad:
        print("\n".join(bad), file=sys.stderr)
        print(f"ilk prove: refusing: {len(bad)} cell(s) whose built words are not the committed listing's (diff above); "
              f"`ilk list {pkg} --accept` takes the new words in for review", file=sys.stderr)
        return 1
    return 0


def run(pkg, cols=None, subset_path=None, fresh=False):
    """`subset_path`: another subset.toml, for tests only (there is deliberately no CLI flag). `fresh`: reuse no record."""
    import labels
    pkg = Path(pkg)
    t0 = time.monotonic()
    proofs = proof_files(pkg, cols)
    if not proofs:
        print(f"ilk prove: no impl/<tier>/<col>{EXT} proofs in {pkg}" + (f" for {','.join(cols)}" if cols else ""),
              file=sys.stderr)
        return 2
    try:
        cells = dict.fromkeys((name, tier) for col, tier, _ in proofs
                              for name in [col, *callees(pkg, col, tier)])
    except ValueError as e:
        print(f"ilk prove: refusing: {e}", file=sys.stderr)
        return 1
    drift = [f"{col}/{tier}: {why}" for col, tier in cells if (why := labels.listing_drift(pkg, col, tier))]
    if drift:
        print("ilk prove: refusing: " + "\n".join(drift), file=sys.stderr)
        return 1
    total = len(proofs)
    if not fresh and subset_path is None:
        for p in list(proofs):
            if held := reusable(pkg, p[0], p[1]):
                print(f"  reused  {p[0]}/{p[1]}  {held}")
                proofs.remove(p)
    if not proofs:
        print(f"prove: {total}/{total} reused from the ledger (no input changed; Lean not run) in {time.monotonic() - t0:.2f}s")
        return 0
    lake = find_tool("lake")
    if not lake:
        print("ilk prove: Lean not found (PATH or ~/.elan/bin); install elan and the pin in ilk/lean/lean-toolchain",
              file=sys.stderr)
        return 2
    linked = [(name, tier, pkg / "impl" / tier / f"{name}{EXT}")
              for col, tier, _ in proofs for name in callees(pkg, col, tier)]
    if listing_gate(pkg, proofs + linked):
        return 1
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
                profile = labels.program_profile(pkg, col, tier)
                checked = None
                if profile:
                    if subset_path is not None or status != "draft":
                        raise ValueError("nonreturning profile requires the pinned subset and draft law")
                    checked = {"text": labels.sha(text), **labels.shared_inputs()}
                    checked.update(labels.program_inputs(pkg, profile, checked["library"]))
            except (ValueError, OSError) as e:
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
            if profile:
                audited.extend([profile["statement"], "wholeProgram_proof", "checkedProgram"])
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
            try:
                earned = report(pkg, col, tier, laws, status, ok, checked)
            except ValueError as e:
                print(f"  FAIL  {label}  {e}")
                bad += 1
                continue
            print(f"  {'lean-ok' if ok else 'FAIL'}  {label}  {dt:.2f}s  laws: {', '.join(laws)}  [law: {status}"
                  f"{'; ' + note if note else ''}]")
            print(f"        {earned}")
            if not ok:
                bad += 1
                for n, why in ax_bad:
                    print(f"    axiom audit: {n}: {why}")
                if out:
                    print("\n".join("    " + ln for ln in out.splitlines()))
    print(f"prove: {len(proofs) - bad}/{len(proofs)} typechecked in {time.monotonic() - t0:.2f}s (subset gate {gate_t:.3f}s)")
    return 1 if bad else 0
