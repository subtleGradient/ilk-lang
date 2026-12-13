#!/usr/bin/env bash
# Store -> viewer evidence on tosh, disposable data only:
#   tools/ilk-remote --lane amt-viewer --no-merge tosh -- bash proto/amtstream/replay/store_check.sh [WORKDIR]
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 REPLAY_QUIET=1
work=${1:-$HOME/amt-viewer-store-check}
rm -rf "$work"
py=${PYTHON:-$(command -v ilk-python || command -v python3)}
nice -n 15 "$py" -B store_check.py "$work"
port=$(( 20000 + RANDOM % 20000 ))
nice -n 15 "$py" -B serve.py --data "$work/web" --port "$port" >/dev/null 2>&1 &
srv=$!; trap 'kill $srv 2>/dev/null || true' EXIT
for _ in $(seq 50); do curl -s -o /dev/null "http://127.0.0.1:$port/api/archive" && break; sleep 0.2; done
browser=$(command -v chromium || command -v chromium-browser || command -v google-chrome)
gl=(--use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist --disable-gpu-sandbox)
fail=0
for size in phone:500,900 desktop:1280,900; do
  kind=${size%%:*}; size=${size#*:}; page=index.html; [ $kind = phone ] && page=phone.html
  prof=$(mktemp -d)
  out=$(timeout 240 nice "$browser" --headless=new "${gl[@]}" --no-sandbox --user-data-dir="$prof" --window-size=$size \
        --virtual-time-budget=300000 --dump-dom "http://127.0.0.1:$port/$page?selftest=store" 2>/dev/null || true)
  rm -rf "$prof"
  echo "== $kind store path"
  printf '%s\n' "$out" | sed -n '/<pre id="out">/,/<\/pre>/p' | sed 's/<[^>]*>//g'
  grep -q 'RESULT ALL PASS' <<<"$out" || fail=1
done
exit $fail
