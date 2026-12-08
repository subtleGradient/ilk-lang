#!/usr/bin/env bash
# The drop-in instructions, followed literally in an empty directory: a copy of the upstream script, the two
# package folders beside it, and four lines added before main(). Then `m04core.py replay` against a reference.
#
#   dropin.sh REFERENCE.txt        run from the repository root; PYTHON (default ilk-python) needs NumPy and SciPy
set -eu
REF=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
ROOT=$PWD
PYTHON=${PYTHON:-ilk-python}
SCRIPT=trefoil_04_part2_quantum_gcm_z3_to_z7.py
DIR=$(mktemp -d)
trap 'rm -rf "$DIR"' EXIT
cp "$ROOT/repos/asymmetric-tensor/Nuclear Geometry/$SCRIPT" "$DIR/"
cp -R "$ROOT/proto/m04core.ilk" "$ROOT/proto/m05core.ilk" "$ROOT/proto/common.ilk" "$DIR/"  # common.ilk is required since bcd87c1
"$PYTHON" - "$DIR/$SCRIPT" <<'PY'
import sys
path = sys.argv[1]
text = open(path).read()
old = 'if __name__ == "__main__":\n    main()\n'
new = ('if __name__ == "__main__":\n'
       '    import sys\n'
       '    sys.path.insert(0, "m04core.ilk")\n'
       '    import m04core\n'
       '    m04core.install(sys.modules[__name__])\n'
       '    main()\n')
assert text.count(old) == 1
open(path, "w").write(text.replace(old, new))
PY
echo "== drop-in copy of the upstream script"
(cd "$DIR" && M04CORE_CACHE="$DIR/cache" "$PYTHON" "$SCRIPT" > out.txt)
"$PYTHON" - "$ROOT" "$REF" "$DIR/out.txt" <<'PY'
import difflib, sys
sys.dont_write_bytecode = True
sys.path.insert(0, sys.argv[1] + "/proto/m04core.ilk")
from m04core import normalized
ref, new = (normalized(open(p).read()) for p in sys.argv[2:4])
diff = list(difflib.unified_diff(ref, new, "reference", "drop-in", lineterm="", n=0))
print(f"{len(ref)} reference lines")
print("\n".join(diff) or "no differences apart from times")
PY
tail -1 "$DIR/out.txt"
echo "== m04core.py replay"
M04CORE_CACHE="$DIR/cache" "$PYTHON" -B "$ROOT/proto/m04core.ilk/m04core.py" replay "$REF" | sed -n '/^== m04core replay/,$p'
