#!/usr/bin/env bash
# conform against the AArch64 `tick` ELF on this host: the binary as built (ports 8080-8087, N = 65536), then the same
# listing with the cap set to 100 (one line changed, built into a temp dir by `ilk elf`) for the cap check. The two run
# one after the other, since both listen on 8080-8087.
#   proto/tick.ilk/ref/conform_tick.sh [ELF] [conform args...]     from the repository root
# env: RUN   a prefix for the binary: `qemu-aarch64-static` on an x86-64 host, empty on AArch64
#      NETNS 1: run everything inside `unshare -rn` (a private loopback: no other lane's port can answer)
#      OUT   where the JSON reports go (default proto/tick.ilk/ref/results/tick-<host>-<arch>)
set -u
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../.." && pwd)
elf=${1:-$root/proto/tick.ilk/bin/linux-aarch64/tick}; shift || true
if [ "${NETNS:-0}" = 1 ] && [ -z "${IN_NETNS:-}" ]; then
  exec env IN_NETNS=1 unshare -rn bash -c 'ip link set lo up && exec "$0" "$@"' "$0" "$elf" "$@"
fi
out=${OUT:-$here/results/tick-$(hostname -s)-$(uname -m)${RUN:+-$(basename "${RUN%% *}")}}
mkdir -p "$out"
ulimit -n "$(ulimit -Hn)"
srv=; tmp=$(mktemp -d); trap 'kill $srv 2>/dev/null; rm -rf "$tmp"' EXIT
lst=$root/proto/tick.ilk/demo/tick.linux.ilk.a64.htm
grep -cE '^mov x17, #[0-9x]+$' "$lst" | grep -qx 1 || { echo "conform_tick: the cap line is not unique"; exit 2; }
mkdir "$tmp/demo" && ln -s "$root/proto/tick.ilk/impl" "$tmp/impl"     # the cells' src paths are relative
sed -E 's/^mov x17, #[0-9x]+$/mov x17, #100/' "$lst" > "$tmp/demo/tick.linux.ilk.a64.htm"
python3 "$root/ilk/ilk.py" fmt "$tmp/demo/tick.linux.ilk.a64.htm" >/dev/null &&     # the prologue names the viewer by path
python3 "$root/ilk/ilk.py" elf "$tmp/demo/tick.linux.ilk.a64.htm" "$tmp/tick-cap100" >/dev/null || { echo "conform_tick: cap build failed"; exit 2; }

${RUN:-} "$elf" > "$out/server.log" 2>&1 & srv=$!
sleep 1.5
python3 -I "$here/conform.py" 127.0.0.1:8080 --nports 8 --json "$out/conform.json" "$@"; rc=$?
kill $srv; wait $srv 2>/dev/null
sleep 1
${RUN:-} "$tmp/tick-cap100" > "$out/server-cap.log" 2>&1 & srv=$!
sleep 1.5
python3 -I "$here/conform.py" 127.0.0.1:8080 --nports 8 --only cap --cap 100 --json "$out/conform-cap.json"; rc2=$?
kill $srv; wait $srv 2>/dev/null
echo "conform_tick: $elf (${RUN:-native}) main rc=$rc, cap rc=$rc2"
exit $((rc | rc2))
