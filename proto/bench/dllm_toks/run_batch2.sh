#!/bin/sh
# One gold slot, batch 2 of task-dllm-max-tokens-per-second's prototypes: interleaved A/B step timing (exact trims,
# dual-cache steps), thread placement, the Horizon Constant measurement, dumped canvases for decoding.
# Run from proto/:  tools/gold-slot sh bench/dllm_toks/run_batch2.sh SCRATCH   (SCRATCH holds libexp.so, libstaged.so)
S=$1; PY=".venv-ref/bin/python -I"; export DLLM_THREADS=${DLLM_THREADS:-4}
echo "== $(date) $(uptime)"
echo "== A/B: exact trims and dual-cache steps, interleaved, 4 threads"
$PY bench/dllm_toks/ab.py $S/libexp.so 291 163 --rounds 9
echo "== A/B with the 4 threads pinned to the P-cores (taskset 4-7)"
taskset -c 4-7 $PY bench/dllm_toks/ab.py $S/libexp.so 291 --rounds 5
echo "== Horizon Constant: hidden-state drift and certifiable head skips"
$PY bench/dllm_toks/hz.py $S/libexp.so prose-short chat-math
echo "== dual cache (block refresh), dumping canvases for decoding"
$PY bench/dllm_toks/gen_proto.py $S/libexp.so cache chat-dfs chat-math
echo "== $(date) $(uptime)"
