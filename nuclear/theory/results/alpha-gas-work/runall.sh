#!/bin/bash
PY=~/ilk-lanes/.venv-ref/bin/python
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2
date -u +%FT%TZ > runall.start
for n in 3 4 5 6 7; do
  nice -n 5 $PY -B alpha_gas.py --vbo vbo_dense.json --out main_text_n$n.json --conv text --nmin $n --nmax $n --kmax 0,3,6,10 > main_text_n$n.log 2>&1 &
done
wait
for n in 3 4 5 6 7; do
  nice -n 5 $PY -B alpha_gas.py --vbo vbo_dense.json --out sec_rm105_n$n.json --conv text --rm 10.5 --nmin $n --nmax $n --kmax 6 > sec_rm105_n$n.log 2>&1 &
done
wait
for n in 3 4 5 6 7; do
  nice -n 5 $PY -B alpha_gas.py --vbo vbo_dense.json --out sec_ng15_n$n.json --conv ng15 --nmin $n --nmax $n --kmax 6 > sec_ng15_n$n.log 2>&1 &
done
for n in 3 7; do
  nice -n 5 $PY -B alpha_gas.py --vbo vbo_dense.json --out sec_h10_n$n.json --conv text --h 0.10 --nmin $n --nmax $n --kmax 6 > sec_h10_n$n.log 2>&1 &
done
wait
date -u +%FT%TZ > runall.done
