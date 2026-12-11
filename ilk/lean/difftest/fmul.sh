#!/usr/bin/env bash
# The bulk product test of FMUL: millions of float32 products from hardware against the model's fpMul32.
#
#     tools/ilk-remote cake -- ilk/lean/difftest/fmul.sh                  # 12,000,000 lane products on cake's M4, FPCR 0: must PASS
#     tools/ilk-remote cake -- ilk/lean/difftest/fmul.sh --fpcr 0xc00000  # the same cases, round toward zero: must FAIL
#                                                        --fpcr 0x1000000 # flush to zero: must FAIL
#                                                        --fpcr 0x2000000 # default NaN: must FAIL
#     tools/ilk-remote tosh -- ilk/lean/difftest/fmul.sh --numpy          # NumPy float32 on x86-64; NaN payloads not compared
#
# Options: -n LANE_PRODUCTS (default 12000000), -s SEED, --fpcr V, --numpy. The stream is kept as build/fmul.stream
# (fmul_mutants.py replays it). README.md says what the cases are.
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$HOME/.elan/bin:$PATH"
n=12000000; numpy=""; pass=()
while [ $# -gt 0 ]; do
  case "$1" in
    -n) n="$2"; shift 2 ;;
    --numpy) numpy=1; shift ;;
    -s|--fpcr) pass+=("$1" "$2"); shift 2 ;;
    *) echo "fmul.sh: unknown argument $1"; exit 2 ;;
  esac
done
mkdir -p build
lake build fmuldiff
if [ -n "$numpy" ]; then
  ilk-python fmul_numpy.py "$n" > build/fmul.stream
  .lake/build/bin/fmuldiff --nan-any < build/fmul.stream
else
  [ "$(uname -sm)" = "Darwin arm64" ] || { echo "fmul.sh: the native run needs macOS on AArch64 (cake); elsewhere use --numpy"; exit 2; }
  cc -O2 -Wall -Werror -o build/a64native a64native.c a64stub.S
  build/a64native --fmul "$n" ${pass[@]+"${pass[@]}"} > build/fmul.stream
  .lake/build/bin/fmuldiff < build/fmul.stream
fi
