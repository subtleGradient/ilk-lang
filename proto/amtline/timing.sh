#!/usr/bin/env bash
# where the cycles of crun go (timing_core.c), at -O3 AVX2 and at the portable -O2: bash timing.sh [N]
cd "$(dirname "$0")"
N=${1:-600}
gcc -O3 -mavx2 -ffp-contract=off -fno-math-errno -o /tmp/timing_core timing_core.c -lm && /tmp/timing_core $N
echo "-- portable -O2 (SSE2):"
gcc -O2 -ffp-contract=off -fno-math-errno -o /tmp/timing_core2 timing_core.c -lm && /tmp/timing_core2 $N
