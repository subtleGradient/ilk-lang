#!/usr/bin/env bash
# One full M04 main() per (pool, cap) pair, interleaved: from the repository root,  cap.sh OUTDIR [REPS]
# pool: before (before/, threads started per call) or after (persistent). cap: the work a thread must be given
# (m04_each_rotation's divisor), 100000 in 3f4041b.
set -euo pipefail
D=$(mkdir -p "$1" && cd "$1" && pwd)
ROOT=$PWD
W=nuclear/theory/results/ilk-shared-pool-work
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
ARMS=${ARMS:-"before-100000 before-20000 before-5000 before-2000 before-500 after-100000 after-20000 after-5000 after-2000 after-500"}
for arm in $ARMS; do
    pool=${arm%-*} cap=${arm#*-} r=$T/$arm
    mkdir -p "$r/proto" "$r/nuclear/theory/results"
    ln -s "$ROOT/repos" "$r/repos"
    cp -R nuclear/theory/results/m04-fast-kernel-work "$r/nuclear/theory/results/"
    cp -R proto/common.ilk "$r/proto/"
    if [ "$pool" = before ]; then src=$W/before; else src=proto; fi
    cp -R "$src/m04core.ilk" "$src/m05core.ilk" "$r/proto/"
    sed -i.bak "s|work \* (long)j->nrot / [0-9A-Z_]*;|work * (long)j->nrot / $cap;|" "$r/proto/m04core.ilk/impl/c99/_m04.h"
    grep -q "/ $cap;" "$r/proto/m04core.ilk/impl/c99/_m04.h"
done
for rep in $(seq 1 "${2:-2}"); do
    for arm in $ARMS; do
        M04CORE_CACHE=$T/cache ilk-python "$T/$arm/nuclear/theory/results/m04-fast-kernel-work/fullrun.py" c "$D/$arm-$rep" >/dev/null
        ilk-python - "$arm" "$D/$arm-$rep/c.json" <<'PY'
import json, sys
j = json.load(open(sys.argv[2]))
k = ("slater_ie_covariant", "delta_t_box_unified", "delta_t_gordon_perp", "r2_ilam_cov", "q2_slater_batch")
print(f"{sys.argv[1]:14s} wall {j['wall_s']:.1f} s cpu {j['cpu_s']:.0f} s load {j['load_before'][0]:.1f} | "
      + " ".join(f"{n.split('_')[0] if n != 'delta_t_gordon_perp' else 'gordon'} {j['self_s'][n]:.1f}" for n in k))
PY
        [ -n "${KEEP:-}" ] || rm -f "$D/$arm-$rep/c.npz" "$D/$arm-$rep/c.txt"
    done
done | tee "$D/cap.txt"
