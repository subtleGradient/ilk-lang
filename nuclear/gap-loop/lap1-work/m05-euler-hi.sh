#!/usr/bin/env bash
# Lap-1 Euler-grid extension: run from lane root; args = list of N.
set -u
cd "$(dirname "$0")/../../.."
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2
W=nuclear/gap-loop/lap1-work
for n in "$@"; do
  ilk-python nuclear/gap-loop/m05_numerics.py --euler $n --out $W/m05-e$n-p22-s18.txt > /dev/null 2> $W/m05-e$n-p22-s18.err && echo "done e$n" || echo "FAIL e$n" &
done
wait
