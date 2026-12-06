#!/bin/sh
# One gold slot, batch 4: the clean-window measurements (stage profile; 256-token chat-dfs exact vs dual cache).
# Run from proto/:  tools/gold-slot sh bench/dllm_toks/run_batch4.sh SCRATCH
S=$1; PY=".venv-ref/bin/python -I"; export DLLM_THREADS=4
echo "== $(date) $(uptime)"
$PY bench/dllm_toks/stages.py $S/libstaged.so 291 4,1 5
$PY bench/dllm_toks/gen_proto.py $S/libexp.so exact chat-dfs --new 256
$PY bench/dllm_toks/gen_proto.py $S/libexp.so cache chat-dfs --new 256
$PY bench/dllm_toks/gen_proto.py $S/libexp.so cache chat-dfs --new 256 --refresh 8
echo "== $(date) $(uptime)"
