#!/usr/bin/env bash
# Lap-1 Euler-grid extension 2 plus the combined fix (run from lane root on tosh).
set -u
cd "$(dirname "$0")/../../.."
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
W=nuclear/gap-loop/lap1-work
r() { tag=$1; shift; ilk-python nuclear/gap-loop/m05_numerics.py "$@" --out $W/m05-$tag.txt > /dev/null 2> $W/m05-$tag.err && echo "done $tag" || echo "FAIL $tag"; }
r e24-p22-s18 --euler 24 & r e28-p22-s18 --euler 28 & r e32-p22-s18 --euler 32 & r e32-p88-s18 --euler 32 --pair-box 88 &
wait
