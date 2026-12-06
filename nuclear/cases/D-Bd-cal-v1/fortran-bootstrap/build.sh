#!/bin/bash
set -eu -o pipefail
[[ $# == 1 && $1 == /* && -d $1 ]] || { echo 'usage: bash build.sh ABSOLUTE-SCRATCH-PARENT' >&2; exit 2; }
src=$(cd "$(dirname "$0")" && pwd)
umask 077
out=$(mktemp -d "$1/fortran.XXXXXXXX")
echo "scratch: $out"
cd "$out"
exec >build.log 2>&1
set -x
export TMPDIR=$PWD HOME=$PWD LC_ALL=C SOURCE_DATE_EPOCH=1 ZERO_AR_DATE=1
case $(uname -sm) in
  'Linux x86_64') hashcmd=(sha256sum); . "$src/tosh.sh";;
  'Darwin arm64') hashcmd=(shasum -a 256); . "$src/cake.sh";;
  *) exit 1;;
esac
curl -q --proto '=https' -fsSL https://www.phy.anl.gov/theory/research/av18/av18pot.f -o av18pot.f
echo '5afca12695a8899b58f88144b209ce0cacc624b58dc674d7579ecce9f2cc9675  av18pot.f' | "${hashcmd[@]}" -c -
[[ $(wc -c < av18pot.f) -eq 19939 ]]
"$fc" --version
"$cc" --version
"${hashcmd[@]}" "$fc" "$front" "$cc" "${libs[@]}" "$src/"*.sh "$src/"*.c "$src/abi.f90" "$src/audit.py"
flags=(-std=legacy -fdefault-real-8 -fdefault-double-8 -fno-fast-math -ffp-contract=off -shared -fPIC)
"$fc" ${prefix[@]+"${prefix[@]}"} "${flags[@]}" -v -c av18pot.f -o av.o 2>driver.log
"$fc" ${prefix[@]+"${prefix[@]}"} "${flags[@]}" -v -c "$src/abi.f90" -o abi.o 2>abi-driver.log
python3 "$src/audit.py" object >wrap.flags
wrappers=()
while IFS= read -r flag; do wrappers+=("$flag"); done <wrap.flags
"$cc" -std=c11 -fPIC -fno-builtin -fno-fast-math -ffp-contract=off "${includes[@]}" \
    "${wrappers[@]}" -c "$src/shim.c" -o shim.o
"$cc" -v "${link[@]}" av.o abi.o shim.o "${libs[@]}" -o av18.so 2>link-driver.log
if [[ $(uname) == Darwin ]]; then
    linker=$(xcrun --find ld)
    ccbin=$(xcrun --find clang)
else
    linker=$(command -v "$("$cc" -print-prog-name=ld)")
    ccbin=$("$cc" -print-prog-name=cc1)
fi
"${hashcmd[@]}" "$fc" "$front" "$cc" "$ccbin" "$linker" "${libs[@]}" > toolchain.sha256
python3 "$src/audit.py" linked "${libs[@]}"
"${hashcmd[@]}" av.o abi.o shim.o av18.so
"$cc" -std=c11 -fno-builtin "$src/sanity.c" shim.o "${libs[@]}" -o sanity
./sanity
python3 -c 'import ctypes, sys; sys.exit(ctypes.CDLL("./av18.so").dbd_abi_ok() != 1)'
touch COMPLETE
