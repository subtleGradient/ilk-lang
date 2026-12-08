#!/bin/bash
# Usage: bash build-cake.sh OUTPUT [DIRECTORY-CONTAINING-av.generated.hpp]
set -eu -o pipefail
[[ $# == 1 || $# == 2 ]] || { echo "usage: $0 OUTPUT [AV_HEADER_DIR]" >&2; exit 2; }
[[ $(uname -sm) == 'Darwin arm64' ]] || { echo 'requires native arm64 Darwin' >&2; exit 1; }
case_dir=$(cd "$(dirname "$0")/.." && pwd)
mpfr=/nix/store/scd8wybixid48wgj4wmry0m8n2lckh3l-mpfr-4.2.2
gmp=/nix/store/lqvnlskh76m97xz81fz4mxh0ajcbhiqv-gmp-with-cxx-6.3.0
mpfr_dev=/nix/store/kdi9q602pw91xw6kqr1bb2a19cysx449-mpfr-4.2.2-dev
gmp_dev=/nix/store/6yynffqby3ldiks7rbaki0l6myxvnb1k-gmp-with-cxx-6.3.0-dev
mpfr_lib=$mpfr/lib/libmpfr.6.dylib
gmp_lib=$gmp/lib/libgmp.10.dylib
[[ -r $mpfr_lib && -r $gmp_lib ]] || { echo 'pinned cake runtimes missing' >&2; exit 1; }
/usr/bin/otool -L "$mpfr_lib" | awk 'NR>1 {print $1}' | grep -Fx "$gmp_lib" >/dev/null

if [[ ! -r $mpfr_dev/include/mpfr.h || ! -r $gmp_dev/include/gmp.h ]]; then
    nix=$(command -v nix || echo /nix/var/nix/profiles/default/bin/nix)
    "$nix" --extra-experimental-features nix-command --option require-sigs true \
        copy --from https://cache.nixos.org "$mpfr_dev" "$gmp_dev"
fi
/usr/bin/shasum -a 256 -c <<EOF
588c2bd606cba060afb49cd024f9119e996089a341a99d1dc7e0367622335a13  $mpfr_dev/include/mpfr.h
f48265dadcedad86f927f25647772054bf0e0eeac0bc934b8cd3376116a11c5b  $gmp_dev/include/gmp.h
EOF

flags=(-std=c++17 -O2 -fno-fast-math -ffp-contract=off -I "$mpfr_dev/include" -I "$gmp_dev/include")
if [[ $# == 2 ]]; then
    [[ -r $2/av.generated.hpp ]] || { echo 'missing av.generated.hpp' >&2; exit 1; }
    flags+=(-DWITH_AV18 -I "$2")
fi
/usr/bin/c++ "${flags[@]}" "$case_dir/verify.cpp" "$mpfr_lib" "$gmp_lib" -o "$1"
/usr/bin/otool -L "$1"
