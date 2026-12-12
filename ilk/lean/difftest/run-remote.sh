#!/usr/bin/env bash
# The differential test with the hardware on a machine that has neither a compiler nor Lean: an AArch64 Linux host
# (renegade, a Cortex-A53) runs the instructions, and this host (Lean: tosh) compares.
#
#     tools/ilk-remote tosh -- ilk/lean/difftest/run-remote.sh HARNESS HOST "ID ID ..." [-n N] [--keep DIR] [a64native options]
#
# HARNESS is a64native built static on any AArch64 Linux host:
#     gcc -O2 -Wall -Werror -static -o a64native a64native.c a64stub.S     (gold: through tools/gold-slot, one compile)
# It is copied to HOST with the table (../test/encodings.txt) and run there over ssh, once for each ID in the third
# argument ("all": every encoding of the table), each with its edge set and -n random cases (default 100000). The
# stream comes back over ssh and a64diff compares it here. --keep DIR also saves each stream as DIR/ID.stream, for
# replaying against a changed model (tick_isa_mutants.py). The verdict is per encoding: this script never prints
# run.sh's PASS for the whole table unless the IDs were "all" and every row passed.
set -euo pipefail
harness="$(realpath "$1")"; host="$2"; ids="$3"; shift 3
cd "$(dirname "$0")"
export PATH="$HOME/.elan/bin:$PATH"
n=100000; keep=""; rest=()
while [ $# -gt 0 ]; do
  case "$1" in
    -n) n="$2"; shift 2 ;;
    --keep) keep="$2"; shift 2 ;;
    *) rest+=("$1"); shift ;;
  esac
done
whole=0
if [ "$ids" = all ]; then ids="$(awk '{print $1}' ../test/encodings.txt | tr '\n' ' ')"; whole=1; fi
lake build a64diff
ssh "$host" 'mkdir -p /tmp/ilk-a64diff'
scp -q "$harness" "$host:/tmp/ilk-a64diff/a64native"
scp -q ../test/encodings.txt "$host:/tmp/ilk-a64diff/encodings.txt"
echo "hardware: $host: $(ssh "$host" 'uname -srm; grep -m1 "CPU implementer" /proc/cpuinfo; grep -m1 "CPU part" /proc/cpuinfo; grep -m1 "CPU revision" /proc/cpuinfo' | tr '\n\t' '  ')"
echo "harness: sha256 $(sha256sum "$harness" | cut -c1-16)  comparator: $(uname -srm)"
if [ -n "$keep" ]; then mkdir -p "$keep"; fi
bad=0; rows=0; cases=0; mism=0
echo "encoding                  edge set   random   mismatches   (SP faults)"
for id in $ids; do
  out=$(mktemp)
  if [ -n "$keep" ]; then
    ssh "$host" "/tmp/ilk-a64diff/a64native -n $n --only $id ${rest[*]:-} /tmp/ilk-a64diff/encodings.txt 2>/dev/null" > "$keep/$id.stream"
    .lake/build/bin/a64diff --partial < "$keep/$id.stream" > "$out" || true
  else
    ssh "$host" "/tmp/ilk-a64diff/a64native -n $n --only $id ${rest[*]:-} /tmp/ilk-a64diff/encodings.txt 2>/dev/null" |
      .lake/build/bin/a64diff --partial > "$out" || true
  fi
  row=$(grep "^$id " "$out" || true)
  echo "$row"
  read -r _ e r b _ <<< "$row" || true
  rows=$((rows + 1)); cases=$((cases + ${e:-0} + ${r:-0})); mism=$((mism + ${b:-1}))
  if [ -z "$row" ] || [ "${b:-1}" != 0 ] || [ "${e:-0}" = 0 ] || [ "${r:-0}" -lt "$n" ]; then bad=1; echo "  FAIL $id"; tail -3 "$out"; fi
  rm -f "$out"
done
echo "$rows encodings, $cases cases, $mism mismatching"
if [ "$bad" != 0 ]; then echo "A64 DIFFTEST FAIL ($host)"; exit 1; fi
if [ "$whole" = 1 ]; then echo "A64 DIFFTEST PASS on $host: every encoding in the model's table, edge set and >= $n random cases each, zero mismatches"
else echo "A64 DIFFTEST PARTIAL on $host: zero mismatches for the $rows encodings named, edge set and >= $n random cases each; the rest of the table was not run here"; fi
