#!/bin/sh
# One gold slot: the prototype timings of task-dllm-max-tokens-per-second, batch 1. Run from proto/:
#   /tmp/claude-1000/gold-slot.sh sh bench/dllm_toks/run_batch1.sh SCRATCH
# SCRATCH holds libstaged.so / libcache.so from build.sh; DLLM_THREADS=4 (gold's fastest, see stages).
S=$1; PY=".venv-ref/bin/python -I"; export DLLM_THREADS=${DLLM_THREADS:-4}
echo "== $(date) $(uptime)"
echo "== self-check: cache refreshed every step must equal exact"
$PY bench/dllm_toks/gen_proto.py $S/libcache.so cache prose-short --refresh 1
echo "== baselines (exact, k=1)"
$PY bench/dllm_toks/gen_proto.py $S/libcache.so exact chat-dfs chat-math prose-short code-python
echo "== dual cache, refresh at block start only"
$PY bench/dllm_toks/gen_proto.py $S/libcache.so cache chat-dfs chat-math prose-short code-python
echo "== dual cache, refresh every 8 steps"
$PY bench/dllm_toks/gen_proto.py $S/libcache.so cache chat-dfs chat-math prose-short code-python --refresh 8
echo "== k=2 tokens per step (exact numerics, steps = new/2)"
$PY bench/dllm_toks/gen_proto.py $S/libcache.so exact chat-dfs chat-math prose-short code-python --k 2
echo "== k=2 with dual cache"
$PY bench/dllm_toks/gen_proto.py $S/libcache.so cache chat-dfs chat-math prose-short code-python --k 2
echo "== 256-token chat-dfs: exact vs cache"
$PY bench/dllm_toks/gen_proto.py $S/libcache.so exact chat-dfs --new 256
$PY bench/dllm_toks/gen_proto.py $S/libcache.so cache chat-dfs --new 256
echo "== full traces of the 8 golden generations"
$PY bench/dllm_toks/trace.py dllm.ilk/bin/linux-aarch64-apple-amx-neon/libdllm.so $S/traces.npz
echo "== $(date) $(uptime)"
