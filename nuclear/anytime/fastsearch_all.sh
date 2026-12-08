#!/bin/sh
# usage: fastsearch_all.sh TAG MODE COUNTS SEEDS   (THREADS from M05CORE_THREADS)
here=$(dirname "$0")
mkdir -p $here/fastsearch_runs
exec ilk-python -u $here/fastsearch_run.py $here/fastsearch_runs/$1.jsonl --mode $2 --counts $3 --seeds $4
