#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
cache=${1:?provide a cache directory with the three pinned files}
cpu=$(python3 -c 'import os; print(min(os.sched_getaffinity(0)))')
repeat=$(mktemp -d)
trap 'rm -rf "$repeat"' EXIT
mkdir -p results
TIMEFORMAT='%3R wall seconds'
for pass in first second; do
  out="$repeat/$pass"
  { time taskset -c "$cpu" python3 -B control.py "$cache" "$out" 2>&3; } \
    3>&2 2>"$repeat/$pass.time"
done
for name in chart.csv summary.csv chart.svg; do
  cmp "$repeat/first/$name" "$repeat/second/$name"
done
cp "$repeat/first/"* results/
{
  hostname -s
  python3 --version
  echo "CPU affinity: $cpu"
  echo "Both cached passes byte-identical (cmp); timings include interpreter startup:"
  cat "$repeat/first.time" "$repeat/second.time"
  sha256sum control.py binding-v1.json
  (cd results && sha256sum chart.csv summary.csv chart.svg)
} >results/receipt.txt
cat results/receipt.txt results/summary.csv
