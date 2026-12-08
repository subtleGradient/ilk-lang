# Sourced inside the new scratch directory by build.sh.
version=16.2.1+r23+gd564253eb6c8-1
pkg=gcc-fortran-$version-x86_64.pkg.tar.zst
hash=008443629461abc92ff3ea6d363a5d951e2b314998a4165b4d6f0f7dc5a97007
signer=05C7775A9E8B977407FE08E69D4C5AA15426DA0A
ring=/usr/share/pacman/keyrings/archlinux.gpg
for p in gcc gcc-libs; do [[ $(pacman -Q "$p") == "$p $version" ]]; done
[[ $(pacman -Sp --print-format '%v %h' gcc-fortran) == "$version $hash" ]]
echo "6e5e9373e4684d646f2274e2df54d7fea5f79bc0df981ad8cd7851d1d2454ba3  $ring" | sha256sum -c -
if grep -iq "$signer" /usr/share/pacman/keyrings/archlinux-revoked; then exit 1; fi
curl -q --proto '=https' -fsSL "https://stable-mirror.omarchy.org/core/os/x86_64/$pkg" -o "$pkg"
echo "$hash  $pkg" | sha256sum -c -
pacman -Sp --print-format '%g' gcc-fortran | base64 -d > package.sig
mkdir -m 700 gnupg
gpg --no-options --batch --homedir "$PWD/gnupg" --dearmor -o archive-keyring.gpg "$ring"
gpgv --homedir "$PWD/gnupg" --keyring "$PWD/archive-keyring.gpg" --status-fd 1 package.sig "$pkg" > signature.status
awk -v f="$signer" '$2=="VALIDSIG" && $3==f && $NF==f {ok=1}
    $2~/^(EXPKEYSIG|EXPSIG|REVKEYSIG)$/ {bad=1} END {exit !(ok && !bad)}' signature.status
mkdir root
bsdtar -xf "$pkg" -C root
fc=$PWD/root/usr/bin/gfortran
front=$(find "$PWD/root/usr" -type f -name f951)
[[ -x $front ]]
prefix=(-B"$(dirname "$front")/" -B"$(dirname "$(gcc -print-libgcc-file-name)")/")
finclude=$PWD/root$(dirname "$(gcc -print-libgcc-file-name)")/finclude
if [[ -d $finclude ]]; then prefix+=(-fintrinsic-modules-path "$finclude"); fi
[[ $("$fc" "${prefix[@]}" -print-prog-name=f951) -ef $front ]]
[[ $("$fc" "${prefix[@]}" -print-libgcc-file-name) -ef $(gcc -print-libgcc-file-name) ]]
cc=/usr/bin/gcc
includes=()
libs=(/usr/lib/libmpfr.so /usr/lib/libgmp.so)
link=(-shared -Wl,-z,defs)
