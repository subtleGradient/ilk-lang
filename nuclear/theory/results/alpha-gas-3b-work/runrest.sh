#!/bin/bash
# reduced remainder queue for the first host (slots counted with pgrep so orphaned jobs count)
cd "$(dirname "$0")"
M=../../machines/alpha_gas_3b.py
JOBS=${JOBS:-4}
{
  echo "run --variant e --a3 3.0 --fit fit.json --nmin 3 --nmax 3 --kmax 6,10 --out run_e3.0_n3.json"
  echo "run --variant c --nmin 5 --nmax 5 --kmax 6,10 --seed 8 --out mc8_c_n5.json"
  echo "run --variant c --nmin 4 --nmax 4 --kmax 6,10 --out run_c_n4.json"
  for v in c d; do echo "run --variant $v --nmin 3 --nmax 3 --kmax 6 --h 0.10 --out h10_${v}_n3.json"; done
  echo "run --variant e --a3 3.0 --fit fit.json --nmin 3 --nmax 3 --kmax 6 --h 0.10 --out h10_e3.0_n3.json"
  for a3 in 2.0 4.5; do echo "run --variant e --a3 $a3 --fit fit.json --nmin 3 --nmax 3 --kmax 6,10 --out run_e${a3}_n3.json"; done
  echo "run --variant e --a3 3.0 --fit fit.json --nmin 4 --nmax 4 --kmax 6,10 --out run_e3.0_n4.json"
  for v in c d; do echo "run --variant $v --nmin 7 --nmax 7 --kmax 6 --h 0.10 --out h10_${v}_n7.json"; done
  echo "run --variant c --nmin 7 --nmax 7 --kmax 6,10 --seed 8 --out mc8_c_n7.json"
  echo "run --variant c_x --nmin 4 --nmax 4 --kmax 6,10 --out run_c_x_n4.json"
} | {
  while read -r args; do
    out=$(echo "$args" | sed 's/.*--out \([^ ]*\).*/\1/')
    [ -s "$out" ] && continue
    while [ "$(pgrep -f 'alpha_gas_3b.py run' | wc -l)" -ge "$((JOBS * 2))" ]; do sleep 10; done
    ( nice -n 5 bash run.sh -B $M $args > "${out%.json}.log" 2>&1 ) &
    sleep 2
  done
  wait
}
date -u +%FT%TZ > runrest.done
