#!/bin/bash
# The tuned rerun (task-tick-renegade): after `sudo ./tune-renegade.sh apply` on renegade, from the lane root on tosh:
#   proto/tick.ilk/baseline/retick-tuned.sh
# Same generator, same steps, same binaries as the untuned table; labels end in -tuned. Node too.
set -u
B=proto/tick.ilk/baseline
ssh renegade.local 'cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor /sys/class/net/end0/tx_queue_len' | tr '\n' ' ' | grep -q "performance 10000" \
  || { echo "renegade is not tuned (run tune-renegade.sh apply there first)"; exit 1; }
python3 proto/tick.ilk/bench/variants.py v0 ${VARIANTS:-k2pin k3pin k4} >/dev/null
for v in v0 ${VARIANTS:-k2pin k3pin k4}; do scp -q proto/tick.ilk/bench/out/tick-$v renegade.local:tick/; done
for v in v0 ${VARIANTS:-k2pin k3pin k4}; do
  for N in ${STEPS:-2000 10000 20000 40000 60000 65000}; do
    PROF=1 PORTS=8080,8081,8082,8083,8084,8085,8086,8087 $B/ramp-remote.sh $v-tuned "$N" "\$HOME/tick/tick-$v"
  done
done
for N in ${NODE_STEPS:-1000 5000 10000 20000}; do PROF=1 $B/ramp-remote.sh node-arm64-p2-tuned "$N"; done
