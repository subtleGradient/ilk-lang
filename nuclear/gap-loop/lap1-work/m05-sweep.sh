#!/usr/bin/env bash
# Lap-1 numerical sweep of the M05 replay (run from lane root on tosh via tools/ilk-remote).
set -u
cd "$(dirname "$0")/../../.."
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2
W=nuclear/gap-loop/lap1-work
run() { tag=$1; shift; ilk-python nuclear/gap-loop/m05_numerics.py "$@" --out $W/m05-$tag.txt > /dev/null 2> $W/m05-$tag.err && echo "done $tag" || echo "FAIL $tag"; }
export -f run; export W
printf '%s\n' \
 "e4-p22-s18 --euler 4" "e6-p22-s18 --euler 6" "e8-p22-s18 --euler 8" "e10-p22-s18 --euler 10" \
 "e4-p44-s18 --pair-box 44" "e4-p88-s18 --pair-box 88" "e4-p22-s36 --s3-box 36" "e4-p22-s72 --s3-box 72" \
 | xargs -P 3 -I{} bash -c 'run {}'
