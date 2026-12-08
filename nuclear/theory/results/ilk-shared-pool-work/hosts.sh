#!/usr/bin/env bash
# One host's fidelity pass, from the repository root:  hosts.sh OUTDIR
set -euo pipefail
D=$1
W=nuclear/theory/results/ilk-shared-pool-work
mkdir -p "$D"
export OPENBLAS_NUM_THREADS=1
cc -O2 -Iproto/common.ilk/impl/c99 -o "$D/pooltest" $W/pooltest.c -pthread -ldl
cc -O2 -shared -fPIC -Iproto/common.ilk/impl/c99 -o "$D/parfor.so" proto/common.ilk/impl/c99/parfor.c -pthread
"$D/pooltest" "$D/parfor.so" | tee "$D/pooltest.txt"
ilk-python $W/bits.py | tee "$D/bits.json"
ilk check proto/common.ilk --col vexp,parfor
ilk check proto/m05core.ilk
ilk check proto/m04core.ilk
