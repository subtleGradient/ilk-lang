#!/usr/bin/env bash
# conform_full.sh: the evidence run (tosh, through tools/ilk-remote --detach). Writes ref/results/*.json.
set -u
cd "$(dirname "$0")"
R=results
mkdir -p $R
rc=0
python3 conform.py --count 1000000 --jobs 3 --seed flight-1m --out $R/conform-node-1m.json || rc=1
python3 conform.py --count 100000 --jobs 3 --seed flight-edge --edge --out $R/conform-edge-100k.json || rc=1
python3 mutants.py --count 20000 --out $R/mutants.json || rc=1
(cd ../../.. && python3 proto/flight.ilk/ref/xcheck.py --arenas 5000 --numbers 50000 --out proto/flight.ilk/ref/results/xcheck.json) || rc=1
exit $rc
