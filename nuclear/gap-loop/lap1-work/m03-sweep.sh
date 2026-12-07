#!/usr/bin/env bash
# Lap-1 M03 basis check (run from lane root on tosh via tools/ilk-remote).
set -u
cd "$(dirname "$0")/../../.."
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
for b in author dense wide; do
  ilk-python nuclear/gap-loop/m03_basis.py --basis $b --out nuclear/gap-loop/lap1-work/m03-$b.json > nuclear/gap-loop/lap1-work/m03-$b.log 2>&1 && echo "done $b" || echo "FAIL $b" &
done
wait
