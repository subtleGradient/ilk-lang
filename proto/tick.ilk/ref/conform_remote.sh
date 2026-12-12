#!/usr/bin/env bash
# conform against the AArch64 tick running natively on renegade, driven from this host (tosh) over the link (--remote:
# the clocks differ). Then the cap-100 build (one line changed, as conform_tick.sh makes it) for the cap check.
#   proto/tick.ilk/ref/conform_remote.sh [conform args...]      from the repository root on tosh
set -u
here=$(cd "$(dirname "$0")" && pwd); root=$(cd "$here/../../.." && pwd)
R=${RHOST:-renegade.local}; IP=${RIP:-10.42.0.184}; out=${OUT:-$here/results/tick-renegade-remote}; mkdir -p "$out"
tmp=$(mktemp -d); trap 'rm -rf "$tmp"; ssh $R "pkill -f tick-conform" 2>/dev/null' EXIT
mkdir "$tmp/demo" && ln -s "$root/proto/tick.ilk/impl" "$tmp/impl"
sed -E 's/^mov x17, #[0-9x]+$/mov x17, #100/' "$root/proto/tick.ilk/demo/tick.linux.ilk.a64.htm" > "$tmp/demo/tick.linux.ilk.a64.htm"
python3 "$root/ilk/ilk.py" fmt "$tmp/demo/tick.linux.ilk.a64.htm" >/dev/null && python3 "$root/ilk/ilk.py" elf "$tmp/demo/tick.linux.ilk.a64.htm" "$tmp/cap100" >/dev/null || exit 2
scp -q "$root/proto/tick.ilk/bin/linux-aarch64/tick" $R:tick/tick-conform && scp -q "$tmp/cap100" $R:tick/tick-conform-cap
ulimit -n "$(ulimit -Hn)"
ssh $R 'cd ~/tick; ulimit -n 524288; (setsid nohup ./tick-conform > /dev/null 2>&1 < /dev/null &)'; sleep 2
python3 -I "$here/conform.py" $IP:8080 --nports 8 --remote --json "$out/conform.json" "$@"; rc=$?
ssh $R "pkill -f 'tick-conform\$'"; sleep 1      # pkill -f: the kernel keeps 15 characters of a process name
ssh $R 'cd ~/tick; ulimit -n 524288; (setsid nohup ./tick-conform-cap > /dev/null 2>&1 < /dev/null &)'; sleep 2
python3 -I "$here/conform.py" $IP:8080 --nports 8 --remote --only cap --cap 100 --json "$out/conform-cap.json"; rc2=$?
ssh $R 'pkill -f tick-conform-cap'
echo "conform_remote: main rc=$rc, cap rc=$rc2"; exit $((rc | rc2))
