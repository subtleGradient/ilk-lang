#!/bin/bash
# task-tick-protocol-sync: the unchanged loadgen against the Python reference, server.js (node) and trivial_server, each for
# a short run, inside a private network namespace (`unshare -rn`: its own loopback, so no other lane's port can answer).
# Run from the lane root on tosh. Prints each RESULT line's verdict; exit 1 if any is not HELD.
set -u
B=proto/tick.ilk/baseline; O=$B/out; mkdir -p $O
cc -O2 -Wall -o $O/loadgen $B/loadgen.c && cc -O2 -Wall -o $O/trivial_server $B/trivial_server.c || exit 1
N=${N:-200}
exec unshare -rn bash -s "$B" "$O" "$N" <<'IN'
B=$1; O=$2; N=$3; rc=0
ip link set lo up
ulimit -n $(ulimit -Hn)
run() {   # LABEL PORTS CMD...
  local label=$1 ports=$2; shift 2
  "$@" > $O/sync-$label.server.log 2>&1 & local s=$!
  sleep 1.5
  $O/loadgen -p $ports -n $N -r 1000 -d 4 -w 2 -P $s > $O/sync-$label.out 2> $O/sync-$label.err; local r=$?
  kill $s; wait $s 2>/dev/null
  echo "$label: loadgen exit $r: $(grep '^RESULT' $O/sync-$label.out | cut -c1-400)"
  [ $r -eq 0 ] || rc=1
}
run ref 8080,8081,8082,8083,8084,8085,8086,8087 python3 proto/tick.ilk/ref/tick_ref.py
run node 18080,18081 env PORTS=18080,18081 node $B/server.js
run trivial 18090 $O/trivial_server 18090
exit $rc
IN
