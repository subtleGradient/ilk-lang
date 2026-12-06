#!/usr/bin/env bash
# fetch.sh: get the ANE reference material and the packaged compiler, without
# installing anything system-wide and without root.
#
#   proto/ane/fetch.sh            clone pinned sources into repos/ane/ (gitignored)
#                                 and download + verify + extract the
#                                 mil-hwx-compiler package into repos/ane/pkg/
#   proto/ane/fetch.sh --curate   then copy the license-compatible curated subset
#                                 into proto/refs/ane/ (what is committed)
#
# Revisions are pinned; bump them here and in proto/refs/ane/SOURCES.md together.
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
R=$ROOT/repos/ane
mkdir -p "$R"

# name  url  revision
SOURCES=(
  "omarchy-ane         https://github.com/joshuaswarren/omarchy-ane          b1859625de0b4e1920c932914fc2126560902d02"
  "mil-hwx-compiler    https://github.com/joshuaswarren/mil-hwx-compiler     bc1c5a43319b8a3580215f71f0bbb85c08060f54"
  "ane                 https://github.com/eiln/ane                           0dcea9976fae0b500a236a62fca69cd4d39f0809"
  "neural-engine       https://github.com/hollance/neural-engine             beef0000ab38df4807acef6dc331ddc97525b897"
  "ane-linux-experiments https://github.com/joshuaswarren/ane-linux-experiments 2ee9cd8b56967212b1419b3c8dc4cbe046cbf649"
  "ane-baremetal       https://github.com/joshuaswarren/ane-baremetal        4adc33830f66c437669f0caeca7edbad64db8c72"
  "coreml_to_ane_hwx   https://github.com/freedomtan/coreml_to_ane_hwx       8a7fddb83e0c3004b82073715768075b02edca6d"
)
for line in "${SOURCES[@]}"; do
  read -r name url rev <<<"$line"
  d=$R/$name
  if [[ ! -d $d/.git ]]; then
    git init -q "$d"; git -C "$d" remote add origin "$url"
  fi
  if [[ $(git -C "$d" rev-parse -q --verify HEAD 2>/dev/null) != "$rev" ]]; then
    git -C "$d" fetch -q --depth 1 origin "$rev" && git -C "$d" checkout -q FETCH_HEAD
  fi
  echo "$name $(git -C "$d" rev-parse HEAD)"
done

# tinygrad removed extra/accel in 3ece2e4 (2025-06-08); the last tree with it:
TG=$R/tinygrad-ane TGREV=d0e752003da3fc023fa85094d7f5b65b47dd5091
if [[ ! -d $TG/.git ]]; then
  git init -q "$TG"; git -C "$TG" remote add origin https://github.com/tinygrad/tinygrad
  fi
if [[ $(git -C "$TG" rev-parse -q --verify HEAD 2>/dev/null) != "$TGREV" ]]; then
  git -C "$TG" fetch -q --depth 1 --filter=blob:none origin "$TGREV" && git -C "$TG" checkout -q FETCH_HEAD
fi
git -C "$TG" sparse-checkout set --no-cone /extra/accel/ane/ /LICENSE
echo "tinygrad-ane $(git -C "$TG" rev-parse HEAD)"

# The packaged compiler (omarchy repo), extracted, not installed. The sha256 is
# the one in the pacman sync DB (/var/lib/pacman/sync/omarchy.db) for 0.1.0-1.
PKG=mil-hwx-compiler-0.1.0-1-aarch64.pkg.tar.zst
PKGSHA=2566e8999f84c3aab0269c343a115e6bd9dd256a14dc3cf27c78545c1841e48f
mkdir -p "$R/pkg"
if [[ ! -x $R/pkg/mil-hwx-compiler/usr/bin/mil-hwxc ]]; then
  [[ -f $R/pkg/$PKG ]] || curl -sfL -o "$R/pkg/$PKG" "https://pkgs.omarchy.org/stable/aarch64/$PKG"
  echo "$PKGSHA  $R/pkg/$PKG" | sha256sum -c --quiet
  mkdir -p "$R/pkg/mil-hwx-compiler"
  tar -C "$R/pkg/mil-hwx-compiler" -xf "$R/pkg/$PKG"
fi
echo "mil-hwxc $R/pkg/mil-hwx-compiler/usr/bin/mil-hwxc"

[[ ${1:-} == --curate ]] || exit 0

# Curated subset: MIT / BSD-3-Clause material only (see proto/refs/ane/SOURCES.md).
D=$ROOT/proto/refs/ane
cp_into() { # DEST SRC...
  local dest=$D/$1; shift; mkdir -p "$dest"; cp "$@" "$dest/"
}
M=$R/mil-hwx-compiler
cp_into mil-hwx-compiler "$M/LICENSE" "$M/README.md"
cp_into mil-hwx-compiler/docs-ane "$M"/docs/ane/*.md
cp_into mil-hwx-compiler/fixtures-h13 "$M"/tests/fixtures/h13/*.mil
cp_into mil-hwx-compiler/receipt-2026-10-11-h13-elementwise-m1 \
  "$M"/receipts/2026-10-11-h13-elementwise-m1/{README.md,gate_h13.py,run.sh,results-m1.txt}
O=$R/omarchy-ane
cp_into omarchy-ane "$O/LICENSE" "$O/README.md"
cp_into omarchy-ane/libane "$O"/libane/{ane.h,ane_bind.h,ane_f16.h}
cp_into omarchy-ane/uapi "$O"/ane/src/uapi/drm/ane_accel.h
E=$R/ane
cp_into eiln-ane "$E/LICENSE" "$E/README.md"
cp_into eiln-ane/libane "$E"/libane/{ane.c,ane.h,ane_f16.h}
cp_into eiln-ane/driver "$E"/ane/src/{ane_tm.h,ane.h} "$E"/ane/src/uapi/drm/ane_accel.h
cp_into eiln-ane/test-matmul "$E"/test/matmul/{main.c,main.py} "$E"/test/ane_utils.h
H=$R/neural-engine
cp_into hollance-neural-engine "$H/LICENSE" "$H/README.md"
cp_into hollance-neural-engine/docs "$H"/docs/*.md
T=$TG/extra/accel/ane
cp_into tinygrad-ane "$TG/LICENSE" "$T/README.md" "$T/2_compile/hwx_parse.py" "$T/2_compile/struct_recover.py" \
  "$T/lib/aneregs.json" "$T/lib/ane.py"
F=$R/coreml_to_ane_hwx
cp_into coreml_to_ane_hwx "$F/LICENSE" "$F/README.md"
cp_into coreml_to_ane_hwx/docs "$F"/docs/{GUIDE_ANE_HWX_FORMAT.md,GUIDE_ANE_FEATURE_SUPPORT_BY_GENERATION.md,INVESTIGATION_PE_CONDITION_ENCODING.md}
echo "curated into $D"
