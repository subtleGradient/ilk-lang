#!/usr/bin/env python3
"""ascheck: the listing spellings (ilk/mc/a64.toml's `asm`) against a real assembler and disassembler.

    python3 ilk/mc/ascheck.py [N] [--clang]      N random words per table entry (default 60; light: seconds)

Needs GNU `as` and `objdump` for AArch64 (gold has them), or with --clang Apple's or LLVM's `clang` (cake), which only does step 1.

 1. reading. Every spelling of every entry, canonical or not, is written for random words, with any spacing, letter case, `#` and number
    base. The assembler must give the word that mclist reads from that line. A spelling that the assembler refuses is
    counted and shown: the table should not invent Arm.
 2. writing. objdump's line for each word, with its comment and hex numbers normalised, must be mclist's canonical line.
    Where it is not, mclist must have written `.inst` (a word Arm leaves undefined, or one of several that print alike).
 3. slips. Canonical lines with one random typing slip: where mclist still reads a word and the assembler does too, it must be the
    same word. mclist may refuse more; a line that only mclist reads is counted and one of each kind is shown.
Exit 1 on any other difference."""
import collections
import random
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mclist  # noqa: E402


def words(n):
    rnd = random.Random(2026)
    for e in mclist.isa().encs:
        for m, v in e.pats:
            free = [b for b in range(32) if not m >> b & 1]
            edge = [v, v | (0xFFFFFFFF & ~m)] + [v | 1 << b for b in free] + [v | (0xFFFFFFFF & ~m) ^ 1 << b for b in free]
            for w in edge + [rnd.getrandbits(32) & ~m & 0xFFFFFFFF | v for _ in range(n)]:
                yield e, w
                for l, kind in e.fields:            # a zero or sp register, and a zero number: where aliases live
                    if l in e.pos and rnd.random() < .5:
                        bits = sum(1 << b for b in e.pos[l])
                        x = w | bits if kind[0] in "XW" else w & ~bits
                        if any(x & mm == vv for mm, vv in e.pats):
                            yield e, x


def rough(line, rnd):
    """The same line as a careless author writes it."""
    def num(m):
        x = int(m[1], 0)
        return rnd.choice(("#", "")) + (hex(x) if rnd.random() < .5 and x >= 0 else str(x))
    line = re.sub(r"#(-?(?:0x[0-9a-f]+|[0-9]+))(?![.\w])", num, line)
    line = line.replace(", ", rnd.choice((",", " , ", ", ", ",   "))).replace(" ", rnd.choice((" ", "  ", "\t")), 1)
    return rnd.choice((line, line.upper(), "   " + line + "  "))


def slip(s, rnd):
    """One typing slip."""
    k = rnd.randrange(len(s))
    i, j = sorted(rnd.sample(range(len(s)), 2)) if len(s) > 1 else (0, 0)
    return rnd.choice((s[:k] + s[k + 1:], s[:k] + rnd.choice("xwv01234789,[]#- .!{}lsbd") + s[k:], s[:k] + rnd.choice("xwvdsb0123456789.-,") + s[k + 1:],
                       s.replace("x", "w", 1), s.replace("w", "x", 1), s.replace(", ", " ", 1), s + ", x1", s.rsplit(",", 1)[0],
                       s[:i] + s[j] + s[i + 1:j] + s[i] + s[j + 1:])).strip()


def assemble(lines, clang, tmp):
    """[word or None] for each line: one run, then again without the refused lines."""
    src, obj, bad = tmp / "x.s", tmp / "x.o", {}
    tool = ["clang", "-c", "-target", "arm64-linux-gnu", "-fno-color-diagnostics", "-ferror-limit=0"] if clang else ["as"]
    for _ in range(3):
        src.write_text("".join(("" if i not in bad else ".inst 0 // ") + l + "\n" for i, l in enumerate(lines)))
        r = subprocess.run([*tool, "-o", str(obj), str(src)], capture_output=True, text=True)
        if r.returncode == 0:
            break
        bad.update({int(n) - 1: m for n, m in re.findall(r"x\.s:(\d+)(?::\d+)?: [Ee]rror: (.*)", r.stderr)})
    else:
        sys.exit(f"ascheck: the assembler keeps failing:\n{r.stderr[:2000]}")
    import struct
    d = obj.read_bytes()                            # ELF64: the .text section
    shoff, = struct.unpack_from("<Q", d, 0x28)
    size, num, strx = struct.unpack_from("<HHH", d, 0x3A)
    secs = [struct.unpack_from("<IIQQQQ", d, shoff + i * size) for i in range(num)]
    name = lambda s: d[secs[strx][4] + s[0]:].split(b"\0", 1)[0]    # noqa: E731
    text = next(s for s in secs if name(s) == b".text")
    ws = struct.unpack_from(f"<{text[5] // 4}I", d, text[4])
    if len(ws) != len(lines):                       # a line that made no word, or two: find it
        sys.exit("ascheck: not one word each: " + ", ".join(f"`{l}`" for l in lines if l and len(assemble_one(l, tool, tmp)) != 4))
    return [None if i in bad else w for i, w in enumerate(ws)], bad, obj


def assemble_one(line, tool, tmp):
    (tmp / "y.s").write_text(line + "\n")
    subprocess.run([*tool, "-o", str(tmp / "y.o"), str(tmp / "y.s")], capture_output=True)
    subprocess.run(["objcopy", "-O", "binary", "-j", ".text", str(tmp / "y.o"), str(tmp / "y.bin")], capture_output=True)
    return (tmp / "y.bin").read_bytes() if (tmp / "y.bin").is_file() else b""


def plain(text, at):
    """objdump's text as mclist writes it: no comment, decimal numbers, targets as distances."""
    text = re.sub(r"\s+", " ", re.split(r"//|;", text)[0]).strip()
    text = re.sub(r"\b([0-9a-f]+) <[^>]*>", lambda m: f".{((int(m[1], 16) - at + (1 << 63)) & (1 << 64) - 1) - (1 << 63):+d}", text)
    if m := re.match(r"mov ([xw])(?!sp)\w+, #0x([0-9a-f]+)$", text):      # a shifted half or a mask is hex, the rest signed decimal
        n, x = 64 if m[1] == "x" else 32, int(m[2], 16)
        small = x if x < 65536 else x - (1 << n) if (1 << n) - 1 - x < (65536 if n == 64 else 65535) else None
        return text if small is None else re.sub(r"#.*", f"#{small}", text)
    if not re.match(r"(and|ands|tst|orr|eor) (?:[xw]\w+|sp), .*#0x[0-9a-f]+$|tst |mov w?sp, ", text) or ", ls" in text or ", asr" in text or ", ror" in text:
        text = re.sub(r"#0x([0-9a-f]+)", lambda m: f"#{int(m[1], 16)}", text)
    return re.sub(r"#(-?[0-9]\.[0-9]+e[-+][0-9]+)", lambda m: f"#{float(m[1])!r}", text)


def main(argv):
    n = next((int(a) for a in argv[1:] if a.isdigit()), 60)
    clang, rnd, table = "--clang" in argv, random.Random(7), mclist.isa()
    c = mclist.Ctx()
    lines, want, fixed = [], [], []
    for e, w in words(n):
        v = e.unpack(w)
        fixed.append(w)
        if e.undefined(v):
            continue
        for f in e.forms:
            if f.conds.holds(v) and (s := f.render(v, c)) is not None:
                lines.append(rough(s, rnd))
                want.append(w)
    bad = 0
    with tempfile.TemporaryDirectory() as td:
        got, refused, _ = assemble(lines, clang, Path(td))
        kinds = collections.Counter()
        for i, (s, w, g) in enumerate(zip(lines, want, got)):
            try:
                mine = table.read(s.strip(), c)
            except mclist.Bad as ex:
                mine = 0
                print(f"FAIL read: `{s.strip()}` is {w:08x}: {ex}") if bad < 20 else None
            if mine != w or g not in (None, mine):
                bad += 1
                if bad < 20:
                    print(f"FAIL read: `{s.strip()}` is {w:08x}; mclist reads {mine:08x}, the assembler {g and f'{g:08x}'}")
            if g is None:
                kinds[re.sub(r"\d+", "N", refused[i])[:90]] += 1
                if kinds[re.sub(r"\d+", "N", refused[i])[:90]] == 1:
                    print(f"refused by the assembler: `{s.strip()}`: {refused[i]}")
        print(f"read: {len(lines)} lines in {len(table.encs)} entries; {sum(kinds.values())} refused by the assembler; {bad} differ")
        near, read = [], []
        for w in rnd.choices(fixed, k=len(lines)):
            s = table.spell(w, c)
            if s.startswith(".inst"):
                continue
            s = slip(s, rnd)
            try:
                read.append(table.read(s, c))
                near.append(s)
            except mclist.Bad:
                pass
        got, refused, _ = assemble(near, clang, Path(td))
        only = {}
        for i, (s, w, g) in enumerate(zip(near, read, got)):
            if g is None:
                only.setdefault(re.sub(r"\d+", "N", refused[i])[:60], s)
            elif g != w:
                bad += 1
                print(f"FAIL slip: `{s}`: mclist reads {w:08x}, the assembler {g:08x}") if bad < 20 else None
        print(f"slips: {len(near)} slipped lines still read; {len(refused)} of them the assembler refuses: {only}")
        if not clang:
            _, _, obj = assemble([f".inst 0x{w:08x}" for w in fixed], False, Path(td))
            out = subprocess.run(["objdump", "-d", str(obj)], capture_output=True, text=True, check=True).stdout
            rows = re.findall(r"^\s*([0-9a-f]+):\t([0-9a-f]{8}) \t(.*)$", out, re.M)
            assert len(rows) == len(fixed)
            alike, undefd = collections.Counter(), 0
            for at, w, text in rows:
                w, s, o = int(w, 16), table.spell(int(w, 16), c), plain(text, int(at, 16))
                if s.startswith(".inst"):
                    undefd += "undefined" in text
                    alike[table.decode(w)[0].name] += "undefined" not in text
                elif s != o:
                    bad += 1
                    if bad < 20:
                        print(f"FAIL write: {w:08x} is `{s}`, objdump says `{text}`")
            print(f"write: {len(rows)} words; {undefd} undefined in both; objdump prints but the table writes .inst: {dict(+alike) or 'none'}")
    print("FAIL" if bad else "PASS")
    return bad != 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
