# quick.sh: a fast round on tosh while working: the module validates, 2M numbers equal V8's, conform on 3000 values both
# ways, and (with an argument) the bench on some workloads: bash ref/wasm/quick.sh [products,doubles,...]
set -e
cd "$(dirname "$0")/../../../.."
eval "$(tools/wasm-toolchain env)"
wasm-tools validate --features all proto/flight.ilk/bin/wasm32/encode.wasm && echo VALID
cd proto/flight.ilk/ref
[ -d react/node_modules ] || (cd react && npm ci --silent)
node wasm/numbers.mjs 2000000 11 | cut -c1-120
for m in arena value; do
  python3 conform.py --count 3000 --jobs 3 --seed wq1 --impl "node wasm/impl.mjs $m" --out /tmp/wq-$m.json > /dev/null || true
  python3 -c "import json;d=json.load(open('/tmp/wq-$m.json'));print('conform $m', d['values'], 'react', d['react_equal'], 'impl', d['impl_equal'])"
done
if [ -n "${1:-}" ]; then cd react && uptime && NODE_ENV=production node --conditions=react-server ../wasm/bench.mjs all --quick --only=$1 | grep -v '^{'; fi
