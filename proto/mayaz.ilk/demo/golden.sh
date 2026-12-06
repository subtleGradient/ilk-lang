#!/bin/sh
# demo: every golden item through the primitive: latency, and |Δlogit| against onnxruntime. ARG: an engine (default cpu; bin/mayaz lists them)
[ -n "${MAYAZ_BIN:-}" ] || exec "$(dirname "$0")/../bin/mayaz" golden "$@"
engine=${1:-cpu}
case " $MAYAZ_ENGINES " in
  *" $engine "*) ;;
  *) echo "golden: no usable $engine engine on this machine (usable here: $MAYAZ_ENGINES)" >&2; exit 2 ;;
esac
exec "$MAYAZ_BIN/bench" latency "$engine"
