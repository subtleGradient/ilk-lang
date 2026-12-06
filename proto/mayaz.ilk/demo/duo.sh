#!/bin/sh
# demo: the CPU and the GPU deciding at the same time, on separate handles. ARGS: [SECONDS=10] [ITEM=synthetic/020]
[ -n "${MAYAZ_BIN:-}" ] || exec "$(dirname "$0")/../bin/mayaz" duo "$@"
[ -n "$MAYAZ_GPU" ] || { echo "duo: no usable GPU tier on this machine" >&2; exit 2; }
exec "$MAYAZ_BIN/bench" duo "${1:-10}" "${2:-synthetic/020}"
