#!/usr/bin/env bash
# launch.sh: (re)start the loop on tosh and cake from gold. Idempotent: a host whose driver is alive is left alone.
# This is the one command that restarts the loop after a reboot, a crash or a deploy (after `loop.py stop`).
#   proto/amtflow/loop/launch.sh            start both; then proto/amtflow/loop/status.sh
#   proto/amtflow/loop/launch.sh --plan     also rewrite the queue from PLAN first (keeps claims, results, refinements)
set -euo pipefail
U=02617fb634d5f106eee3da2daedf8ab296c72378            # repos/asymmetric-tensor upstream (PREREG)
R='cd ~/amtflow-loop/current && export AMTFLOW_COMMIT=$(cat ~/amtflow-loop/commit) AMTFLOW_UPSTREAM='$U' AMTFLOW_LOOP_CONFIG=proto/amtflow/loop/campaign.json &&'
if [ "${1:-}" = --plan ]; then
  ssh tom@tosh "$R ~/ilk-lanes/amtflow-env/.venv/bin/python proto/amtflow/loop/loop.py plan"
fi
ssh tom@tosh "$R python3 proto/amtflow/loop/loop.py stop --clear >/dev/null; python3 proto/amtflow/loop/loop.py start tosh"
ssh tom@tosh "$R python3 proto/amtflow/loop/loop.py start tosh2" 2>&1 | tail -1
ssh lila@cake "$R python3 proto/amtflow/loop/loop.py start cake"
