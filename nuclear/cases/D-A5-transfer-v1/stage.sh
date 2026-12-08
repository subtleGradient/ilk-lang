#!/usr/bin/env bash
# On tosh via tools/ilk-remote: stage.sh FROZEN_COMMIT EXPECTED_SHA256SUMS_HASH.
# Only manifest-verified files go into the sandbox; .git and refs.toml stay out.
set -euo pipefail
rev=$1
pin=$2
[[ $rev =~ ^[0-9a-f]{40}$ && $pin =~ ^[0-9a-f]{64}$ && $(hostname -s) = tosh ]]
rel=nuclear/cases/D-A5-transfer-v1
members=(SHA256SUMS ancestry.json inputs.json worker.py check.py replay.py stage.sh test_synthetic.py)
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
for member in "${members[@]}"; do cp "$rel/$member" "$dir/"; done
dest="$PWD/$rel/results/v1a/tosh.json"
mkdir -p "$(dirname "$dest")"
set -C # never replace an attempt
cd "$dir"
echo "$pin  SHA256SUMS" | sha256sum -c --status -
sha256sum -c --status SHA256SUMS
cpu=$(/usr/bin/python3 -Ic 'import os; print(min(os.sched_getaffinity(0)))')
taskset -c "$cpu" bwrap --unshare-net --die-with-parent --clearenv \
        --ro-bind /usr /usr --ro-bind /lib /lib --ro-bind-try /lib64 /lib64 \
        --dev /dev --tmpfs /tmp --ro-bind "$dir" /case --chdir /case \
        /usr/bin/python3 -IB /case/replay.py "$pin" "$rev" > "$dest"
