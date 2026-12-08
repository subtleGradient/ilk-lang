#!/bin/sh
# usage: fastsearch_gpu.sh KERNEL_THREADS TAG fastsearch_run.py-options...
here=$(dirname "$0")
export M05CORE_THREADS=$1 PYTHONDONTWRITEBYTECODE=1; tag=$2; shift 2
mkdir -p $here/fastsearch_runs
exec $here/gpu_proj_run.sh -u $here/fastsearch_run.py $here/fastsearch_runs/$tag.jsonl "$@"
