#!/bin/bash
# pre-prereg smoke: n = 3 only, K <= 0, code paths for variants c and e
cd "$(dirname "$0")"
M=../../machines/alpha_gas_3b.py
bash run.sh -B $M run --variant c --nmin 3 --nmax 3 --kmax 0 --out smoke_c.json
bash run.sh -B $M run --variant e --a3 3.0 --fit fit.json --nmin 3 --nmax 3 --kmax 0 --out smoke_e.json
