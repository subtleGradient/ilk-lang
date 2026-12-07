#!/bin/bash
# second-host priority queue for the alpha-gas-3b batch (same jobs as runall.sh, verdict-critical first)
cd "$(dirname "$0")"
M=../../machines/alpha_gas_3b.py
JOBS=${JOBS:-4}
{
  for n in 5 6; do echo "run --variant e --a3 3.0 --fit fit.json --nmin $n --nmax $n --kmax 6,10 --out run_e3.0_n$n.json"; done
  for n in 5 6; do for v in c d b; do echo "run --variant $v --nmin $n --nmax $n --kmax 6,10 --out run_${v}_n$n.json"; done; done
  for n in 5 6; do for a3 in 2.0 4.5; do echo "run --variant e --a3 $a3 --fit fit.json --nmin $n --nmax $n --kmax 6,10 --out run_e${a3}_n$n.json"; done; done
  for n in 5 6; do for v in c_x c_lit a; do echo "run --variant $v --nmin $n --nmax $n --kmax 6,10 --out run_${v}_n$n.json"; done; done
  for n in 7; do for v in e3.0 d b c; do
    if [ "$v" = e3.0 ]; then echo "run --variant e --a3 3.0 --fit fit.json --nmin $n --nmax $n --kmax 6,10 --out run_e3.0_n$n.json"
    else echo "run --variant $v --nmin $n --nmax $n --kmax 6,10 --out run_${v}_n$n.json"; fi; done; done
} | {
  while read -r args; do
    out=$(echo "$args" | sed 's/.*--out \([^ ]*\).*/\1/')
    [ -s "$out" ] && continue
    while [ "$(jobs -rp | wc -l)" -ge "$JOBS" ]; do sleep 5; done
    ( nice -n 5 bash run.sh -B $M $args > "${out%.json}.log" 2>&1 ) &
    sleep 1
  done
  wait
}
date -u +%FT%TZ > runprio.done
