#!/usr/bin/env bash
# evidence.sh: the WebAssembly encoder's evidence run (tosh, through tools/ilk-remote --detach). Writes
# ref/results/wasm-*.json, each naming the module it is about ("cells": {"encode/wasm": identity}), so that
# `ilk wasm --check` reports it stale once the module changes.
#   conform, server.node, hand + 1,000,000 (seed flight-1m, the laws' own run): the module on conform's arenas, and the
#            whole JavaScript path (value -> the wrapper's own arena -> pieces of 1 to 16384 bytes)
#   numbers  100,000,000 numbers against V8's JSON.stringify (numbers.mjs)
#   browser  hand + 100,000 vectors with React's bytes, in headless Chromium (browser.mjs)
#   test_js  the JavaScript host on shapes conform doesn't make, and what it must refuse (test_js.mjs)
#   bench    the speed table (bench.mjs), with the host's load before and after
set -u
cd "$(dirname "$0")/.."
R=results
mkdir -p $R
ID=$(cd ../../.. && python3 ilk/ilk.py wasm --id proto/flight.ilk/impl/wasm/encode.ilk.wasm.htm)
stamp() {   # stamp FILE: add the module identity and the date to a results file
  python3 - "$1" "$ID" <<'EOF'
import json, sys, time
p, ident = sys.argv[1], sys.argv[2]
d = json.load(open(p))
d = {"cells": {"encode/wasm": ident}, "stamped": time.strftime("%Y-%m-%d %H:%M:%S %z"), **d}
json.dump(d, open(p, "w"), indent=1, ensure_ascii=False)
open(p, "a").write("\n")
EOF
}
[ -d react/node_modules ] || (cd react && npm ci --silent)
rc=0
(cd react && NODE_ENV=production node --conditions=react-server ../wasm/test_js.mjs) > $R/wasm-test-js.txt 2>&1 || rc=1
tail -1 $R/wasm-test-js.txt
for m in arena value; do
  python3 conform.py --count 1000000 --jobs 3 --seed flight-1m --impl "node wasm/impl.mjs $m" --out $R/wasm-conform-$m-1m.json || rc=1
  stamp $R/wasm-conform-$m-1m.json
  python3 -c "import json,sys;d=json.load(open('$R/wasm-conform-$m-1m.json'));print('$m', d['values'], d['react_equal'], d['impl_equal']);sys.exit(d['impl_equal']!=d['values'])" || rc=1
done
node wasm/numbers.mjs 100000000 20261211 > $R/wasm-numbers-100m.json || rc=1
stamp $R/wasm-numbers-100m.json
bash wasm/browser_quick.sh 100000 flight-browser $R/wasm-browser-100k.json || rc=1
stamp $R/wasm-browser-100k.json
(cd react && uptime && NODE_ENV=production FLIGHT_WASM_ID=$ID node --conditions=react-server ../wasm/bench.mjs all --out ../$R/wasm-bench.json && uptime) || rc=1
stamp $R/wasm-bench.json
exit $rc
