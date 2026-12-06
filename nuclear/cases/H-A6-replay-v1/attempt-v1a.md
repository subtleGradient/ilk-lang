# v1a — UNRATIFIED public replay

Contract K = `29b8285`, path `nuclear/cases/H-A6-replay-v1/contract.md`.
F = commit first adding this attempt file and its independent checker. Frozen
method C/F/U, checker and runner are the blobs in this case directory at F;
policy imported by checker is `nuclear/policy/score.py` at F. Target is
`63bcc0c:nuclear/data/refs.toml`, `[ref.h.1s2s]`, controller only.
Expected outputs relative to this directory: `results/v1a/tosh.json` and
`results/v1a/cake.json`; retain failed attempts rather than replacing them.
Once both files are collected, commit **only** these artifacts as direct child
O of F (use a separate evidence branch if the work branch has advanced).
Assess from the frozen checker after committing O. Verify each original
artifact by hash and compare the two hosts' science fields independently of
timing; these are replays of one observation, not two tests.

Commands from repository root (after meter validation, one job per host):

```sh
C=nuclear/cases/H-A6-replay-v1
F=$(git log --format=%H --diff-filter=A -- "$C/attempt-v1a.md")
src=$(git show "$F:$C/native/hpilot.c" | sha256sum | cut -d' ' -f1)
runner=$(git show "$F:$C/worker.py" | sha256sum | cut -d' ' -f1)
mkdir -p "$C/results/v1a"
for h in tosh cake; do
  test ! -e "$C/results/v1a/$h.json" || exit 1
  tools/ilk-remote --no-merge --fetch "$C/results/v1a/$h.json" "$h" -- \
    python3 "$C/worker.py" "$h" v1a "$F" "$src" "$runner" || exit 1
  test -s "$C/results/v1a/$h.json" || exit 1
done
```

`worker.py` builds inside an empty scratch directory from the verified C file;
the compiled solver takes only the `K` and optional `M` on its command line,
does not open any files, and is not linked to the reference scorer. On the
controller, `python3 -B "$C/assess.py" "$C/results/v1a/$h.json"` checks
per-method metered, cold, warm and primer outputs. Transport overwrites are
not a replay protocol: perform any subsequent independent run in a fresh lane.
