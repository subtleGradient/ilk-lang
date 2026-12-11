#!/bin/bash
# build + tiny smoke test; run from the lane root on tosh
set -e
B=proto/tick.ilk/baseline; O=$B/out; mkdir -p $O
cc -O2 -Wall -o $O/loadgen $B/loadgen.c; cc -O2 -Wall -o $O/trivial_server $B/trivial_server.c
ulimit -n 524288
PORT=18080 taskset -c 1 $O/trivial_server 18080 & S=$!
sleep 0.3
taskset -c 2 $O/loadgen -p 18080 -n 1000 -d 5 -w 2 -P $S -c 2 || true
kill $S
