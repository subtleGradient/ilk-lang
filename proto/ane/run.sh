#!/usr/bin/env bash
# One command: proto/ane/run.sh [proofmark.py args]
# Fetches the packaged compiler into repos/ane/ when no mil-hwxc is available
# (no root, nothing installed), then compiles fmarelu.mil and runs the proof mark
# on /dev/accel/accel0. Needs omarchy-ane (omarchy-ane-run) and a C compiler.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(cd "$HERE/../.." && pwd)
if [[ -z ${MILHWXC:-} ]] && ! command -v mil-hwxc >/dev/null &&
   [[ ! -x $ROOT/repos/ane/pkg/mil-hwx-compiler/usr/bin/mil-hwxc ]]; then
  "$HERE/fetch.sh"
fi
exec python3 "$HERE/proofmark.py" "$@"
