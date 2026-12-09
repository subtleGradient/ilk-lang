#!/usr/bin/env bash
# The AArch64 model's tests. Run on a dev host (Lean is on tosh):  tools/ilk-remote tosh -- ilk/lean/test/run.sh
#   1. build the library, the generated cell term and test/A64Bias.lean (natively), and run it
#   2. test/A64Kernel.lean: closed facts about the cell by `rfl` in the kernel, on the allowed axioms only
#   3. type-check the bias law's machine-level statement against the model (hook_check.py)
# `run.sh table` prints the decoder's table instead (kept in encodings.txt).
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$HOME/.elan/bin:$PATH"
lake build a64bias
.lake/build/bin/a64bias "$@"
[ $# -eq 0 ] || exit 0
cd ..
lake build IlkLean IlkLean.A64.Cell.MayazBiasAarch64
out=$(lake env lean test/A64Kernel.lean)
if [ -z "$out" ] || echo "$out" | grep -qv "depends on axioms: \[propext, Quot.sound\]$"; then
  echo "$out"
  echo "FAIL test/A64Kernel.lean: an error, or an axiom beyond propext and Quot.sound"
  exit 1
fi
echo "PASS kernel: $(echo "$out" | wc -l) closed rfl facts and definitions, axioms propext and Quot.sound only (no law is proved)"
python3 test/hook_check.py
