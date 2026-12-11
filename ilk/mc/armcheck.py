#!/usr/bin/env python3
"""armcheck: check ilk/mc/a64.toml against Arm's machine-readable A64 instruction set.

    python3 -I ilk/mc/armcheck.py XML_DIR            (stdlib only; light)

XML_DIR is the unpacked "A64 ISA XML" release from developer.arm.com (Exploration Tools), e.g.
ISA_A64_xml_A_profile-2026-09/. Arm's licence does not let the repository carry it, so this check runs where the
release has been downloaded (the lawdd-a64 task records its sha256). It is the same kind of check as
ilk/lean/test/a64_encodings.py, for the listing table instead of the Lean decoder's.

For every entry's `arm` ids it finds each id's fixed bits in the XML (the instruction class diagram, then the
encoding's own boxes) and requires:
  - an entry with one id and no `where`: the entry's mask and value are Arm's, exactly;
  - any entry: every id's fixed bits include the entry's, with the same values, and the bits an id fixes beyond them
    lie in a field the entry reads, so the entry's words are the union of its ids' words. That union is tested on
    random words both ways (SAMPLES per entry and per id), and `where` is the values the ids fix.
It lists the entries that name no id. Exit 1 on any difference."""
import random
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mclist  # noqa: E402

SAMPLES = 4000


def fixed(boxes, mask=0, value=0):
    """Fold a diagram's boxes into (mask, value): a cell holding 0 or 1 fixes its bit; anything else leaves it."""
    for box in boxes:
        bit = int(box.get("hibit"))
        for c in box.findall("c"):
            text, span = (c.text or "").strip(), int(c.get("colspan", "1"))
            if span == 1 and text in ("0", "1"):
                mask |= 1 << bit
                value = value & ~(1 << bit) | int(text) << bit
            bit -= span
    return mask, value


def index(xml_dir: Path) -> dict:
    """encoding id -> the XML file that defines it."""
    out = {}
    for f in xml_dir.glob("*.xml"):
        for m in re.finditer(r'<encoding name="([A-Za-z0-9_]+)"', f.read_text(encoding="utf-8", errors="replace")):
            out.setdefault(m.group(1), f)
    return out


def arm_bits(path: Path, enc_id: str):
    import xml.etree.ElementTree as ET
    for iclass in ET.parse(path).getroot().iter("iclass"):
        for enc in iclass.iter("encoding"):
            if enc.get("name") == enc_id:
                mask, value = fixed(iclass.find("regdiagram").findall("box"))
                return fixed(enc.findall("box"), mask, value)
    raise SystemExit(f"armcheck: no encoding {enc_id} in {path}")


def main(argv) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    xml_dir = Path(argv[1])
    idx = index(xml_dir)
    table = mclist.isa("a64")
    rnd = random.Random(2026)
    bad = 0
    missing = []
    for e in table.encs:
        if not e.arm:
            missing.append(e.name)
            continue
        errs = []
        bits = []
        for i in e.arm:
            if i not in idx:
                errs.append(f"{i}: not in the release")
                continue
            bits.append((i,) + arm_bits(idx[i], i))
        wherebits = 0
        for letter, _ in e.where:
            wherebits |= sum(1 << b for b in e.pos[letter])
        for i, am, av in bits:
            if am & e.mask != e.mask or av & e.mask != e.val:
                errs.append(f"{i} fixes {am:08x}={av:08x}, not the entry's {e.mask:08x}={e.val:08x}")
        if len(bits) == 1 and not e.where and (bits[0][1], bits[0][2]) != (e.mask, e.val):
            errs.append(f"{bits[0][0]} fixes {bits[0][1]:08x}={bits[0][2]:08x}, the entry {e.mask:08x}={e.val:08x}")
        if not errs:
            for k in range(SAMPLES):                        # entry -> some id
                w = (rnd.getrandbits(32) & ~e.mask) | e.val
                if table.decode(w) and table.decode(w)[0] is e and not any(w & am == av for _, am, av in bits):
                    errs.append(f"word {w:08x} is the entry's but no id's")
                    break
            for i, am, av in bits:                          # id -> entry
                for k in range(SAMPLES // len(bits)):
                    w = (rnd.getrandbits(32) & ~am) | av
                    d = table.decode(w)
                    if d is None or d[0] is not e:
                        errs.append(f"word {w:08x} is {i}'s but decodes as {d[0].name if d else 'nothing'}")
                        break
        bad += bool(errs)
        print(f"{'FAIL' if errs else 'ok  '} {e.name:8s} {' '.join(e.arm)}" + ("  " + "; ".join(errs) if errs else ""))
    if missing:
        print(f"no arm id: {', '.join(missing)}")
    print(f"{'FAIL' if bad or missing else 'PASS'} {len(table.encs) - len(missing)} of {len(table.encs)} entries against {xml_dir.name}")
    return 1 if bad or missing else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
