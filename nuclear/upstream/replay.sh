#!/usr/bin/env bash
# replay.sh: run the vendored asymmetric-tensor nuclear scripts as they are and keep what they print.
#
#   tools/ilk-remote --fetch nuclear/upstream/replay/ HOST -- nuclear/upstream/replay.sh REV [SCRIPT...]
#
# REV names the upstream revision the vendored tree holds (it only labels the output folder; the receipt records
# each script's sha256). Each script runs unmodified from an empty scratch directory with `ilk-python` (NumPy,
# SciPy), one at a time. temp.py is the one exception: the author pasted a console log after `main()`, so the
# copy that runs is cut at that log's first line (the cut line is recorded). Nothing here judges the numbers.
set -uo pipefail
REV=${1:?usage: replay.sh REV [SCRIPT...]}; shift
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
SRC="$ROOT/repos/asymmetric-tensor/Nuclear Geometry"
HOST=$(hostname -s)
OUT="$ROOT/nuclear/upstream/replay/$REV/$HOST"; mkdir -p "$OUT"
[ $# -gt 0 ] || set -- trefoil_00_build_step12_bank.py trefoil_01_part1_hadron_and_static_suite.py \
  trefoil_02_static_cuts_and_scission_paths.py trefoil_03_part2_fewbody_quantum_a1_to_a5.py \
  trefoil_04_part2_quantum_gcm_z3_to_z7.py temp.py
sha() { (sha256sum "$1" 2>/dev/null || shasum -a 256 "$1") | cut -d' ' -f1; }
PY=$(command -v ilk-python) || { echo "replay: no ilk-python on PATH (run through tools/ilk-remote)" >&2; exit 2; }
for s in "$@"; do
  n=${s%.py}; work=$(mktemp -d); run="$work/$s"; note=
  cp "$SRC/$s" "$run"
  if [ "$s" = temp.py ]; then
    cut=$(grep -n '^\[Stage 1/4' "$run" | head -1 | cut -d: -f1)
    [ -n "$cut" ] && { head -n $((cut - 1)) "$SRC/$s" > "$run"; note="cut at line $cut (pasted console log removed)"; }
  fi
  t0=$(date +%s)
  ( cd "$work" && PYTHONDONTWRITEBYTECODE=1 "$PY" "$s" ) > "$OUT/$n.out" 2> "$OUT/$n.err"; rc=$?
  t1=$(date +%s)
  for f in "$work"/*; do [ "$f" != "$run" ] && [ -f "$f" ] && cp "$f" "$OUT/$n.$(basename "$f")"; done
  {
    echo "script: Nuclear Geometry/$s"; echo "upstream_rev: $REV"; echo "sha256: $(sha "$SRC/$s")"
    [ -n "$note" ] && echo "modified: $note" && echo "sha256_run: $(sha "$run")"
    echo "host: $HOST ($(uname -sm))"; echo "cpu: $( (sysctl -n machdep.cpu.brand_string || grep -m1 'model name' /proc/cpuinfo | cut -d: -f2) 2>/dev/null | xargs)"
    echo "python: $("$PY" -c 'import sys,numpy,scipy;print(sys.version.split()[0],"numpy",numpy.__version__,"scipy",scipy.__version__)')"
    echo "started_utc: $(date -u -r "$t0" +%Y-%m-%dT%H:%M:%SZ 2>/dev/null || date -u -d "@$t0" +%Y-%m-%dT%H:%M:%SZ)"
    echo "wall_seconds: $((t1 - t0))"; echo "exit_code: $rc"
    echo "stdout_lines: $(wc -l < "$OUT/$n.out" | xargs)"; echo "stderr_lines: $(wc -l < "$OUT/$n.err" | xargs)"
  } > "$OUT/$n.receipt.txt"
  echo "== $s: rc $rc, $((t1 - t0)) s, $(wc -l < "$OUT/$n.out" | xargs) lines"
  rm -rf "$work"
done
