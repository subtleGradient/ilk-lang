#!/usr/bin/env bash
# status.sh: the loop's short status (< 40 lines), read on tosh. Costs one ssh.
ssh tom@tosh 'cd ~/amtflow-loop/current && AMTFLOW_LOOP_CONFIG=proto/amtflow/loop/campaign.json python3 proto/amtflow/loop/loop.py status'
