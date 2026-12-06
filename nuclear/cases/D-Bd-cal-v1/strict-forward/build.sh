#!/bin/bash
# Only consumes existing toolchains/headers. Invoke as: bash build.sh OUTPUT
set -eu -o pipefail
[[ $# == 1 ]]
src=$(cd "$(dirname "$0")" && pwd)/primary.cpp
flags=(-std=c++17 -O2 -fPIC -fno-fast-math -fno-math-errno -ffp-contract=off)
case "$(uname -sm)" in
  'Linux x86_64')
    /usr/bin/g++ "${flags[@]}" -fno-tree-vectorize -march=x86-64 -mfpmath=sse \
      -shared "$src" -lmpfr -lgmp -o "$1"
    ;;
  'Linux aarch64')
    /usr/bin/g++ "${flags[@]}" -fno-tree-vectorize -march=armv8-a \
      -shared "$src" -lmpfr -lgmp -o "$1"
    ;;
  'Darwin arm64')
    mp=/nix/store/scd8wybixid48wgj4wmry0m8n2lckh3l-mpfr-4.2.2
    gm=/nix/store/lqvnlskh76m97xz81fz4mxh0ajcbhiqv-gmp-with-cxx-6.3.0
    md=/nix/store/kdi9q602pw91xw6kqr1bb2a19cysx449-mpfr-4.2.2-dev
    gd=/nix/store/6yynffqby3ldiks7rbaki0l6myxvnb1k-gmp-with-cxx-6.3.0-dev
    [[ -r "$md/include/mpfr.h" && -r "$gd/include/gmp.h" ]]
    /usr/bin/c++ "${flags[@]}" -fno-vectorize -fno-slp-vectorize -dynamiclib \
      -I"$md/include" -I"$gd/include" "$src" "$mp/lib/libmpfr.6.dylib" \
      "$gm/lib/libgmp.10.dylib" -o "$1"
    ;;
  *) echo 'unsupported strict build host' >&2; exit 2;;
esac
