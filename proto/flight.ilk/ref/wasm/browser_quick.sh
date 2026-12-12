# browser_quick.sh COUNT: vectors from React for COUNT generated values (plus the hand cases), then the browser check.
set -e
cd "$(dirname "$0")/.."
python3 wasm/vectors.py "$1" "${2:-wb1}" /tmp/flight-vectors-$$.json
node wasm/browser.mjs /tmp/flight-vectors-$$.json chromium ${3:+--out $3}
rm -f /tmp/flight-vectors-$$.json
