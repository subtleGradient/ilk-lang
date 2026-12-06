#!/bin/sh
# Build a prototype libdllm: ilk's profile-lens unity build (proto/build/dllm/scratch/prof/, made by `ilk profile`)
# with some cells swapped for the copies in cells/. Not a shipped build and not evidence.
#   build.sh OUT.so [impl/path/file.c=cells/file.c ...] [+cells/extra.c (appended after the cells)] [-DFOO ...]
set -e
H=$(cd "$(dirname "$0")" && pwd); P=$(cd "$H/../.." && pwd); G=$P/build/dllm/scratch/prof
out=$1; shift
src=$(mktemp -d)/u.c; cp "$G/dllm_prof.c" "$src"; defs=""
for a in "$@"; do
  case "$a" in
    -D*) defs="$defs $a";;
    +*) f=${a#+}; sed -i "s|^#include \"$P/dllm.ilk/impl/c99/_model.c\"|#include \"$H/$f\"\n&|" "$src"
        grep -q "$H/$f" "$src" || { echo "could not append $f" >&2; exit 1; };;
    *=*) from=${a%%=*}; to=${a#*=}; sed -i "s|$P/dllm.ilk/$from\"|$H/$to\"|; s|$P/common.ilk/$from\"|$H/$to\"|" "$src"
         grep -q "$H/$to" "$src" || { echo "no include for $from" >&2; exit 1; };;
  esac
done
inc="-I$G/gen"; for d in "$P"/dllm.ilk/impl/* "$P"/common.ilk/impl/*; do inc="$inc -I$d -Wa,-I$d"; done
gcc -O2 -ffp-contract=off -fno-math-errno -shared -fPIC -Wl,-Bsymbolic $defs $inc -o "$out" "$src" "$G/dllm_prof.s" -lm -lpthread
echo "built $out"
