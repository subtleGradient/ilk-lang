#!/usr/bin/env bash
# Replay-tool evidence on tosh: reconstruction checks (check.py), then the viewer in headless Chromium at phone
# and desktop sizes (selftest.js), with screenshots. Heavy (a browser): never on gold.
#   tools/ilk-remote --lane amt-viewer --no-merge tosh -- bash proto/amtstream/replay/check.sh [OUTDIR]
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 REPLAY_QUIET=1
work=${1:-$HOME/amt-viewer-check}
shots=${SHOTS:-$work-shots}
rm -rf "$work" "$shots"; mkdir -p "$shots"
py=${PYTHON:-$(command -v ilk-python || command -v python3)}
nice -n 15 "$py" -B check.py "$work"
port=$(( 20000 + RANDOM % 20000 ))
nice -n 15 "$py" -B serve.py --data "$work" --port "$port" >/dev/null 2>&1 &
srv=$!
trap 'kill $srv 2>/dev/null || true' EXIT
for _ in $(seq 50); do curl -s -o /dev/null "http://127.0.0.1:$port/api/archive" && break; sleep 0.2; done
browser=$(command -v chromium || command -v chromium-browser || command -v google-chrome)
"$browser" --version
gl=(--use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist --disable-gpu-sandbox)
fail=0
for size in phone:500,900 desktop:1280,900; do
  kind=${size%%:*}; size=${size#*:}; page=index.html; [ $kind = phone ] && page=phone.html
  prof=$(mktemp -d)
  out=$(timeout 240 nice "$browser" --headless=new "${gl[@]}" --no-sandbox --user-data-dir="$prof" --window-size=$size \
        --virtual-time-budget=300000 --dump-dom "http://127.0.0.1:$port/$page?selftest=1" 2>/dev/null || true)
  rm -rf "$prof"
  echo "== $kind viewport $size (phone = 390 CSS px iframe)"
  printf '%s\n' "$out" | sed -n '/<pre id="out">/,/<\/pre>/p' | sed 's/<[^>]*>//g'
  grep -q 'RESULT ALL PASS' <<<"$out" || fail=1
done
for size in phone:500,900 desktop:1280,900; do
  kind=${size%%:*}; size=${size#*:}; page=index.html; [ $kind = phone ] && page=phone.html
  prof=$(mktemp -d)
  timeout 120 nice "$browser" --headless=new "${gl[@]}" --no-sandbox --user-data-dir="$prof" --window-size=$size \
     --virtual-time-budget=20000 --screenshot="$shots/replay-$kind.png" \
     "http://127.0.0.1:$port/$page" >/dev/null 2>&1 || true
  rm -rf "$prof"
done
for shot in "faces-checkpoint-0-4:2.5:phone" "meet-9a644db6749b-checkpoint--1-280:0.07:phone" "faces-4e8c0f77f930-lost-seams-0-4:3:phone"; do
  IFS=: read id t kind <<<"$shot"; id=$(ls "$work/runs" | grep -m1 "^${id%%-*}.*${id#*-}" || true)
  [ -n "$id" ] || continue
  prof=$(mktemp -d)
  timeout 120 nice "$browser" --headless=new "${gl[@]}" --no-sandbox --user-data-dir="$prof" --window-size=500,900 \
     --virtual-time-budget=20000 --screenshot="$shots/replay-phone-$id-t$t.png" \
     "http://127.0.0.1:$port/phone.html?t=$t#$id" >/dev/null 2>&1 || true
  rm -rf "$prof"
done
ls -l "$shots"
exit $fail
