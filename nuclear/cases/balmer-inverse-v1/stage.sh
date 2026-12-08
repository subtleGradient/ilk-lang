#!/usr/bin/env bash
# Host operator only. Never run in lieu of a missing freeze or failed preflight.
set -euo pipefail
[[ $(hostname -s) == tosh && $(uname -m) == x86_64 ]]
D=nuclear/cases/balmer-inverse-v1
if [[ ${1:-} == pin-runtime && $# == 1 ]]; then
    set -C
    /usr/bin/python3 -IB "$D/runtime.py" > "$D/runtime.pin.json"
    exit
fi
[[ $# == 4 && $1 =~ ^[0-9a-f]{40}$ && $2 =~ ^[0-9a-f]{64}$ &&
   $3 =~ ^[0-9a-f]{64}$ && ( $4 == tosh || $4 == replay ) ]]
F=$1 pin=$2 runtime_pin=$3 run=$4
src="$PWD/$D"
mkdir -p "$src/results/v1a"
set -C
exec 3>"$src/results/v1a/$run.json"
set +C
stage=$(mktemp -d /tmp/balmer-stage.XXXXXXXX)
finish() {
    rc=$?
    trap - EXIT
    if [[ -s "$stage/report" ]] && /usr/bin/python3 -Im json.tool "$stage/report" >/dev/null; then
        cat "$stage/report" >&3
    else
        /usr/bin/python3 -I -c '
import sys,json,pathlib,base64
s=pathlib.Path(sys.argv[1])
def raw(name):
    p=s/name
    return base64.b64encode(p.read_bytes()).decode() if p.exists() else None
print(json.dumps(dict(ok=False,F=sys.argv[2],invocation=sys.argv[3],bootstrap_exit=int(sys.argv[4]),
                      manifest_sha256=sys.argv[5],runtime_pin_sha256=sys.argv[6],
                      stdout_b64=raw("report"),stderr_b64=raw("diagnostics"))))
' "$stage" "$F" "$run" "$rc" "$pin" "$runtime_pin" >&3
    fi
    rm -rf -- "$stage"
    exit "$rc"
}
trap finish EXIT
exec 2>"$stage/diagnostics"
cd "$stage"
cp "$src/SHA256SUMS" "$src/runtime.pin.json" .
echo "$pin  SHA256SUMS" | sha256sum -c --status -
echo "$runtime_pin  runtime.pin.json" | sha256sum -c --status -
while read -r digest name; do
    [[ $digest =~ ^[0-9a-f]{64}$ && $name =~ ^(reference/)?[a-zA-Z0-9_.-]+$ ]]
    mkdir -p "$(dirname "$name")"
    cp -- "$src/$name" "$name"
done < SHA256SUMS
sha256sum -c SHA256SUMS >&2
cpu=$(/usr/bin/python3 -Ic 'import os; print(min(os.sched_getaffinity(0)))')
taskset -c "$cpu" /usr/bin/python3 -IB controller.py "$F" "$pin" "$run" "$src" > report 3>&-
