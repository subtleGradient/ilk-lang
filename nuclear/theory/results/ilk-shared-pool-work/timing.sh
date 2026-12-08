#!/usr/bin/env bash
# The speed receipt of one host, from the repository root:  timing.sh OUTDIR [REPS]
set -euo pipefail
D=$1
W=nuclear/theory/results/ilk-shared-pool-work
mkdir -p "$D"
cc -O2 -Iproto/common.ilk/impl/c99 -I$W/before/m05core.ilk/impl/c99 -o "$D/overhead" $W/overhead.c -pthread -lm
"$D/overhead" | tee "$D/overhead.md"
rm "$D/overhead"
bash $W/speed.sh "$D" "${2:-2}"
