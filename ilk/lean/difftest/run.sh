#!/usr/bin/env bash
# The AArch64 hardware differential test, one command. Needs an AArch64 macOS host (cake) with Lean on PATH
# through elan:
#
#     tools/ilk-remote cake -- ilk/lean/difftest/run.sh                # every encoding: edge set + 100000 random states
#     tools/ilk-remote cake -- ilk/lean/difftest/run.sh -n 2000        # a quick pass (the verdict says FAIL: too few cases)
#     tools/ilk-remote cake -- ilk/lean/difftest/run.sh --only ADD_64_addsub_imm
#
# Options (all optional): -n RANDOM_CASES_PER_ENCODING (default 100000), -s SEED, --only ENCODING_ID, --no-edge,
# --fpcr V (every case under FPCR = V: FMUL must then mismatch, because the model faults).
# A64_JOBS=N sets the number of parallel shards (default 4; each is a native process piped to a Lean process).
# Exit 0 only when every encoding in the model's table ran its edge set and at least -n random cases with zero
# mismatches (--only and --no-edge check less, and say PARTIAL instead of PASS). README.md says how it works.
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$HOME/.elan/bin:$PATH"
[ "$(uname -sm)" = "Darwin arm64" ] || { echo "run.sh: this test executes instructions natively and needs macOS on AArch64 (cake)"; exit 2; }
n=100000; partial=""
table=../test/encodings.txt
setup=""
if [ "${1:-}" = --setup ]; then table=setup; setup=--setup; shift; fi
for ((i = 1; i <= $#; i++)); do
  a="${!i}"
  if [ "$a" = "-n" ]; then j=$((i + 1)); n="${!j}"; fi
  if [ "$a" = "--only" ] || [ "$a" = "--no-edge" ] || [ "$a" = "--fpcr" ]; then partial="--partial"; fi
done
jobs_n="${A64_JOBS:-4}"
mkdir -p build
rm -f build/out.* build/native.*.err build/diff.*.err
cc -O2 -Wall -Werror -o build/a64native a64native.c a64stub.S
lake build a64diff
pids=()
for ((s = 0; s < jobs_n; s++)); do
  ( set -o pipefail
    build/a64native --shard "$s" "$jobs_n" "$@" "$table" 2> "build/native.$s.err" |
      .lake/build/bin/a64diff --min-random "$n" $partial $setup --shard "$s" "$jobs_n" > "build/out.$s" 2> "build/diff.$s.err" ) &
  pids+=($!)
done
rc=0
for p in "${pids[@]}"; do wait "$p" || rc=1; done
cat build/native.*.err build/diff.*.err >&2 || true
echo "encoding                  edge set   random   mismatches   (SP faults)"
grep -hv "^SUMMARY" build/out.* | grep -v "^encoding " | sort -k1,1 || true
read -r encs cases bad failed < <(cat build/out.* | awk '/^SUMMARY/ {e+=$2; c+=$3; b+=$4; f+=$5} END {print e, c, b, f}')
echo "$encs encodings, $cases cases, $bad mismatching"
if [ "$rc" != 0 ] || [ "$failed" != 0 ]; then echo "A64 DIFFTEST FAIL"; exit 1; fi
if [ -n "$partial" ]; then echo "A64 DIFFTEST PARTIAL: zero mismatches, but not every encoding or the full case count ran"; exit 0; fi
echo "A64 DIFFTEST PASS: every entry in $table, edge set and >= $n random cases each, zero mismatches"
