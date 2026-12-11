#!/bin/bash
# Ramp a tick server until a law breaks. Usage: ramp.sh RUNTIME "N1 N2 ..." [SERVER_CMD...]
#   RUNTIME  label only (node | bun | ...), also picks the default command: node server.js / bun server.js
#   The server runs on cpus $SRV_CPUS (default 0,1), the generator on cpu $GEN_CPU (default 3), never sharing a cpu.
# Each step is a FRESH server (no state carried), loadgen -d $WINDOW (default 10) after a 3 s settle, ramp $RATE conn/s.
# Stops after the first BROKEN step (rc 2: a client lost or short; rc 1 = intact but p99 late, ramp goes on). One RESULT json per step goes to $O/<runtime>-<N>.json, with load average before/after.
set -u
B=$(cd "$(dirname "$0")" && pwd); O=$B/out; mkdir -p $O
RT=$1; STEPS=$2; shift 2
SRV_CPUS=${SRV_CPUS:-0,1}; GEN_CPU=${GEN_CPU:-3}; WINDOW=${WINDOW:-10}; RATE=${RATE:-2000}; PORT=${PORT:-27080}   # not 18080: another lane's server was found there on 2026-12-11 and a ramp measured the wrong server
cc -O2 -Wall -o $O/loadgen $B/loadgen.c || exit 1
# Limits, the right way: the soft RLIMIT_NOFILE may be raised by the user up to the hard limit (here 524288,
# and fs.nr_open caps that); no root needed. Both server and generator inherit it. Ports: sources are spread over
# 127.1.0.x so the ephemeral range (32768-60999, ~28k) is per source address, never the limit.
ulimit -n $(ulimit -Hn)
if [ $# -gt 0 ]; then CMD=("$@"); elif [ "$RT" = bun ]; then CMD=($HOME/.bun/bin/bun $B/server.js); else CMD=(node $B/server.js); fi
echo "runtime=$RT cmd=${CMD[*]} nofile=$(ulimit -n) srv_cpus=$SRV_CPUS gen_cpu=$GEN_CPU window=${WINDOW}s rate=$RATE/s"
for N in $STEPS; do
  L0=$(cut -d' ' -f1 /proc/loadavg)
  PORT=$PORT taskset -c $SRV_CPUS "${CMD[@]}" 2>$O/$RT-server.err & S=$!
  sleep 1
  if ! kill -0 $S 2>/dev/null || ! ss -ltn "sport = :$PORT" | grep -q LISTEN || [ "$(ss -ltnp "sport = :$PORT" | grep -c "pid=$S,")" != 1 ]; then echo "server $S is not the listener on :$PORT; refusing to measure"; cat $O/$RT-server.err | head -3; kill $S 2>/dev/null; exit 3; fi
  taskset -c $GEN_CPU $O/loadgen ${GEN_ARGS:-} -p $PORT -n $N -r $RATE -d $WINDOW -w 3 -P $S -c $GEN_CPU > $O/$RT-$N.out 2>$O/$RT-$N.err; rc=$?
  L1=$(cut -d' ' -f1 /proc/loadavg)
  RES=$(grep '^RESULT ' $O/$RT-$N.out | sed 's/^RESULT //')
  echo "${RES%\}},\"load_before\":$L0,\"load_after\":$L1,\"runtime\":\"$RT\"}" > $O/$RT-$N.json
  tail -3 $O/$RT-$N.err | sed "s/^/  [$N] /"; echo "  [$N] load $L0 -> $L1 rc=$rc"
  kill $S; wait $S 2>/dev/null; sleep 2
  [ $rc -ge 2 ] && { echo "BROKE at N=$N"; break; }
done
