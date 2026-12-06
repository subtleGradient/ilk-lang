#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
[[ $# = 1 && $1 =~ ^[[:alnum:]][[:alnum:]_-]*$ ]] || { echo "usage: nuclear/gas/replay.sh HOST" >&2; exit 2; }
root=$PWD
py=${ILK_PYTHON:-$(command -v ilk-python || true)}
if [[ -z $py && -x proto/.venv-ref/bin/python ]]; then py=$root/proto/.venv-ref/bin/python; fi
py=$(command -v "${py:-python3}")
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
# check writes beside its package. Keep its private build and ledger together,
# and replay precisely the library it just checked.
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir "$tmp/proto"
cp -R proto/hatom.ilk "$tmp/proto/"
cd "$tmp"
if command -v ilk >/dev/null; then
    ilk check proto/hatom.ilk --fresh
else
    "$py" "$root/ilk/ilk.py" check proto/hatom.ilk --fresh
fi
build=$PWD/proto/build/hatom/scratch
gcc -std=c99 -O2 -I"$build/gen" "$root/nuclear/gas/timing.c" -L"$build" -lhatom \
    "-Wl,-rpath,$build" -o timer
"$py" "$root/nuclear/gas/replay.py" "$1"
