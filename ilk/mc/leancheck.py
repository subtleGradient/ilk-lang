#!/usr/bin/env python3
"""leancheck: the listing table (ilk/mc/a64.toml) against the Lean decoder (ilk/lean/IlkLean/A64/Decode.lean).

    python3 ilk/mc/leancheck.py                 static: encodings, masks and values (stdlib, light, runs anywhere)
    python3 ilk/mc/leancheck.py --lean [N]      also run Lean's `decode` on words and compare fields (needs Lean: tosh)

The Lean decoder is the trusted one (38 encodings, the ones cells mayaz:bias/aarch64 and common:colscale/aarch64 use,
each restricted to the forms they use). The table has 108 entries and is for writing: it grows without Lean. They share the 36 entries that have a `lean`
key (38 Lean encodings: `ld1+` and `st1+` each hold two, the one-register and the four-register form); for each:

 1. static. Join on Arm's encoding id (test/encodings.txt, Lean's table as text, has one id per row; an entry's `arm`
    lists its ids). The entry's fixed bits must be fixed in Lean's mask, to the same values, and what Lean fixes
    beyond them must be exactly the restriction ilk/lean/test/a64_encodings.py records for that id (RESTRICT, itself
    checked against Arm's XML). `=` means the masks and values are equal. The multi-id entries Lean takes some
    ids of (`ld1`, `ld1+`, `st1+`: Lean admits the immediate forms of one and four registers) are checked on the
    fixed bits only.
 2. fields (--lean). A generated word list goes through Lean's decoder (test/TableWords.lean, the same `decode`),
    and for every word: Lean says `unsupported` only where its encodings.txt row does not match or where its
    `build` rejects a reserved form (an `imm3` above 4, a reserved bitmask immediate); otherwise the table must decode
    the word to an entry whose `lean` constructor (the form whose guard holds for the word) is Lean's and whose fields (the table's letter, a slice of it, or
    a constant, as the entry's `lean` key says) equal Lean's arguments. And every word of Lean's rows is in the table.
Exit 1 on any difference."""
import importlib.util
import random
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import mclist  # noqa: E402

LEAN = HERE.parent / "lean"
RESERVED_OK = {"AND_64_log_imm", "ADD_64_addsub_ext", "SUB_64_addsub_ext"}   # `build` returns unsupported for these words


def restrict():
    spec = importlib.util.spec_from_file_location("a64_encodings", LEAN / "test/a64_encodings.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.RESTRICT


def rows():
    return [(a, int(b, 16), int(c, 16)) for a, b, c in (l.split() for l in (LEAN / "test/encodings.txt").read_text().splitlines() if l)]


def forms(e):
    """An entry's `lean` key as [(guard or None, constructor, field tokens)]; a guard is (letter, value)."""
    out = []
    for alt in e.lean.split("|"):
        guard, _, body = alt.rpartition("=>")
        g = guard.strip().split("=") if guard.strip() else None
        name, toks = body.split(":", 1)
        out.append(((g[0], int(g[1])) if g else None, name.strip(), toks.split()))
    return out


def pick(e, v):
    """The entry's (mask, value) that value v (Lean's) falls in: an entry with `where` has one per value."""
    return next(((m, w) for m, w in e.pats if v & m == w), None)


def static():
    table = mclist.isa("a64")
    res = restrict()
    out, bad = [], 0
    by_id = {i: e for e in table.encs for i in e.arm}
    lean_text = (LEAN / "IlkLean/A64/Decode.lean").read_text()
    ctors = set(re.findall(r"^\s+\| (\w+)\s+(?:\(|--|$)", lean_text, re.M))
    for lid, M, V in rows():
        e = by_id.get(lid)
        if e is None:
            out.append(f"FAIL {lid}: no table entry names this Arm id")
            bad += 1
            continue
        got = pick(e, V)
        if got is None:
            out.append(f"FAIL {lid}: Lean's value {V:08x} is outside entry {e.name}")
            bad += 1
            continue
        m, v = got
        if "F" in e.pos:                        # an entry for x and w registers: Lean's row is one of the two
            fbits = sum(1 << b for b in e.pos["F"])
            m, v = m | fbits, v | V & fbits
        delta, dval = M & ~m, V & ~m
        errs = []
        if M & m != m or V & m != v:
            errs.append(f"Lean does not fix the entry's bits {m:08x}={v:08x}")
        _, xm, xv, what = res[lid]
        multi = len(e.arm) > (2 if "F" in e.pos else 1)
        if not multi and (delta, dval) != (xm, xv):
            errs.append(f"Lean fixes {delta:08x}={dval:08x} beyond the table, RESTRICT says {xm:08x}={xv:08x}")
        if multi and (delta & xm != xm or dval & xm != xv):
            errs.append("Lean lacks the RESTRICT bits")
        if not e.lean:
            errs.append("the entry has no `lean` key")
        elif any(name not in ctors for _, name, _ in forms(e)):
            errs.append(f"a constructor of `{e.lean}` is not in Decode.lean")
        rel = "=" if (M, V) == (m, v) else f"+{delta:08x}={dval:08x}" + (f" ({what})" if what else "")
        out.append(f"{'FAIL' if errs else 'ok  '} {lid:22s} {e.name:7s} table {m:08x}/{v:08x}  lean {M:08x}/{V:08x}  {rel}"
                   + ("  " + "; ".join(errs) if errs else ""))
        bad += bool(errs)
    leans = {e.name for e in table.encs if e.lean}
    seen = {by_id[l].name for l, _, _ in rows() if l in by_id}
    if leans != seen:
        out.append(f"FAIL entries with a `lean` key but no Lean row: {sorted(leans - seen)}")
        bad += 1
    out.append(f"{'FAIL' if bad else 'PASS'} static: {len(rows())} Lean encodings, {len(seen)} table entries, "
               f"{len(table.encs) - len(seen)} table entries Lean does not admit")
    return out, bad


LEAN_MAIN = "TableWords.lean"


def words(n_each: int, n_random: int, seed: int):
    table = mclist.isa("a64")
    rnd = random.Random(seed)
    ws = []
    for e in table.encs:
        if not e.lean:
            continue
        for m, v in e.pats:
            ws += [v, v | (0xFFFFFFFF & ~m)]
            ws += [(rnd.getrandbits(32) & ~m & 0xFFFFFFFF) | v for _ in range(n_each)]
    for _, M, V in rows():
        ws += [V, V | (0xFFFFFFFF & ~M)]
        ws += [(rnd.getrandbits(32) & ~M & 0xFFFFFFFF) | V for _ in range(n_each)]
        ws += [V ^ (1 << b) for b in range(32) if M >> b & 1]                  # one fixed bit off: should leave Lean's row
    ws += [rnd.getrandbits(32) for _ in range(n_random)]
    return ws


def field(e, w, tok):
    if tok.startswith("="):
        return int(tok[1:])
    m = re.fullmatch(r"(\w)(?:\[(\d+):(\d+)\])?", tok)
    v = 0
    for b in e.pos[m.group(1)]:
        v = (v << 1) | (w >> b & 1)
    if m.group(2):
        v = (v >> int(m.group(3))) & ((1 << (int(m.group(2)) - int(m.group(3)) + 1)) - 1)
    return v


def compare(ws, lean_out):
    table = mclist.isa("a64")
    rs = rows()
    by_id = {i: e for e in table.encs for i in e.arm}
    errs, counts = [], {}
    for w, line in zip(ws, lean_out):
        m = re.match(r"(\w+) (?:IlkLean\.A64\.Inst\.)?(\w+)(.*)$", line)
        if not m or int(m.group(1), 16) != w:
            errs.append(f"{w:08x}: cannot read Lean's line `{line}`")
            continue
        ctor = m.group(2)
        args = [(1 if t == "true" else 0 if t == "false" else int(t.split("#")[0], 16)) for t in re.findall(r"true|false|0x[0-9a-f]+#\d+", m.group(3))]
        row = next((r for r in rs if w & r[1] == r[2]), None)
        d = table.decode(w)
        if ctor == "unsupported":
            if row and row[0] not in RESERVED_OK:
                errs.append(f"{w:08x}: Lean says unsupported but its row {row[0]} matches")
            continue
        counts[ctor] = counts.get(ctor, 0) + 1
        if row is None:
            errs.append(f"{w:08x}: Lean decodes {ctor} though no row of encodings.txt matches")
        if d is None:
            errs.append(f"{w:08x}: Lean decodes {ctor}, the table has no entry")
            continue
        e = d[0]
        if row and row[0] not in e.arm:
            errs.append(f"{w:08x}: Lean's row {row[0]} is not an id of {e.name}")
        if not e.lean:
            errs.append(f"{w:08x}: Lean decodes {ctor}, the entry {e.name} has no lean key")
            continue
        form = next((f for f in forms(e) if f[0] is None or field(e, w, f[0][0]) == f[0][1]), None)
        if form is None:
            errs.append(f"{w:08x}: Lean decodes {ctor}, no form of {e.name}'s lean key has a guard that holds")
            continue
        _, name, toks = form
        if name != ctor:
            errs.append(f"{w:08x}: Lean {ctor}, the entry {e.name} says {name}")
            continue
        want = [field(e, w, t) for t in toks]
        if want != args:
            errs.append(f"{w:08x}: {e.name} -> {name}: table fields {want}, Lean {args}")
    return errs, counts


def run_lean(ws):
    with tempfile.TemporaryDirectory() as td:
        f = Path(td) / "words.txt"
        f.write_text("".join(f"{w:08x}\n" for w in ws))
        env_path = f"{Path.home()}/.elan/bin:" + __import__("os").environ["PATH"]
        env = {**__import__("os").environ, "PATH": env_path}
        subprocess.run(["lake", "build", "IlkLean.A64.Decode"], cwd=LEAN, env=env, check=True, capture_output=True)
        r = subprocess.run(["lake", "env", "lean", "--run", str(HERE.parent / "lean/test" / LEAN_MAIN), str(f)], cwd=LEAN, env=env,
                           capture_output=True, text=True)
        if r.returncode:
            raise SystemExit(f"leancheck: Lean failed:\n{r.stdout[-2000:]}\n{r.stderr[-2000:]}")
        return r.stdout.splitlines()


def main(argv) -> int:
    lines, bad = static()
    print("\n".join(lines))
    if "--lean" in argv:
        i = argv.index("--lean")
        n = int(argv[i + 1]) if i + 1 < len(argv) and argv[i + 1].isdigit() else 300
        ws = words(n, 20000, 2026)
        out = run_lean(ws)
        if len(out) != len(ws):
            print(f"FAIL Lean printed {len(out)} lines for {len(ws)} words")
            return 1
        errs, counts = compare(ws, out)
        print("\n".join(errs[:30]))
        print(f"{'FAIL' if errs else 'PASS'} fields: {len(ws)} words through Lean's decode, {sum(counts.values())} decoded to "
              f"{len(counts)} constructors, {len(errs)} differences")
        bad += bool(errs)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
