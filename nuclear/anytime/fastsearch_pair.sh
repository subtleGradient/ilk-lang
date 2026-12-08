#!/bin/sh
# Paired timing under one load: the frozen v2 start, then ours, for each COUNT:SEED. usage: fastsearch_pair.sh TAG MODE C:S...
here=$(dirname "$0"); tag=$1; mode=$2; shift 2
mkdir -p $here/fastsearch_runs
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
machines=$here/../theory/machines
for cs in "$@"; do
  c=${cs%:*}; s=${cs#*:}
  ilk-python -u $here/fastsearch_run.py $here/fastsearch_runs/$tag-$mode-$c-$s.jsonl --mode $mode --counts $c --seeds $s
  uptime
  receipt=cake; [ "$(uname)" = Linux ] && receipt=tosh
  ilk-python -u $machines/alpha_shape_gen.py search $here/fastsearch_runs/$tag-v2-$c-$s.jsonl --counts $c --method v2 --first-restart $s --restarts 1 --fast-receipt $machines/../results/alpha-shape-gen-fast-$receipt-refactor.json
  echo done $c $s
  uptime
done
