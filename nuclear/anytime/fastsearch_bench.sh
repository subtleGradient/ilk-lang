#!/bin/sh
# Paired benchmark under one load: every COUNT:SEED runs each ENGINE back to back (warm mode).
# usage: fastsearch_bench.sh KERNEL_THREADS TAG "ENGINES" "COUNTS" "SEEDS"
here=$(dirname "$0"); threads=$1; tag=$2; engines=$3; counts=$4; seeds=$5
for c in $counts; do for s in $seeds; do for e in $engines; do
  $here/fastsearch_gpu.sh $threads $tag-$e-$c-$s --mode warm --engine $e --counts $c --seeds $s
done; done; echo "load after $c: $(uptime)"; done
