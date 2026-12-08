# Sourced by build.sh. Use Apple's assembler/linker via the installed SDK.
fc=/nix/store/zy51mpwg8z2xflsn18a2n5s3fh1cc267-gfortran-16.2.0/bin/gfortran
front=$("$fc" -print-prog-name=f951)
cc=/usr/bin/clang
export SDKROOT=$(xcrun --show-sdk-path)
prefix=()
mpfr=/nix/store/kdi9q602pw91xw6kqr1bb2a19cysx449-mpfr-4.2.2-dev/include
gmp=/nix/store/6yynffqby3ldiks7rbaki0l6myxvnb1k-gmp-with-cxx-6.3.0-dev/include
includes=(-I"$mpfr" -I"$gmp")
libs=(/nix/store/scd8wybixid48wgj4wmry0m8n2lckh3l-mpfr-4.2.2/lib/libmpfr.6.dylib
      /nix/store/lqvnlskh76m97xz81fz4mxh0ajcbhiqv-gmp-with-cxx-6.3.0/lib/libgmp.10.dylib)
shasum -a 256 -c <<EOF
588c2bd606cba060afb49cd024f9119e996089a341a99d1dc7e0367622335a13  $mpfr/mpfr.h
f48265dadcedad86f927f25647772054bf0e0eeac0bc934b8cd3376116a11c5b  $gmp/gmp.h
EOF
link=(-dynamiclib -Wl,-undefined,error)
