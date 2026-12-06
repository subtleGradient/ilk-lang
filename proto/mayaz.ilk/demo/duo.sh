#!/bin/sh
# demo: the CPU and the GPU deciding at the same time, on separate handles. ARGS: [SECONDS=10] [ITEM=synthetic/020]
[ -n "${MAYAZ_BIN:-}" ] || exec "$(dirname "$0")/../bin/mayaz" duo "$@"
case " $MAYAZ_DEVICES " in
  *" agx "*) ;;
  *) echo "duo: no Apple GPU on this machine" >&2; exit 2 ;;
esac
exec "$MAYAZ_BIN/bench" duo "${1:-10}" "${2:-synthetic/020}"
