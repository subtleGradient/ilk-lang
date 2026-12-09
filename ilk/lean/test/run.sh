#!/usr/bin/env bash
# The AArch64 model's tests: build the library, the generated cell term and test/A64Bias.lean, then run it.
# Run on a dev host (Lean is on tosh):  tools/ilk-remote tosh -- ilk/lean/test/run.sh
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$HOME/.elan/bin:$PATH"
lake build a64bias
.lake/build/bin/a64bias "$@"
