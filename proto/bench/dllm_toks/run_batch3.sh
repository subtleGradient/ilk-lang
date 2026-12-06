#!/bin/sh
# One gold slot, batch 3: single-thread CPU-time A/B (robust to a neighbour's CPU load) of the exact trims and the
# dual-cache steps.  Run from proto/:  tools/gold-slot sh bench/dllm_toks/run_batch3.sh SCRATCH
S=$1; PY=".venv-ref/bin/python -I"
echo "== $(date) $(uptime)"
DLLM_THREADS=1 taskset -c 4-7 $PY bench/dllm_toks/ab.py $S/libexp.so 291 163 --rounds 9 --cpu
echo "== $(date) $(uptime)"
