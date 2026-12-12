# ab.sh: A/B of two modules on some workloads, alternating, in one session: bash ref/wasm/ab.sh A.wasm B.wasm WORKLOADS [ROUNDS]
set -e
cd "$(dirname "$0")/../react"
for r in $(seq 1 ${4:-2}); do
  for m in "$1" "$2"; do
    echo "== $m round $r"
    FLIGHT_WASM_FILE=$m NODE_ENV=production node --conditions=react-server ../wasm/bench.mjs all --quick --only=$3 | grep -v '^{' | grep -v ' react '
  done
done
