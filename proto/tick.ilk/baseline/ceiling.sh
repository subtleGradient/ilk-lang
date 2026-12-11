#!/bin/bash
# Generator ceiling: 4 trivial C servers (cpus 4-7 minus the gen's; period P ms) feed one pinned loadgen (cpu 2).
# Offered load = N * 1000/P updates/s. Reports the generator's cost per update and its CPU; lateness here is mostly the
# trivial servers' own fan-out and is NOT the generator's. Usage: ceiling.sh N PERIOD_MS [SERVER_CPUS]
set -e
B=$(dirname "$0"); O=$B/out; mkdir -p $O
cc -O2 -Wall -o $O/loadgen $B/loadgen.c; cc -O2 -Wall -o $O/trivial_server $B/trivial_server.c
ulimit -n 524288
N=${1:-20000}; P=${2:-1000}; SC=${3:-4,5,6,7}
echo "load before: $(cut -d' ' -f1-3 /proc/loadavg)"
PIDS=(); PL=""; i=0
for c in ${SC//,/ }; do taskset -c $c $O/trivial_server $((27090+i)) $P & PIDS+=($!); PL+="${PL:+,}$((27090+i))"; i=$((i+1)); done
sleep 0.5
taskset -c 2 $O/loadgen -p $PL -n $N -r ${RATE:-2000} -d 6 -w 2 -c 2 -l 100000 || true
echo "load after: $(cut -d' ' -f1-3 /proc/loadavg)"
kill ${PIDS[@]}
