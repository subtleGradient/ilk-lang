#!/usr/bin/env bash
# The JS reader in headless Chromium: serve proto/amtstream/ over HTTP, open test_js.html, print its log.
# Heavy for gold (a browser): run on tosh or cake,
#   tools/ilk-remote tosh --no-merge -- bash proto/amtstream/browser_check.sh
set -euo pipefail
cd "$(dirname "$0")"
port=$(( 20000 + RANDOM % 20000 ))
python3 -m http.server "$port" --bind 127.0.0.1 >/dev/null 2>&1 &
srv=$!
trap 'kill $srv 2>/dev/null || true' EXIT
for _ in $(seq 50); do curl -s -o /dev/null "http://127.0.0.1:$port/" && break; sleep 0.1; done
browser=$(command -v chromium || command -v chromium-browser || command -v google-chrome)
"$browser" --version
prof=$(mktemp -d)
out=$(timeout 60 nice "$browser" --headless --disable-gpu --no-sandbox --user-data-dir="$prof" \
      --virtual-time-budget=20000 --dump-dom "http://127.0.0.1:$port/test_js.html" 2>/dev/null)
rm -rf "$prof"
printf '%s\n' "$out" | sed -n '/<pre id="out">/,/<\/pre>/p' | sed 's/<[^>]*>//g'
grep -q 'RESULT ALL PASS' <<<"$out"
