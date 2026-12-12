"""labels: the honest-label ladder (data: labels.toml) and what each ilk command prints from it. Stdlib only.

    ilk.py status PKG                  one line per column/tier/platform (cells), per proof and per law: the highest
                                       label earned and the labels still missing. Reads proto/ledger.json and the
                                       package files; runs no compiler, no checker, no Lean, no model.
    ilk.py bounded PKG --col C --tier T --domain TEXT --count N --artifact PATH
                                       record `bounded` evidence on this platform's passing record of the cell. The
                                       claim is for the cell's current hash and the stated domain only.

Convention (AGENTS.md, "Progressive refinement, honest labels"; the ladder, minimum standards and evidence kinds are in
labels.toml, the one source):
  * A cell's label is the highest rung whose evidence is present for the CURRENT inputs, from checks at their CURRENT
    version (ilk.py, "Checks"). A record whose hash no longer matches the files, or that names no checks, earns nothing above
    `built`. A needed check that is new or has changed since the record is listed as missing, on every platform. A record from another platform is shown as recorded and marked
    `unverified here` (the hash depends on the platform's build identity, which this host cannot reproduce).
  * Proof records live in the ledger as `<pkg>:<col>/<tier>@proof` (written by `ilk prove` when a ledger sits beside
    the package) and hold: inputs (one sha256 per part of everything the verdict depends on: PROOF_PARTS), per law
    whether its statement mentions the cell's words, and the law's label then (history; the label shown is recomputed).
    The rules for a record are in prove.py's docstring, "Proof records". A proved `law_<tier>` (laws/<col>.<tier>.ilk.lean, RATIFY.md v2) earns the
    rung of each shape its statement applies, if it also says the run returns. Otherwise only the laws named `footprint` and `functional` can earn
    `footprint-proved` / `proved`, and only when they mention the cell's words. A proof that restates the reference
    on a small input (a placeholder) earns nothing.
  * `proved` against a law that is not ratified prints `proved (<law label> law)`.
"""
from __future__ import annotations

import hashlib
import re
import sys
import time
import tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
PATH = HERE / "labels.toml"
FOOTPRINT_LAW, FUNCTIONAL_LAW = "footprint", "functional"


def load(path=None) -> dict:
    return tomllib.loads(Path(path or PATH).read_text(encoding="utf-8"))


def cell_ladder(path=None) -> list:
    return [r["label"] for r in load(path)["cell"]]


def law_ladder(path=None) -> list:
    return [r["label"] for r in load(path)["law"]]


def sha(s) -> str:
    return hashlib.sha256(s if isinstance(s, bytes) else s.encode()).hexdigest()


# ------------------------------------------------------------------------------------------------- evidence kinds

def record_kinds(rec, void=()) -> set:
    """The evidence kinds a ledger record's `evidence` lines ran (rand, exh, golden), without those of the checks in
    `void` (a line's check is its kind's first word up to a `-`: ilk.py, "Checks")."""
    out = set()
    for line in (rec or {}).get("evidence", []):
        kind = re.split(r"[\s:]", line.strip(), maxsplit=1)[0]
        if kind.split("-")[0] in void:
            continue
        if kind == "rand":
            out.add("rand")
        elif kind == "exh":
            out.add("exh")
        elif kind in ("golden", "golden-poisoned", "pairs"):
            out.add("golden")
    return out


def strip_comments(text: str) -> str:
    text = re.sub(r"/-.*?-/", "", text, flags=re.S)
    return re.sub(r"--[^\n]*", "", text)


def law_bodies(law_text: str) -> dict:
    """{law name: statement text without comments} for every `def NAME : Prop` in a law file."""
    import prove
    text = strip_comments(law_text)
    starts = [(m.start(), m.group(1)) for m in prove.LAW_DEF.finditer(text)]
    stops = sorted(m.start() for m in re.finditer(r"^(def|theorem|namespace|end|lemma|instance|example)\b", text, re.M))
    out = {}
    for pos, name in starts:
        nxt = [s for s in stops if s > pos]
        out[name] = text[pos:(nxt[0] if nxt else len(text))]
    return out


def about_cell(body: str, check_line: str, words) -> bool:
    """Does a law's statement (or the generated line that pins the proof to it) mention the cell's words? `words` is
    the markers: the cell's Lean name and the `words` / `Holds` vocabulary of lean/IlkLean/A64."""
    return any(re.search(rf"\b{re.escape(w)}\b", body + "\n" + check_line) for w in words)


def tier_law_kinds(body: str) -> list:
    """The evidence kinds a proved `law_<tier>` earns, read off its statement (labels.toml, "law_<tier>"): it must say
    that the run returns (an `∃` before `Returns`: a statement about "every run that returns" is also true of a cell
    that never does), and it earns the rung of each shape it applies, `footprint` and `functional`. A lexical check,
    like `about_cell`: what the statement means is the ratification procedure's business."""
    if not re.search(r"∃[^∀]*?\bReturns\b", body, flags=re.S):
        return []
    return [k for k, shape in (("proof-footprint", FOOTPRINT_LAW), ("proof-functional", FUNCTIONAL_LAW))
            if re.search(rf"\b{shape}\b", body)]


def proof_bodies(pkg, col, tier) -> dict:
    """{law: statement} over the files a proof's laws come from: laws/<col>.ilk.lean and laws/<col>.<tier>.ilk.lean."""
    import prove
    pkg = Path(pkg)
    out = law_bodies((pkg / "laws" / f"{col}{prove.EXT}").read_text())
    tier_law = prove.tier_law_file(pkg, col, tier)
    if tier_law.is_file():
        out.update(law_bodies(tier_law.read_text()))
    return out


def cell_words(pkg, col, tier) -> list:
    import a64cell
    return [a64cell.cell_name(pkg, col, tier), "words", "Holds"]


# ------------------------------------------------------------------------------------------------- proofs

# What a proof verdict depends on, part by part; a record holds one hash for each, so a stale one can name the part.
PROOF_PARTS = {
    "text": "the law, the cell's words or the proof",            # the generated file prove.assemble builds
    "library": "the ILK Lean library (model, decoder, lemmas)",  # what `import IlkLean` means; Cell/ files are in `text`
    "subset": "the subset (subset.toml, SUBSET.md, ADMISSIONS.md)",
    "toolchain": "the Lean toolchain pin",
    "gate": "the checker (prove.py, subset_gate.py, labels.py)",
}

def proof_key(pkg, col, tier) -> str:
    return f"{Path(pkg).name.removesuffix('.ilk')}:{col}/{tier}@proof"


def shared_inputs(lean_dir=None) -> dict:
    """The parts of a proof's identity that every proof shares: hashes of files, by path under ilk/."""
    import prove
    lean = Path(lean_dir or prove.LEAN_DIR)
    cells = lean / "IlkLean" / "A64" / "Cell"
    groups = {"library": [lean / "lakefile.toml"] + [f for f in prove.lib_files(lean) if cells not in f.parents],
              "subset": [lean / n for n in ("subset.toml", "SUBSET.md", "ADMISSIONS.md")],
              "toolchain": [lean / "lean-toolchain"],
              "gate": [HERE / "prove.py", HERE / "subset_gate.py", HERE / "labels.py"]}
    return {part: sha("".join(f"{f.name if part == 'gate' else f.relative_to(lean)}\0{sha(f.read_bytes())}\n" for f in files))
            for part, files in groups.items()}


def listing_drift(pkg, col, tier) -> str:
    """Why the proof's words are not the committed listing's, or "". The listing gate ties the listing to the words each
    platform builds; this ties the Lean words to the listing, on any host. No listing or no Lean words: nothing to say."""
    import a64cell
    import mcgate
    mclist = mcgate.mclist
    words = a64cell.cell_file(pkg, col, tier)
    if tier not in mclist.TIER_ISA or not words.is_file():
        return ""
    lst = Path(pkg) / "impl" / tier / f"{col}.ilk.{mclist.TIER_ISA[tier]}.htm"
    if not lst.is_file():
        return ""
    try:
        same = list(mclist.words_of(lst)) == a64cell.file_words(words)
    except mclist.ListingError as ex:
        return str(ex)
    return "" if same else f"{words.name} does not hold the words of {lst.name}: regenerate it with ilk/a64cell.py"


def program_profile(pkg, col, tier):
    return load().get("nonreturning", {}).get(proof_key(pkg, col, tier))


def program_inputs(pkg, profile, library):
    """The statement pins the exact loader/ABI model; the two files are independently pinned too."""
    if library != profile["library"]:
        raise ValueError("nonreturning model changed; review the contract")
    for field, digest in (("executable", "elf"), ("source", "listing")):
        path = Path(pkg) / profile[field]
        if sha(path.read_bytes()) != profile[digest]:
            raise ValueError(f"nonreturning {digest} differs from the checked contract: {path}")
    return {"profile": sha(PATH.read_bytes()), "contract": profile["contract"],
            "elf": profile["elf"], "listing": profile["listing"]}


def proof_inputs(pkg, col, tier, proof=None):
    """({part: sha256} over PROOF_PARTS, laws mention-map) for the current files, or None when it cannot be built."""
    import prove
    pkg = Path(pkg)
    proof = proof or pkg / "impl" / tier / f"{col}{prove.EXT}"
    try:
        text, _segs, laws = prove.generate(pkg, col, tier, proof)
        inputs = {"text": sha(text), **shared_inputs()}
        if profile := program_profile(pkg, col, tier):
            inputs.update(program_inputs(pkg, profile, inputs["library"]))
    except (ValueError, OSError):
        return None
    ns = f"{prove.ident(pkg.name.removesuffix('.ilk'))}.{prove.ident(col)}"
    bodies = proof_bodies(pkg, col, tier)
    words = cell_words(pkg, col, tier)
    about = {law: about_cell(bodies.get(law, ""), prove.law_check(ns, law), words) for law in laws}
    return inputs, about


def statement_kinds(pkg, col, tier, about: dict) -> list:
    """The evidence kinds the current law statements earn once proved (labels.toml, "proof-*" and "law_<tier>")."""
    if program_profile(pkg, col, tier):
        return []  # The returning-cell lexical test never classifies a server.
    earns = [k for k, law in (("proof-footprint", FOOTPRINT_LAW), ("proof-functional", FUNCTIONAL_LAW)) if about.get(law)]
    tier_law = f"law_{tier}"
    if about.get(tier_law):
        earns += [k for k in tier_law_kinds(proof_bodies(pkg, col, tier).get(tier_law, "")) if k not in earns]
    return earns


def proof_record(pkg, col, tier, law_lbl, lean_ok: bool):
    """The ledger record `ilk prove` writes after a Lean run: what Lean accepted and what it earns for the cell."""
    cur = proof_inputs(pkg, col, tier)
    if cur is None:
        return None
    inputs, about = cur
    earns = statement_kinds(pkg, col, tier, about) if lean_ok else []
    rec = {"status": "pass" if lean_ok else "fail", "inputs": inputs, "laws": {n: {"about_cell": a} for n, a in about.items()},
           "law_label": law_lbl, "earns": earns, "checked": time.strftime("%Y-%m-%d %H:%M")}
    if profile := program_profile(pkg, col, tier):
        rec["program"] = profile
    return rec


def program_current(profile, cur, rec):
    """A proof receipt is a local checker output, not a signature. Reject inconsistent copies."""
    return (cur is not None and isinstance(rec, dict) and rec.get("status") == "pass"
            and rec.get("inputs") == cur[0] and rec.get("program") == profile
            and rec.get("earns") == [] and rec.get("law_label") == "draft"
            and rec.get("laws") == {n: {"about_cell": a} for n, a in cur[1].items()})


def program_claim(pkg, col, tier, rec):
    profile = program_profile(pkg, col, tier)
    if not program_current(profile, proof_inputs(pkg, col, tier), rec):
        return "nonreturning: no current evidence (missing, stale, inconsistent or failed); run ilk prove"
    return (f"nonreturning {profile['statement']}: lean pass (draft law) · ELF {profile['elf']} · "
            "no whole-server label: verdict admission pending · " + "; ".join(profile["assumptions"]))


def proof_earns(pkg, col, tier, rec):
    """(earned kinds, note) from a proof record against the current files."""
    if not rec:
        return set(), "no proof run"
    if program_profile(pkg, col, tier):
        return set(), program_claim(pkg, col, tier, rec)
    cur = proof_inputs(pkg, col, tier)
    if cur is None:
        return set(), "the proof cannot be assembled from the current files"
    was = rec.get("inputs")
    if cur[0] != was:
        changed = [PROOF_PARTS[p] for p in PROOF_PARTS if not isinstance(was, dict) or was.get(p) != cur[0][p]]
        return set(), f"proof record is for other files than the current ones (changed: {'; '.join(changed)}): run ilk prove"
    if rec.get("status") != "pass":
        return set(), "the last proof run failed"
    drift = listing_drift(pkg, col, tier)
    if drift:
        return set(), drift
    kinds = statement_kinds(pkg, col, tier, cur[1])       # by today's rule, not the one in force when it was recorded
    if not kinds:
        about = cur[1]
        why = ("no law statement mentions the cell's words (a placeholder restating the reference)"
               if not any(about.values()) else
               f"only laws named {FOOTPRINT_LAW} and {FUNCTIONAL_LAW}, or a law_<tier> that says the run returns "
               f"(∃ … Returns) and applies one of those shapes, can earn a rung, and none is proved here")
        return set(), why
    return set(kinds), ""


def current_law_label(pkg, col) -> str:
    """The law's label now. A record's own `law_label` is from the day of the proof: a ratification can lapse since."""
    import prove
    return prove.law_status(pkg, col)[0]


# ------------------------------------------------------------------------------------------------- the label

def earn_cell(rec, cur_hash, proof_kinds=(), law_lbl="draft", verified=True, ladder_path=None,
              checks=None, bounded=None):
    """(label text, missing rungs and checks, note) for one cell on one platform.
    rec: its ledger record or None (never checked); cur_hash: the hash of the current files (None: not recomputable);
    checks: {check: version now} the cell needs (ilk.needed_versions) and bounded: what a `bounded` entry must name
    (ilk.bounded_identity). Without them no check is known to be current, and the record earns nothing."""
    rungs = {r["label"]: r["evidence"] for r in load(ladder_path)["cell"]}
    order = list(rungs)
    have = {"impl"}
    note, gaps = "", {}
    if rec is None:
        note = "never checked"
    elif rec.get("status") != "pass":
        note = "the last check failed"
    elif verified and rec.get("hash") != cur_hash:
        note = "the record is for older files than the current ones: run ilk check"
    elif not rec.get("checks") or checks is None:
        note = "the record names no checks (it's older than check versions): run ilk check"
    else:
        import ilk
        gaps = ilk.version_gaps(rec, checks)
        have |= record_kinds(rec, gaps)
        b = rec.get("bounded", {})
        if b.get("status") == "pass" and b.get("hash") == rec.get("hash") and bounded and b.get("check") == bounded:
            have.add("bounded")
        if not verified:
            note = "unverified here: recorded on another platform"
    have |= set(proof_kinds)
    earned = [lab for lab in order if rungs[lab] in have]
    top = earned[-1] if earned else "none"
    if top == "proved" and not law_lbl.startswith("ratified"):     # `ratified vN`
        top = f"proved ({law_lbl} law)"
    missing = [lab for lab in order if lab not in earned] + [f"check {n} ({why})" for n, why in gaps.items()]
    return top, missing, note


def describe(top, missing, note="") -> str:
    s = top + (f" · missing: {', '.join(missing)}" if missing else "")
    return s + (f" · {note}" if note else "")


# ------------------------------------------------------------------------------------------------- the ledger

def split_key(key: str):
    """'<pkg>:<col>/<tier>@<platform>' -> (pkg, col, tier, platform) or None."""
    m = re.fullmatch(r"([^:/@ ]+):([^/@ ]+)/([^@ ]+)@(.+)", key)
    return m.groups() if m else None


def _current_hash(ilk, prog, c, tier, rec, led):
    """The cell's hash for the current files, computed under the record's own toolchain and driver so that nothing is
    probed or run: staleness is then exactly "the files changed since the record". None when it cannot be told."""
    once = ilk._ONCE
    saved = {k: once.get(k, ilk) for k in ("tools", ("device", tier))}
    try:
        pin = led.get("toolchains", {}).get(rec.get("toolchain"))
        if pin is None:
            return None
        once["tools"] = pin
        if prog.tiers[tier].kind == "device":
            if "driver" not in rec:
                return None
            once[("device", tier)] = rec["driver"]
        return ilk.cell_hash(prog, c, tier)
    except Exception:  # noqa: BLE001 - a hash we cannot recompute earns nothing; say so
        return None
    finally:
        for k, v in saved.items():
            if v is ilk:
                once.pop(k, None)
            else:
                once[k] = v


def model_gap(ilk, prog, c, tier) -> str:
    """"can't be proved yet: ..." for a listed cell with an instruction the Lean model lacks (mclist.model_note), else ""."""
    mc = ilk.mc()
    imp = c.impl(tier)
    if imp.kind != "asm" or tier not in mc.mclist.TIER_ISA:
        return ""
    f = mc.listing_path(imp, c.name, tier)
    try:
        return mc.mclist.model_note(mc.mclist.read_file(f)) if f.is_file() else ""
    except mc.mclist.ListingError:
        return ""


def cell_lines(ilk, prog, led):
    """[(key, label text)] for every cell of the package: one per ledger record, plus one for a cell with none."""
    out = []
    here = ilk.os_arch()
    pkg_name = prog.name
    seen = set()
    for c in prog.columns:
        for tier in c.impls:          # not ilk.checked_tiers: that probes the compiler, and status runs nothing
            if prog.tiers.get(tier) is None or prog.tiers[tier].kind == "empty":
                continue
            seen.add((c.name, tier))
            recs = {k: v for k, v in led["cells"].items()
                    if (sp := split_key(k)) and sp[0] == c.pkg and sp[1] == c.name and sp[2] == tier and sp[3] != "ratify"
                    and sp[3] != "proof"}
            pk = proof_earns(prog.path, c.name, tier, led["cells"].get(proof_key(prog.path, c.name, tier)))
            law_lbl = current_law_label(prog.path, c.name) if pk[0] else "draft"
            gap = model_gap(ilk, prog, c, tier)
            needs, bounded = ilk.needed_versions(c), ilk.bounded_identity(c)
            if not recs:
                top, missing, note = earn_cell(None, None, pk[0], law_lbl)
                note = " · ".join(x for x in (note, gap) if x)
                out.append((f"{c.pkg}:{c.name}/{tier}@-", describe(top, missing, note), c.name, tier))
                continue
            for k, rec in sorted(recs.items()):
                verified = split_key(k)[3] == here
                h = _current_hash(ilk, prog, c, tier, rec, led) if verified else None
                top, missing, note = earn_cell(rec, h, pk[0], law_lbl, verified=verified, checks=needs, bounded=bounded)
                if verified and h is None:
                    top, missing, note = earn_cell(None, None, pk[0], law_lbl)
                    note = "the record's hash cannot be recomputed here"
                note = " · ".join(x for x in (note, gap) if x)
                out.append((k, describe(top, missing, note), c.name, tier))
    return out


def run_status(path, out=None) -> int:
    """`ilk status PKG`: read-only."""
    out = out or sys.stdout
    sys.path.insert(0, str(HERE))
    import ilk
    import prove
    prog = ilk.parse(path)
    led = ilk.load_ledger(prog)
    pkg = Path(path)
    print(f"status {prog.name}: labels from the ledger and the files; nothing was run (ladder: labels.toml)", file=out)
    print("cells:", file=out)
    for key, text, _c, _t in cell_lines(ilk, prog, led):
        print(f"  {key:46s} {text}", file=out)
    proofs = prove.proof_files(pkg)
    if proofs:
        print("proofs:", file=out)
    for col, tier, _f in proofs:
        rec = led["cells"].get(proof_key(pkg, col, tier))
        if program_profile(pkg, col, tier):
            print(f"  {col}/{tier:10s} {program_claim(pkg, col, tier, rec)}", file=out)
            continue
        kinds, note = proof_earns(pkg, col, tier, rec)
        shown = "earns " + ", ".join(sorted(kinds)) if kinds else "earns nothing" + (f" ({note})" if note else "")
        print(f"  {col}/{tier:10s} {'lean ' + rec.get('status', '?') if rec else 'not run'} · {shown}", file=out)
    laws = sorted(f for f in (pkg / "laws").glob("*" + prove.EXT)       # <col>.<tier>.ilk.lean is part of <col>'s law
                  if not f.name.startswith("_") and "." not in f.name[:-len(prove.EXT)]) if (pkg / "laws").is_dir() else []
    if laws:
        print("laws:", file=out)
    for f in laws:
        col = f.name[:-len(prove.EXT)]
        lab, note = prove.law_status(pkg, col)
        print(f"  {col:12s} {lab}" + (f" · {note}" if note else ""), file=out)
    return 0


def run_bounded(path, argv) -> int:
    """`ilk bounded PKG --col C --tier T --domain TEXT --count N --artifact PATH`."""
    sys.path.insert(0, str(HERE))
    import ilk

    def opt(name):
        return argv[argv.index(name) + 1] if name in argv else None
    col, tier, domain, count, art = (opt(n) for n in ("--col", "--tier", "--domain", "--count", "--artifact"))
    if not all((col, tier, domain, count, art)) or not count.isdigit():
        print("usage: ilk.py bounded PKG --col C --tier T --domain TEXT --count N --artifact PATH", file=sys.stderr)
        return 2
    prog = ilk.parse(path)
    led = ilk.load_ledger(prog)
    c = next((c for c in prog.columns if c.name == col), None)
    if c is None or c.impl(tier) is None:
        print(f"ilk bounded: no cell {col}/{tier} in {prog.name}", file=sys.stderr)
        return 2
    key = ilk.lkey(c, tier)
    rec = led["cells"].get(key)
    h = ilk.cell_hash(prog, c, tier)
    if not ilk.passed(prog, led, c, tier):
        print(f"ilk bounded: {key} has no passing record for the current files and checks; run ilk check first", file=sys.stderr)
        return 2
    if not Path(art).is_file():
        print(f"ilk bounded: artifact {art} does not exist", file=sys.stderr)
        return 2
    rec["bounded"] = {"status": "pass", "hash": h, "check": ilk.bounded_identity(c), "domain": domain, "count": int(count), "artifact": art,
                      "artifact_sha256": sha(Path(art).read_bytes())[:16], "checked": time.strftime("%Y-%m-%d %H:%M")}
    ilk.save_ledger(prog, led)
    top, missing, note = earn_cell(rec, h, checks=ilk.needed_versions(c), bounded=ilk.bounded_identity(c))
    print(f"bounded: {key} {count} inputs in [{domain}] recorded; highest label earned: {describe(top, missing, note)}")
    return 0
