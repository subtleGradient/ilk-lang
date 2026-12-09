#!/usr/bin/env bash
# The AArch64 model's tests. Run on a dev host (Lean is on tosh):  tools/ilk-remote tosh -- ilk/lean/test/run.sh
#   1. build the library, the generated cell term and test/A64Bias.lean (natively), and run it
#   2. type-check the bias law's machine-level statement against the model (hook_check.py)
# `run.sh table` prints the decoder's table instead (kept in encodings.txt).
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$HOME/.elan/bin:$PATH"
lake build a64bias
.lake/build/bin/a64bias "$@"
if [ $# -eq 0 ]; then
  (cd .. && lake build)
  python3 hook_check.py
fi
