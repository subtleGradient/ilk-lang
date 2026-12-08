#!/bin/sh
# usage: diffseed_batch.sh THREADS RECEIPT JOB...   JOB = propose:N | search:N:I | screen:N | ssearch:N:I
# Runs sequentially; outputs under nuclear/anytime/diffseed_runs/.
T=$1; R=$2; shift 2
D=nuclear/anytime/diffseed_runs
# Shared worktree may carry another worker's uncommitted m05core edits; use the committed,
# qualified kernel in this lane (the fingerprint check in alpha_shape_gen_fast enforces it).
[ -f $D/.m05core-HEAD.tar ] && tar xf $D/.m05core-HEAD.tar  # make with: git archive -o $D/.m05core-HEAD.tar HEAD proto/m05core.ilk
for job in "$@"; do
  set -- $(echo "$job" | tr ':' ' ')
  case $1 in
    propose) [ -f $D/propose-$2.json ] || sh nuclear/anytime/fastsearch_env.sh $T nuclear/anytime/diffseed.py propose --holdout $2 --fast-receipt $R $D/propose-$2.json ;;
    search) [ -f $D/search-$2-$3.fine.json ] || { rm -f $D/search-$2-$3.jsonl; sh nuclear/anytime/fastsearch_env.sh $T nuclear/anytime/diffseed.py search $D/propose-$2.json --index $3 --fast-receipt $R $D/search-$2-$3.jsonl > $D/search-$2-$3.log 2>&1; } ;;
    screen) [ -f $D/screen-$2.json ] || sh nuclear/anytime/fastsearch_env.sh $T nuclear/anytime/diffseed.py screen --holdout $2 --fast-receipt $R $D/screen-$2.json ;;
    ssearch) [ -f $D/ssearch-$2-$3.fine.json ] || { rm -f $D/ssearch-$2-$3.jsonl; sh nuclear/anytime/fastsearch_env.sh $T nuclear/anytime/diffseed.py search $D/screen-$2.json --index $3 --fast-receipt $R $D/ssearch-$2-$3.jsonl > $D/ssearch-$2-$3.log 2>&1; } ;;
  esac
done
