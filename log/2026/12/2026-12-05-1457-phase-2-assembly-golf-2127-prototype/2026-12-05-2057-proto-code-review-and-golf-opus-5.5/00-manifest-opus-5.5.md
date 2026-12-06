Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2057-proto-code-review-and-golf-opus-5.5/2026-12-05-2057-proto-code-review-and-golf-opus-5.5|review index]]

# Review Manifest

- **Date:** 2026-12-05
- **Repository:** local repository `/home/tom/Work/tries/2026-12-05-assembly-code` (no remote)
- **PR:** none. The review target is the whole `proto/` tree, the MayaZ-17M interlinear-kernel prototype.
- **Worktree:** `/home/tom/Work/tries/2026-12-05-assembly-code` (branch `master`, clean)
- **Target Commit:** `3fd3d5b3e1937bff29a15dfaae52d86c3a84ad1f` (HEAD, 20:55)
- **Base Commit:** `2df084f598c92a440070ad46a368c6441e1f66b0`, the parent of `8dac1e2`. `8dac1e2` added all 194
  `proto/` files in one commit. Since then, `b11d151` and `3fd3d5b` touched only `.gitignore` and a binary outside
  `proto/`.
- **Diff Command:** `git diff 2df084f..3fd3d5b -- proto/`
- **Frozen snapshot for the lanes:** `git archive 3fd3d5b proto`, extracted to the session scratchpad
  (`…/scratchpad/frozen-3fd3d5b/proto`). The lanes read and experiment only there.
- **Reference note:** [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-2051-ilk-lessons-learned-opus-5.5|ILK lessons learned]]
- **Skills:** code-review (prosecution → defense → verdict), golfing (Thing Golf v3.1, Decision Golf v1.0),
  dated-log-notes

## Who reviews what

The implementing lane (opus-5.5) wrote this code, so its own prosecution is biased toward what it already knows.
Prosecution therefore runs in independent lanes as well. Each starts from a fresh context, reads the frozen copy,
and writes one findings file under `lanes/`. The lanes are the same model lineage as the author, which limits what
their silence means.

| Lane | Scope |
|---|---|
| A, tool and trust chain | `ilk/ilk.py`, `ilk/bud.py`, `ledger.json`, `build/binding.json` |
| B, CPU tiers | `mayaz.ilk`: `_prelude` and the `\c99`/`\t8103` cells, `decide`, `_api` |
| C, GPU tier | `mayaz.ilk`: `_agx_host`, the `\agx` cells, `decide_agx`, `decide_auto`; the agx generator in `ilk.py` |
| D, boundary, claims and hygiene | `mayaz_ctypes.py`, `demo.py`, `bench/`, `ref/`, `notes/`, the notes' claims, the git contents |
| G, golf rater | Thing Golf and Decision Golf, scored independently of the prosecution |
| author (opus-5.5) | its own prosecution pass, then the defense brief and the verdict for every finding |
