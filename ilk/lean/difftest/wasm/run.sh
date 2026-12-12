#!/usr/bin/env bash
# run.sh: the WebAssembly differential test (README.md). On tosh: tools/ilk-remote tosh --detach -- ilk/lean/difftest/wasm/run.sh
#   run.sh [--phase 1|2|3|all] [-n RANDOM] [--seed S] [--only SUBJECT...] [--partial]     WASM_JOBS=P shards (default 4)
# Builds the model's runner (wasmdiff), generates the cases in P shards, runs each shard in V8 (node), SpiderMonkey (js),
# JavaScriptCore (jsc), Wasmtime and the model, then compare.py gives the verdict; results/phase<P>.json keeps it.
set -euo pipefail
cd "$(dirname "$0")/.."
ROOT=$(cd ../../.. && pwd)
eval "$(bash "$ROOT/tools/wasm-toolchain" env)"
ILK_WASM=${ILK_WASM:-$HOME/.local/opt/ilk-wasm}
WT="$ILK_WASM/wasmtime-py-51.0.0/bin/python"
JSC=${JSC:-/usr/lib/webkit2gtk-4.1/jsc}
export PATH="$HOME/.elan/bin:$PATH"
PHASE=1; N=100000; SEED=wasm-difftest-1; ONLY=(); PARTIAL=()
while [ $# -gt 0 ]; do
  case "$1" in
    --phase) PHASE=$2; shift 2 ;;
    -n) N=$2; shift 2 ;;
    --seed) SEED=$2; shift 2 ;;
    --partial) PARTIAL=(--partial); shift ;;
    --only) shift; while [ $# -gt 0 ] && [ "${1#--}" = "$1" ]; do ONLY+=("$1"); shift; done ;;
    *) echo "run.sh: unknown $1" >&2; exit 2 ;;
  esac
done
lake build wasmdiff 2>&1 | tail -1
P=${WASM_JOBS:-4}
OUT=${OUT:-wasm/out}; mkdir -p "$OUT" wasm/results; rm -f "$OUT"/*
echo "engines: node $(node --version), $(js --version 2>&1 | head -1), jsc $JSC, wasmtime $("$WT" -c 'import importlib.metadata as m; print(m.version("wasmtime"))')"
run_shard() {
  i=$1
  python3 wasm/gen.py --phase "$PHASE" -n "$N" --seed "$SEED" --shard "$i" "$P" ${ONLY[@]:+--only "${ONLY[@]}"} > "$OUT/cases.$i"
  node wasm/engines.js "$OUT/cases.$i" "$OUT/v8.$i"
  js wasm/engines.js "$OUT/cases.$i" "$OUT/sm.$i" > "$OUT/sm.$i"
  "$JSC" wasm/engines.js -- "$OUT/cases.$i" "$OUT/jsc.$i" > "$OUT/jsc.$i"
  "$WT" wasm/wasmtime_run.py "$OUT/cases.$i" "$OUT/wt.$i"
  .lake/build/bin/wasmdiff "$OUT/cases.$i" "$OUT/lean.$i"
}
pids=()
for i in $(seq 0 $((P - 1))); do run_shard "$i" & pids+=("$!"); done
rc=0
for pid in "${pids[@]}"; do wait "$pid" || rc=$?; done
if ((rc)); then exit "$rc"; fi
if ((N < 100000)); then PARTIAL=(--partial); fi
python3 wasm/compare.py "$OUT/cases.*" "$OUT/lean.*" "$OUT/wt.*" "$OUT/v8.*" "$OUT/sm.*" "$OUT/jsc.*" \
  --phase "$PHASE" --min-random "$N" --json "wasm/results/phase$PHASE${PARTIAL[@]:+-partial}${ONLY[@]:+-only}.json" "${PARTIAL[@]}" \
  ${ONLY[@]:+--partial}
