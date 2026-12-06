#!/bin/sh
# demo: every golden item through the primitive: latency, and |Δlogit| against onnxruntime. ARG: cpu (default), agx, auto
[ -n "${MAYAZ_BIN:-}" ] || exec "$(dirname "$0")/../bin/mayaz" golden "$@"
engine=${1:-cpu}
case "$engine" in
  cpu) ;;
  agx | auto)
    case " $MAYAZ_DEVICES " in
      *" agx "*) ;;
      *) echo "golden: no Apple GPU on this machine, so no $engine engine (try: golden cpu)" >&2; exit 2 ;;
    esac ;;
  *) echo "golden: engine is cpu, agx or auto" >&2; exit 2 ;;
esac
exec "$MAYAZ_BIN/bench" latency "$engine"
