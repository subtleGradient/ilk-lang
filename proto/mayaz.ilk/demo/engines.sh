#!/bin/sh
# demo: every golden item on the CPU and on the GPU side by side, and which one decide_auto picks
[ -n "${MAYAZ_BIN:-}" ] || exec "$(dirname "$0")/../bin/mayaz" engines "$@"
case " $MAYAZ_DEVICES " in
  *" agx "*) ;;
  *) echo "engines: no Apple GPU on this machine; only the CPU engine is here (try: golden cpu)" >&2; exit 2 ;;
esac
exec "$MAYAZ_BIN/bench" engines
