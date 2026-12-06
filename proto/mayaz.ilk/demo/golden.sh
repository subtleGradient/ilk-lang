#!/bin/sh
# demo: every golden item through the primitive: latency, and |Δlogit| against onnxruntime. ARG: cpu (default), gpu, auto, npu
[ -n "${MAYAZ_BIN:-}" ] || exec "$(dirname "$0")/../bin/mayaz" golden "$@"
engine=${1:-cpu}
case "$engine" in
  cpu) ;;
  gpu | auto)
    [ -n "$MAYAZ_GPU" ] || { echo "golden: no usable GPU tier on this machine, so no $engine engine (try: golden cpu)" >&2; exit 2; } ;;
  npu)
    [ -n "$MAYAZ_NPU" ] || { echo "golden: no usable NPU tier on this machine, so no npu engine (try: golden cpu)" >&2; exit 2; } ;;
  *) echo "golden: engine is cpu, gpu, auto or npu" >&2; exit 2 ;;
esac
exec "$MAYAZ_BIN/bench" latency "$engine"
