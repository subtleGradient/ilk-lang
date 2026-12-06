#!/bin/sh
# demo: every golden item on the CPU and on the GPU side by side, and which one decide_auto picks
[ -n "${MAYAZ_BIN:-}" ] || exec "$(dirname "$0")/../bin/mayaz" engines "$@"
for e in gpu auto; do
  case " $MAYAZ_ENGINES " in
    *" $e "*) ;;
    *) echo "engines: needs the gpu and auto engines; usable here: $MAYAZ_ENGINES (try: golden cpu)" >&2; exit 2 ;;
  esac
done
exec "$MAYAZ_BIN/bench" engines
