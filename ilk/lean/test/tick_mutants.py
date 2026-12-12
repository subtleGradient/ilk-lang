#!/usr/bin/env python3
"""The 24 blind mutants of tick's three cells against their proofs (stdlib; .tasks/task-tick-prove-cells.md).

    tools/ilk-remote tosh -- python3 ilk/lean/test/tick_mutants.py [slots|render|parse ...]     (Lean, so never gold)

The mutants are the sealed ones of task-tick-a64 (proto/tick.ilk/blind/), in the translation that task committed:
MUTANTS in proto/tick.ilk/laws/<cell>_bounded.py, each an edit of the listing's own lines. A listing is its words,
so no assembler is needed. Whether `\\ev`, the bounded run and conform catch them is that task's table.

Each mutant is checked twice, with the generated file built the way `ilk prove` builds it:

  committed  the committed proof against the mutant's words. It must fail: at `insts_ok` when an instruction
             changed (the proof is pinned to the words it was written for), at the table's closed check (`rl_ok`,
             `tw_ok`) when a data word did.
  repaired   the proof with its decoded list `insts` rewritten for the mutant (a64_insts.py; `insts_ok` then holds
             by `rfl`), and nothing else changed. It must still fail, and the theorems that fail say where the
             mutant breaks the argument: the first one is the block whose claim about the cell is no longer true,
             or whose instruction the model does not admit. (A mutant of a data word has no `insts` to repair:
             its two runs are the same.)

Exit 0: every mutant is rejected both ways. Nothing here is evidence FOR a cell; it tests that the proofs have teeth.
Results: proto/tick.ilk/laws/proof_mutants.result.json."""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ILK = HERE.parent.parent
REPO = ILK.parent
PKG, TIER = REPO / "proto" / "tick.ilk", "aarch64"
sys.path[:0] = [str(ILK), str(ILK / "mc"), str(ILK / "bounded"), str(PKG / "laws"), str(HERE)]
import a64_insts  # noqa: E402
import bias_mutants  # noqa: E402  (lean_errors, theorem_at)
import bounded  # noqa: E402
import mclist  # noqa: E402
import prove  # noqa: E402

CELLS = ("slots", "render", "parse")


def with_insts(proof: str, words) -> str:
    a = proof.index("def insts : List Inst := [")
    b = proof.index("\n]\n", a)
    n = proof[a:b].count("\n")                       # the proof decodes the cell's first n words (its instructions)
    return proof[:a] + a64_insts.insts_text(words[:n]) + proof[b + 2:]


def one(lake, tmp, col, name, variant, cell_text, proof_text):
    """Lean on one generated file -> (return code, [theorem or file the errors are in, in order])."""
    d = tmp / f"{col}-{name}-{variant}"
    d.mkdir()
    pfile = d / f"{col}{prove.EXT}"
    pfile.write_text(proof_text)
    text, segs, _ = generate(col, pfile, cell_text)
    rc, errs = bias_mutants.lean_errors(lake, text, segs, d, "gen")
    where = []
    for src, ln in errs:
        w = bias_mutants.theorem_at(proof_text, ln) if src == pfile.name else f"<{src}>"
        if w not in where:
            where.append(w)
    return rc, where


def generate(col, pfile, cell_text):
    """prove.generate with the cell's words replaced by `cell_text` (no global state: jobs run in parallel)."""
    real = prove.cell_hook(PKG, col, TIER)
    text, segs, laws = prove.generate(PKG, col, TIER, pfile)
    if cell_text != real:
        assert text.count(real.rstrip("\n")) == 1
        text = text.replace(real.rstrip("\n"), cell_text.rstrip("\n"))
        assert len(real.split("\n")) == len(cell_text.split("\n"))      # line numbers stay as they were
    return text, segs, laws


def rejected(first, repaired):
    """A decoder mismatch alone is not a rejection after repairing insts."""
    if first in (["rl_ok"], ["tw_ok"]):
        return repaired == first
    return first == ["insts_ok"] and bool(repaired) and all(
        name and not name.startswith("<") and name != "insts_ok" for name in repaired)


def main(argv) -> int:
    if any(a not in CELLS for a in argv):
        print("usage: tick_mutants.py [slots|render|parse ...]", file=sys.stderr)
        return 2
    cols = list(dict.fromkeys(argv)) or list(CELLS)
    lake = prove.find_tool("lake")
    if not lake:
        print("tick_mutants: Lean not found", file=sys.stderr)
        return 2
    b = subprocess.run([lake, "build"], cwd=prove.LEAN_DIR, capture_output=True, text=True)
    if b.returncode:
        print(b.stdout + b.stderr)
        return 2
    jobs, meta = [], {}
    with tempfile.TemporaryDirectory(prefix="tick-mutants-") as tmp, ThreadPoolExecutor(max_workers=4) as pool:
        tmp = Path(tmp)
        for col in cols:
            listing = PKG / "impl" / TIER / f"{col}.ilk.a64.htm"
            proof = (PKG / "impl" / TIER / f"{col}{prove.EXT}").read_text()
            cell = prove.cell_hook(PKG, col, TIER)
            a = cell.index("def words")
            z = cell.index("]", a)
            committed = [int(x, 16) for x in re.findall(r"0x[0-9a-f]{8}", cell[a:z])]
            if list(mclist.read_listing(listing.read_text(encoding="utf-8"), listing).words) != committed:
                print(f"FAIL {col}: the committed listing's words are not the cell's Lean words (run ilk/a64cell.py)")
                return 1
            jobs.append((col, "unmutated", "repaired", pool.submit(one, lake, tmp, col, "unmutated", "repaired", cell, with_insts(proof, committed))))
            mod = __import__(f"{col}_bounded")
            for name, spec in mod.MUTANTS.items():
                ws = list(mclist.read_listing(bounded.mutate(listing, spec["edits"]), listing).words)
                assert ws != committed and len(ws) == len(committed)
                changed = [i for i, (x, y) in enumerate(zip(ws, committed)) if x != y]
                # the words, laid out as the generated file lays them out (same number of lines)
                body = cell[a:z]
                rows = body.split("\n")
                it = iter(ws)
                new_rows = [rows[0]] + [re.sub(r"0x[0-9a-f]{8}", lambda m: f"0x{next(it):08x}", r) for r in rows[1:]]
                mcell = cell[:a] + "\n".join(new_rows) + cell[z:]
                meta[(col, name)] = (spec["why"], changed, ws)
                jobs.append((col, name, "committed", pool.submit(one, lake, tmp, col, name, "committed", mcell, proof)))
                jobs.append((col, name, "repaired", pool.submit(one, lake, tmp, col, name, "repaired", mcell, with_insts(proof, ws))))
        got = {(c, n, v): f.result() for c, n, v, f in jobs}
    bad, out = 0, {}
    for col in cols:
        rc, where = got[(col, "unmutated", "repaired")]
        if rc or where:
            print(f"FAIL {col}: the unmutated proof with a regenerated `insts` does not check: {where}")
            return 1
        print(f"ok        {col}: the unmutated proof with `insts` regenerated by a64_insts.py checks")
    for (col, name), (why, changed, ws) in meta.items():
        (rc1, w1), (rc2, w2) = got[(col, name, "committed")], got[(col, name, "repaired")]
        ok = rc1 == rc2 == 1 and rejected(w1[:1], w2)
        bad += not ok
        spelled = "; ".join(f"word {i}: {a64_insts.decode(ws[i])}" for i in changed)
        out[f"{col}:{name}"] = {"why": why, "words": changed, "committed_first": w1[:1], "repaired_fails": w2, "rejected": ok}
        print(f"{'REJECTED' if ok else 'NOT REJECTED'}  {col} {name}: {why.split('.')[0]}\n"
              f"    {spelled}\n"
              f"    committed proof: fails first in `{(w1 or ['nothing'])[0]}`\n"
              f"    `insts` repaired: fails in {w2 or 'nothing'}")
    n = len(meta)
    print(f"tick_mutants: {n - bad}/{n} mutants rejected by the proofs")
    if set(cols) == set(CELLS):
        (PKG / "laws" / "proof_mutants.result.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
