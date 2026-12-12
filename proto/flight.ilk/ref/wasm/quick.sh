set -e
eval "$(tools/wasm-toolchain env)"
wasm-tools validate proto/flight.ilk/bin/wasm32/encode.wasm && echo VALID
cd proto/flight.ilk/ref
[ -d react/node_modules ] || (cd react && npm ci --silent)
for m in arena value; do
python3 conform.py --count 3000 --jobs 3 --seed wq1 --impl "node wasm/impl.mjs $m" --out /tmp/wq-$m.json > /dev/null || true
python3 -c "import json;d=json.load(open('/tmp/wq-$m.json'));print('$m', d['values'], d['react_equal'], d['impl_equal'])"
done
