"""A real slow-client mutant: word 318 branches to epoll_pwait instead of closing.

Run on a proof host. Regenerate the instruction lemmas too; the expected failure
is in the path proof and its final close block, not stale instruction words.
The program, proof inputs and ledger on disk are never replaced.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import loop_blocks
import loop_words
from loop_words import PKG, ROOT
import prove

sys.path.insert(0, str(ROOT / "ilk/lean/test"))
import bias_mutants


def check():
    words, sha = loop_words.extract()
    cell = loop_words.term(words, sha)
    if cell != prove.cell_hook(PKG, "loop", "aarch64"):
        raise ValueError("stale loop words")
    lake = prove.find_tool("lake")
    subprocess.run([lake, "build"], cwd=prove.LEAN_DIR, check=True)
    prefix, generated = loop_blocks.PROOF.read_text().split(loop_blocks.MARK)
    if loop_blocks.MARK + generated != loop_blocks.proof(words):
        raise ValueError("stale block proofs")
    for mutant in (False, True):
        with tempfile.TemporaryDirectory() as tmp:
            if mutant:
                if words[318-137] != 0xaa1003e0:
                    raise ValueError("close block moved")
                words[318-137] = 0x14000000 | ((137-318) & 0x3ffffff)
            src = Path(tmp) / loop_blocks.PROOF.name
            proof = prefix + loop_blocks.proof(words)
            src.write_text(proof)
            text, segs, _ = prove.generate(PKG, "loop", "aarch64", src)
            if text.count(cell) != 1:
                raise ValueError("missing program input")
            text = text.replace(cell, loop_words.term(words, sha))
            rc, errors = bias_mutants.lean_errors(lake, text, segs, Path(tmp), "loop")
            where = {bias_mutants.theorem_at(proof, n) if f == src.name else f for f, n in errors}
            if not mutant:
                if rc or errors:
                    raise RuntimeError(f"unmutated proof failed: {where}")
                print(f"original {sha}: lean-ok")
            elif rc != 1 or where != {"chunkPath_proof", "closeTickArgs_proof"}:
                raise RuntimeError(f"expected short-send path and close block failures, got rc={rc}: {where}")
            else:
                print(f"word 318: aa1003e0 -> {words[318-137]:08x} (b L5); regenerated decode checked;"
                      " rejected in chunkPath_proof and closeTickArgs_proof")


if __name__ == "__main__":
    check()
