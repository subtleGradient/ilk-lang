"""Regress the loaded response, client handling, live count, renderer input and tick scan.

Run on a proof host. Regenerate the instruction lemmas too; the expected failure
must be in the affected obligations, not stale instruction words.
The program, proof inputs and ledger on disk are never replaced.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import loop_blocks
import loop_words
import prove
from loop_words import PKG, ROOT

sys.path.insert(0, str(ROOT / "ilk/lean/test"))
import bias_mutants


def check(site_only=None):
    words, sha = loop_words.extract()
    cell = loop_words.term(words, sha)
    if cell != prove.cell_hook(PKG, "loop", "aarch64"):
        raise ValueError("stale loop words")
    lake = prove.find_tool("lake")
    subprocess.run([lake, "build"], cwd=prove.LEAN_DIR, check=True)
    prefix, generated = loop_blocks.PROOF.read_text().split(loop_blocks.MARK)
    if loop_blocks.MARK + generated != loop_blocks.proof(words):
        raise ValueError("stale block proofs")
    cases = [
        (None, None, None, set()),
        (318, 0xaa1003e0, 0x14000000 | ((137-318) & 0x3ffffff),
         {"chunkPath_proof", "closeTickArgs_proof", "line318", "sweep318", "visit318"}),
        # B.EQ -> B.NE: send a serving client's new bytes back to the parser.
        (174, 0x54000520, 0x54000521, {"line174", "sequence174"}),
        # B.CS -> B.CC: an out-of-range event now gets through.
        (161, 0x54fffe82, 0x54fffe83, {"row161", "visit161"}),
        # MOV X9,310 -> 311: overwrite the high data word, not the fd.
        (245, 0xd28026c9, 0xd28026e9, {"addArgs_proof", "addIndex_proof", "row245"}),
        # ADD X24,X24,1 -> 2: double-count each enrolled fd.
        (261, 0x91000718, 0x91000b18, {"allocSlot_proof", "census261"}),
        # Load the first event word instead of the count at arena + 1024.
        (288, 0xb8697b62, 0xb87f7b62, {"renderArgs_proof", "fixedAccess_proof", "sweep288"}),
        # Skip a serving fd: branch to the next scan iteration, not sendto.
        (298, 0x54000140, 0x54ffff20, {"line298", "sweep298"}),
        # Entry is reachable even with the replacement: no prior edge required.
        (137, 0xaa1303e0, 0x14000000, {"waitArgs_proof", "descent137"}),
        # HTTP -> ITTP in the image, leaving the independently specified head alone.
        (455, 0x50545448, 0x50545449, {"loadHead"}),
    ]
    if site_only is not None:
        cases = [case for case in cases if case[0] == site_only]
        if not cases:
            raise ValueError(f"no mutant at word {site_only}")
    for site, old, new, expected in cases:
        with tempfile.TemporaryDirectory() as tmp:
            code = words.copy()
            if site == 455:
                before, data = cell.split("def dataWords")
                if not data.split("[", 1)[1].strip().startswith(f"{old:#x},"):
                    raise ValueError("response literal moved")
                replacement = before + "def dataWords" + data.replace(f"{old:#x}", f"{new:#x}", 1)
            else:
                if site is not None:
                    if code[site-137] != old:
                        raise ValueError(f"mutant site {site} moved")
                    code[site-137] = new
                replacement = loop_words.term(code, sha)
            src = Path(tmp) / loop_blocks.PROOF.name
            proof = prefix + loop_blocks.proof(code)
            src.write_text(proof)
            text, segs, _ = prove.generate(PKG, "loop", "aarch64", src)
            if text.count(cell) != 1:
                raise ValueError("missing program input")
            text = text.replace(cell, replacement)
            rc, errors = bias_mutants.lean_errors(lake, text, segs, Path(tmp), "loop")
            where = {bias_mutants.theorem_at(proof, n) if f == src.name else f for f, n in errors}
            if site is None:
                if rc or errors:
                    raise RuntimeError(f"unmutated proof failed: {where}")
                print(f"original {sha}: lean-ok")
            elif rc != 1 or where != expected:
                raise RuntimeError(f"word {site}: expected {expected}, got rc={rc}: {where}")
            else:
                print(f"word {site}: {old:08x} -> {new:08x}; regenerated decode checked;"
                      f" rejected in {', '.join(sorted(where))}")


if __name__ == "__main__":
    check(int(sys.argv[1]) if len(sys.argv) == 2 else None)
