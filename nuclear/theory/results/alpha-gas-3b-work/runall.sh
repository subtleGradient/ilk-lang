#!/bin/bash
# alpha-gas-3b batch (prereg: ../alpha-gas-3b-prereg.md). Run from anywhere; writes beside itself.
# JOBS concurrent jobs x 2 BLAS threads each.
cd "$(dirname "$0")"
M=../../machines/alpha_gas_3b.py
JOBS=${JOBS:-4}
date -u +%FT%TZ > runall.start
jobs_list() {
  for n in 3 4 5 6 7; do
    for v in a c c_lit c_x; do echo "run --variant $v --nmin $n --nmax $n --kmax 6,10 --out run_${v}_n$n.json"; done
    for a3 in 3.0 2.0 4.5; do echo "run --variant e --a3 $a3 --fit fit.json --nmin $n --nmax $n --kmax 6,10 --out run_e${a3}_n$n.json"; done
  done
  for n in 5 6 7; do
    for v in b d; do echo "run --variant $v --nmin $n --nmax $n --kmax 6,10 --out run_${v}_n$n.json"; done
  done
  for n in 3 7; do
    for v in c d; do echo "run --variant $v --nmin $n --nmax $n --kmax 6 --h 0.10 --out h10_${v}_n$n.json"; done
    echo "run --variant e --a3 3.0 --fit fit.json --nmin $n --nmax $n --kmax 6 --h 0.10 --out h10_e3.0_n$n.json"
  done
  for n in 5 7; do echo "run --variant c --nmin $n --nmax $n --kmax 6,10 --seed 8 --out mc8_c_n$n.json"; done
}
jobs_list | {
  while read -r args; do
    out=$(echo "$args" | sed 's/.*--out \([^ ]*\).*/\1/')
    [ -s "$out" ] && continue
    while [ "$(jobs -rp | wc -l)" -ge "$JOBS" ]; do sleep 5; done
    ( nice -n 5 bash run.sh -B $M $args > "${out%.json}.log" 2>&1 ) &
  done
  wait
}
date -u +%FT%TZ > runall.done
