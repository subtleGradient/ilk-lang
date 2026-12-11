#!/bin/sh
# record: everything this task voided on cake, in one job: the six bounded runs, the full checks (the drivers' golden runs
# included), then `bounded` again on each of the six records.
#   tools/ilk-remote --detach cake -- sh proto/notes/softmax-sum/record.sh WEIGHTS     (WEIGHTS: dllm's packed weights.f32)
export DLLM_WEIGHTS=$1
for c in expneg gelu softmax; do ilk-python proto/common.ilk/laws/${c}_bounded.py || echo "BOUNDED RUN FAILED: $c"; done
for c in ln rope geglu; do ilk-python proto/mayaz.ilk/laws/${c}_bounded.py || echo "BOUNDED RUN FAILED: $c"; done
for p in common mayaz dllm; do ilk check proto/$p.ilk || echo "CHECK FAILED: $p"; done
ilk-python ilk/bounded/float_cell.py record proto/common.ilk expneg gelu softmax || echo "RECORD FAILED: common"
ilk-python ilk/bounded/float_cell.py record proto/mayaz.ilk ln rope geglu || echo "RECORD FAILED: mayaz"
