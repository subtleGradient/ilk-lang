#!/bin/bash
# Root tuning for renegade (task-tick-renegade). Run ON renegade by someone with sudo:  sudo ./tune-renegade.sh apply|undo|show
# Each line says why; `undo` restores the defaults seen 2026-12-11. Nothing here changes tick; the untuned numbers say so.
set -u
IRQ=$(awk '/end0/ {sub(":","",$1); print $1}' /proc/interrupts)    # the NIC's one interrupt (30 on 2026-12-11)
case "${1:-show}" in
apply)
  for c in /sys/devices/system/cpu/cpu[0-3]/cpufreq/scaling_governor; do echo performance > $c; done   # ondemand slowed light loads (47 us/client at 2000)
  ip link set end0 txqueuelen 10000                       # pfifo_fast holds 1000 packets; parallel senders overflowed it (qdisc drops -> TCP timeouts)
  echo e > /sys/class/net/end0/queues/rx-0/rps_cpus      # RPS: receive work (the clients' ACKs) on cpus 1-3 instead of all on cpu0
  echo 1 > /proc/irq/$IRQ/smp_affinity                    # keep the NIC interrupt itself on cpu0, the loops run elsewhere
  sysctl -w net.ipv4.tcp_mem='300000 400000 500000'       # ~2 GB for TCP of the 4 GB (default 366 MB for all sockets)
  sysctl -w net.core.somaxconn=65535 net.ipv4.tcp_max_syn_backlog=65535
  sysctl -w net.core.netdev_max_backlog=10000             # per-cpu input queue, 1000 by default
  ;;
undo)
  for c in /sys/devices/system/cpu/cpu[0-3]/cpufreq/scaling_governor; do echo ondemand > $c; done
  ip link set end0 txqueuelen 1000
  echo 0 > /sys/class/net/end0/queues/rx-0/rps_cpus
  echo f > /proc/irq/$IRQ/smp_affinity
  sysctl -w net.ipv4.tcp_mem='46848 62466 93696'
  sysctl -w net.core.somaxconn=4096 net.ipv4.tcp_max_syn_backlog=2048
  sysctl -w net.core.netdev_max_backlog=1000
  ;;
esac
echo "governor $(cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor) txqueuelen $(cat /sys/class/net/end0/tx_queue_len)" \
     "rps $(cat /sys/class/net/end0/queues/rx-0/rps_cpus) irq$IRQ $(cat /proc/irq/$IRQ/smp_affinity) tcp_mem $(cat /proc/sys/net/ipv4/tcp_mem)" \
     "somaxconn $(cat /proc/sys/net/core/somaxconn) netdev_max_backlog $(cat /proc/sys/net/core/netdev_max_backlog)"
