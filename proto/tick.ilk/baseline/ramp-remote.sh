#!/bin/bash
# Ramp a tick server running on ANOTHER host (renegade) from this host (tosh), over the dedicated link.
# Usage (on tosh): ramp-remote.sh LABEL "N1 N2 ..." [SERVER_START_CMD_ON_REMOTE]
#   env: RHOST=10.42.0.184 (ssh target + generator target), RUSER=tom, PORTS=18080,...,18087 (the server listens on all; the
#        generator spreads clients over them: ~17000 connects per (source address, port) pair), SRC_ARGS="" or "-S 10.42.0.101,8"
#        (extra tosh source addresses, needs root on tosh: see .tasks/blocked-by-user/needs-attention-2026-12-11.md),
#        GEN_CPU=3, WINDOW=10, RATE=2000, SRV_PIN="" (e.g. "taskset -c 1,2,3" on the remote),
#        PROF=1: also run tickprof.py on the remote over the window (out/LABEL-N.prof)
# Default server: ~/node-v26.13.0-linux-arm64/bin/node ~/tickbase/server.js (files are copied there first).
# Per step: fresh server on the remote (ulimit -n 524288, the remote's hard limit: no root), clock offset measured before
# and after (clockoff.py), the generator's window on the server's clock, the server's CPU/RSS sampled remotely by procsample.py.
set -u
B=$(cd "$(dirname "$0")" && pwd); O=$B/out; mkdir -p $O
LABEL=$1; STEPS=$2; shift 2
RHOST=${RHOST:-10.42.0.184}; RUSER=${RUSER:-tom}; R=$RUSER@$RHOST; GEN_CPU=${GEN_CPU:-3}; WINDOW=${WINDOW:-10}; RATE=${RATE:-2000}
PORTS=${PORTS:-18080,18081,18082,18083,18084,18085,18086,18087}; SRC_ARGS=${SRC_ARGS:-}; SRV_PIN=${SRV_PIN:-}
SSH="ssh -o BatchMode=yes -o StrictHostKeyChecking=accept-new $R"
cc -O2 -Wall -o $O/loadgen $B/loadgen.c || exit 1
ulimit -n $(ulimit -Hn)
$SSH 'mkdir -p ~/tickbase' && scp -q $B/server.js $B/procsample.py $B/clockecho.py $B/tickprof.py $R:tickbase/ || exit 1
if [ $# -gt 0 ]; then RCMD="$*"; else RCMD="\$HOME/node-v26.13.0-linux-arm64/bin/node \$HOME/tickbase/server.js"; fi
$SSH "pkill -f '[c]lockecho.py'"; $SSH 'setsid nohup python3 ~/tickbase/clockecho.py >/dev/null 2>&1 < /dev/null & sleep 0.5; echo remote: $(uname -r) governor=$(cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor) load=$(cut -d" " -f1-3 /proc/loadavg)'
echo "label=$LABEL remote=$R cmd=$RCMD ports=$PORTS gen_cpu=$GEN_CPU window=${WINDOW}s rate=$RATE/s src_args='$SRC_ARGS' gen nofile=$(ulimit -n)"
for N in $STEPS; do
  L0=$(cut -d' ' -f1 /proc/loadavg); RL0=$($SSH 'cut -d" " -f1 /proc/loadavg')
  OFF0=$(python3 $B/clockoff.py $RHOST); OFFV=$(echo $OFF0 | cut -d' ' -f2); [ -n "$OFFV" ] || { echo 'clock offset failed'; exit 1; }
  SPID=$($SSH "ulimit -n 524288; cd ~/tickbase; PORTS=$PORTS setsid $SRV_PIN nohup $RCMD >server.err 2>&1 < /dev/null & echo \$!"); sleep 2
  $SSH "python3 ~/tickbase/procsample.py $SPID" > $O/$LABEL-$N.samples 2>/dev/null & SAMP=$!
  if [ -n "${PROF:-}" ]; then   # tickprof.py over the window: user/sys of the server, softirq, cpu frequency, sockstat
    ( sleep $(python3 -c "print($N / $RATE + 3.7)"); $SSH "python3 ~/tickbase/tickprof.py $SPID $((WINDOW - 1))" > $O/$LABEL-$N.prof 2>&1 ) & PROFP=$!
  fi
  LINKIF=$(ip -o addr | awk -v h="${RHOST%.*}." 'index($4, h) == 1 {print $2; exit}')
  $SSH "grep -E '^(Slab|SUnreclaim|MemAvailable):' /proc/meminfo" > $O/$LABEL-$N.mem0   # the kernel's memory before the clients
  TX0=$(cat /sys/class/net/$LINKIF/statistics/tx_packets); RX0=$($SSH 'cat /sys/class/net/end0/statistics/rx_packets')
  taskset -c $GEN_CPU $O/loadgen ${GEN_ARGS:-} -H $RHOST -p $PORTS $SRC_ARGS -O $OFFV -n $N -r $RATE -d $WINDOW -w 3 -c $GEN_CPU > $O/$LABEL-$N.out 2>$O/$LABEL-$N.err; rc=$?
  [ -n "${PROF:-}" ] && wait $PROFP
  sleep 1; kill $SAMP 2>/dev/null; wait $SAMP 2>/dev/null
  # packets this host sent on the link that the server's NIC never counted as received (its driver reports no drop)
  TX1=$(cat /sys/class/net/$LINKIF/statistics/tx_packets); RX1=$($SSH 'cat /sys/class/net/end0/statistics/rx_packets')
  echo "{\"link_sent\": $((TX1 - TX0)), \"server_received\": $((RX1 - RX0)), \"lost_inbound\": $((TX1 - TX0 - RX1 + RX0))}" > $O/$LABEL-$N.link
  OFF1=$(python3 $B/clockoff.py $RHOST)
  L1=$(cut -d' ' -f1 /proc/loadavg); RL1=$($SSH 'cut -d" " -f1 /proc/loadavg')
  grep '^RESULT ' $O/$LABEL-$N.out | sed 's/^RESULT //' > $O/$LABEL-$N.raw
  python3 $B/sumjson.py $O/$LABEL-$N.raw $O/$LABEL-$N.samples $L0 $L1 $LABEL "remote_load_before=$RL0" "remote_load_after=$RL1" "clock_before=$OFF0" "clock_after=$OFF1" > $O/$LABEL-$N.json
  python3 - $O/$LABEL-$N.json <<'PY'
import json,sys; d=json.load(open(sys.argv[1]))
print("  [%d] streaming %d failed %d short %d | late ms p50 %.1f p99 %.1f max %.1f | srv cpu %.1f%% rss %d kB (idle %d) | gen cpu %.1f%% | %s | loads tosh %s->%s remote %s->%s | clock %s -> %s" % (d['n'],d['streaming'],d['failed'],d['short_clients'],d['late_p50_ms'],d['late_p99_ms'],d['late_max_ms'],d.get('srv_cpu_pct',-1),d.get('srv_rss_kb',0),d.get('srv_rss_idle_kb',0),d['gen_cpu_pct'],'HELD' if d['held'] else 'INTACT-BUT-LATE' if d['intact'] else 'BROKEN',d['load_before'],d['load_after'],d['remote_load_before'],d['remote_load_after'],d['clock_before'],d['clock_after']))
PY
  $SSH "kill $SPID" 2>/dev/null; sleep 3
  [ $rc -ge 2 ] && { echo "BROKE at N=$N"; break; }
done
$SSH "pkill -f '[c]lockecho.py'"
