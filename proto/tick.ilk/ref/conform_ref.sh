#!/usr/bin/env bash
# Run conform against the reference server, on this host: one server with the law's N, one with a cap of 100 for the
# cap check. Results go to $OUT (default: proto/tick.ilk/ref/results/). Extra arguments go to the main conform run.
#   proto/tick.ilk/ref/conform_ref.sh [--skip slow] ...
set -u
here=$(cd "$(dirname "$0")" && pwd)
out=${OUT:-$here/results}
mkdir -p "$out"
port=${PORT:-$((40000 + RANDOM % 20000))}   # not a fixed port: another lane on the host may load-test one
cport=$((port + 8))
python3 -I "$here/tick_ref.py" --port "$port" --host 127.0.0.1 >"$out/ref.log" 2>&1 &
ref=$!
python3 -I "$here/tick_ref.py" --port "$cport" --host 127.0.0.1 --cap 100 >"$out/ref-cap.log" 2>&1 &
refcap=$!
trap 'kill $ref $refcap 2>/dev/null' EXIT
sleep 1
python3 -I "$here/conform.py" "127.0.0.1:$port" --nports 8 --json "$out/conform.json" "$@"
rc=$?
python3 -I "$here/conform.py" "127.0.0.1:$cport" --nports 8 --only cap --cap 100 --json "$out/conform-cap.json"
rc2=$?
echo "conform_ref: main rc=$rc, cap rc=$rc2"
exit $((rc | rc2))
