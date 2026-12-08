#!/usr/bin/env bash
# Before and after, interleaved, on one host, from the repository root:  speed.sh OUTDIR [REPS]
#   before   the packages in before/ (3f4041b: threads started on every call)
#   after    the working tree (persistent pool)
#   grain    after, with m04core's one-thread-per-1e5-work cap lowered to 2e4 (M04 only)
# Measured before the cap changed: this script reproduces its receipt at the commit that recorded it.
# Each arm: all nine M05 cores at N = 48 (all CPUs, one thread) and one full M04 main() (all CPUs, one thread).
set -euo pipefail
D=$(mkdir -p "$1" && cd "$1" && pwd)
REPS=${2:-2}
ROOT=$PWD
W=nuclear/theory/results/ilk-shared-pool-work
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
for arm in before after grain; do
    r=$T/$arm
    mkdir -p "$r/proto" "$r/nuclear/theory/results"
    ln -s "$ROOT/repos" "$r/repos"
    ln -s "$ROOT/nuclear/theory/machines" "$r/nuclear/theory/machines"
    cp -R nuclear/theory/results/m04-fast-kernel-work nuclear/theory/results/m05-fast-kernel-work "$r/nuclear/theory/results/"
    cp -R proto/common.ilk "$r/proto/"
    if [ $arm = before ]; then src=$W/before; else src=proto; fi
    cp -R "$src/m04core.ilk" "$src/m05core.ilk" "$r/proto/"
done
sed -i.bak 's|work \* (long)j->nrot / 100000|work * (long)j->nrot / 20000|' "$T/grain/proto/m04core.ilk/impl/c99/_m04.h"
grep -q '/ 20000' "$T/grain/proto/m04core.ilk/impl/c99/_m04.h"
for rep in $(seq 1 "$REPS"); do
    for arm in before after grain; do
        r=$T/$arm
        out=$D/$arm-$rep
        mkdir -p "$out"
        export M04CORE_CACHE=$T/cache4 M05CORE_CACHE=$T/cache5
        echo "== rep $rep $arm: load $(uptime | sed 's/.*average[s]*: //')"
        if [ $arm != grain ]; then
            ilk-python "$r/nuclear/theory/results/m05-fast-kernel-work/bench.py" speed "$out/m05.json" --grids 48 --kinds call,c1
        fi
        ilk-python "$r/nuclear/theory/results/m04-fast-kernel-work/fullrun.py" c "$out/m04" >/dev/null
        if [ $arm != grain ]; then
            M04CORE_THREADS=1 ilk-python "$r/nuclear/theory/results/m04-fast-kernel-work/fullrun.py" c "$out/m04" >/dev/null
        fi
    done
done
echo "== M04 full main(): every recorded matrix, spectrum and B(E2) result against before-1/c"
for f in "$D"/*/m04/*.npz; do
    ilk-python nuclear/theory/results/m04-fast-kernel-work/bits.py "$D/before-1/m04/c" "${f%.npz}"
done | sed "s|$D/||g" | tee "$D/m04-bits.txt"
ilk-python $W/speed_table.py "$D" | tee "$D/tables.md"
