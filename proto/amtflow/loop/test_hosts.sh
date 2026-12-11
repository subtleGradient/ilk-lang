#!/usr/bin/env bash
# The loop's stub tests on tosh and cake, run from gold (gold only dispatches over ssh). ~3-5 minutes.
#   proto/amtflow/loop/test_hosts.sh [--no-deploy]
# 1. race: drivers tosh, tosh2 (both on tosh) and cake claim from one queue; one run crashes and resumes, one aborts,
#    one blows up once, tosh's driver is killed -9 mid-run and restarted by loopd.sh, cake ships streams to tosh.
# 2. disk full (simulated): tosh's driver claims nothing and raises an ALERT.
set -euo pipefail
cd "$(dirname "$0")/../../.."
CFGR=proto/amtflow/loop/campaign.test.json
LANE=amtflow-loop
TPY='~/ilk-lanes/amtflow-env/.venv/bin/python'
ENVS="AMTFLOW_LOOP_CONFIG=$CFGR AMTFLOW_LOOP_EXIT_WHEN_IDLE=1 AMTFLOW_LOOP_IDLE_S=25 AMTFLOW_LOOP_RESTART_S=5 AMTFLOW_LOOP_NEW_DEADLINE=1"
if [ "${1:-}" != "--no-deploy" ]; then
  tools/ilk-remote tosh --no-merge --lane $LANE -- true >/dev/null
  tools/ilk-remote cake --no-merge --lane $LANE -- true >/dev/null
fi
T="cd ~/ilk-lanes/$LANE &&"
ssh tosh "rm -rf ~/amtflow-data-test"; ssh lila@cake "rm -rf ~/amtflow-data-test"
ssh tosh "$T $TPY proto/amtflow/loop/test_queue.py /tmp/amtflow-test-queue.json >/dev/null && AMTFLOW_LOOP_CONFIG=$CFGR $TPY proto/amtflow/loop/loop.py plan --test-queue /tmp/amtflow-test-queue.json"
ssh tosh "$T $ENVS $TPY proto/amtflow/loop/loop.py start tosh && $ENVS $TPY proto/amtflow/loop/loop.py start tosh2"
ssh lila@cake "$T $ENVS python3 proto/amtflow/loop/loop.py start cake"
# kill -9 the tosh driver (tosh or tosh2) that runs the slow run, mid-run; loopd.sh restarts it
killed=
for i in $(seq 150); do
  for d in tosh tosh2; do
    st=$(ssh tosh "cat ~/amtflow-data-test/loop/heartbeat-$d.json 2>/dev/null" | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d.get("state"), d.get("pid"), d.get("run"))' 2>/dev/null || true)
    set -- $st
    if [ "${1:-}" = running ] && [[ "${3:-}" == *N192.s1 ]]; then ssh tosh "kill -9 $2" && echo "killed $d driver pid $2 during $3"; killed=1; break; fi
  done
  [ -n "$killed" ] && break
  sleep 1
done
# wait for all three wrappers to exit
for i in $(seq 300); do
  alive=0
  for h in tosh tosh2; do ssh tosh "kill -0 \$(cat ~/amtflow-data-test/loop/loopd-$h.pid) 2>/dev/null" && alive=1; done
  ssh lila@cake "kill -0 \$(cat ~/amtflow-data-test/loop/loopd-cake.pid) 2>/dev/null" && alive=1
  [ $alive = 0 ] && break
  sleep 3
done
ssh tosh "$T AMTFLOW_LOOP_CONFIG=$CFGR $TPY proto/amtflow/loop/loop.py cycle >/dev/null; AMTFLOW_LOOP_CONFIG=$CFGR $TPY proto/amtflow/loop/loop.py status | wc -l | sed 's/^/status lines: /'; AMTFLOW_LOOP_CONFIG=$CFGR $TPY proto/amtflow/loop/loop.py status"
ssh lila@cake "ls ~/amtflow-data-test/work" | ssh tosh "cat > /tmp/amtflow-cake-work.txt"
r1=0; ssh tosh "$T AMTFLOW_LOOP_CONFIG=$CFGR $TPY proto/amtflow/loop/test_check.py race /tmp/amtflow-cake-work.txt" || r1=$?
# disk full (simulated), in its own data folder
CFGD=proto/amtflow/loop/campaign.test-disk.json
ssh tosh "rm -rf ~/amtflow-data-test-disk; $T AMTFLOW_LOOP_CONFIG=$CFGD $TPY proto/amtflow/loop/loop.py plan --test-queue /tmp/amtflow-test-queue.json >/dev/null"
ssh tosh "$T AMTFLOW_LOOP_CONFIG=$CFGD AMTFLOW_LOOP_EXIT_WHEN_IDLE=1 AMTFLOW_LOOP_DISK_USED_GB=399 timeout 120 $TPY proto/amtflow/loop/loop.py driver tosh | grep -m1 'no headroom'" || true
r2=0; ssh tosh "$T AMTFLOW_LOOP_CONFIG=$CFGD $TPY proto/amtflow/loop/test_check.py diskfull" || r2=$?
echo "race: rc $r1; disk full: rc $r2"
