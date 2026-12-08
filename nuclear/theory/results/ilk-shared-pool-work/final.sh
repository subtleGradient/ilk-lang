#!/usr/bin/env bash
# The committed code's full M04 main() against before/, bit for bit, on all CPUs and on one thread; and the m04core
# checks and golden bit comparison. From the repository root:  final.sh OUTDIR
set -euo pipefail
D=$(mkdir -p "$1" && cd "$1" && pwd)
W=nuclear/theory/results/ilk-shared-pool-work
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
ilk-python $W/bits.py | tee "$D/bits.json"
KEEP=1 ARMS="before-100000 after-2000" bash $W/cap.sh "$D" 1
M04CORE_THREADS=1 ilk-python nuclear/theory/results/m04-fast-kernel-work/fullrun.py c "$D/after-2000-1" >/dev/null
for n in c c-1t; do
    ilk-python nuclear/theory/results/m04-fast-kernel-work/bits.py "$D/before-100000-1/c" "$D/after-2000-1/$n"
done | sed "s|$D/||g" | tee "$D/m04-bits.txt"
rm -f "$D"/*/*.npz "$D"/*/*.txt
ilk check proto/m04core.ilk
