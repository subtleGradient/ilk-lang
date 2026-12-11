#!/usr/bin/env bash
# loopd.sh HOST: keep HOST's driver alive. Started detached by `loop.py start HOST` (setsid nohup, pid file in
# DATA/loop/loopd-HOST.pid); it survives the agent session and ssh ending (not a reboot: see README.md).
# The driver exits 0 when it is done (STOP, deadline, test idle); any other exit is restarted after 30 s, at most
# 20 times an hour. On cake it holds `caffeinate -ims` for as long as it lives (a process, no setting changed).
set -u
HOST=$1
cd "$(dirname "$0")/../../.."
CFG=${AMTFLOW_LOOP_CONFIG:-proto/amtflow/loop/campaign.json}
PY=$(python3 proto/amtflow/loop/loop.py python "$HOST")
if [ "$(uname)" = Darwin ] && command -v caffeinate >/dev/null; then
  caffeinate -ims -w $$ &
fi
restarts=()
while :; do
  echo "$(date '+%F %T') loopd: starting driver $HOST ($PY)"
  "$PY" -u proto/amtflow/loop/loop.py driver "$HOST"
  rc=$?
  echo "$(date '+%F %T') loopd: driver exited $rc"
  [ "$rc" = 0 ] && break
  now=$(date +%s); keep=()
  for t in "${restarts[@]:-}"; do [ -n "$t" ] && [ $((now - t)) -lt 3600 ] && keep+=("$t"); done
  restarts=("${keep[@]:-}" "$now")
  if [ "${#restarts[@]}" -gt 20 ]; then echo "loopd: 20 restarts in an hour; giving up"; exit 1; fi
  sleep "${AMTFLOW_LOOP_RESTART_S:-30}"
done
