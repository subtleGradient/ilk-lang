# runner.sh: the shared body of every package's runner (proto/<pkg>.ilk/bin/<NAME>), sourced by it.
#
# A package's runner is a few lines: its help header, its weights search order, then
#
#   ilk_name=mayaz           # the package's name (bin/<NAME>, lib<NAME>.so, the cache folder <NAME>-ilk)
#   ilk_env=MAYAZ            # its environment prefix: <ENV>_PLATFORM, _BIN, _ENGINES, _PKG, _PYTHON, _DATA, _WEIGHTS
#   ilk_py_needs="numpy tokenizers"   # the modules its Python demos import
#   ilk_weights() { ... }    # sets and exports <ENV>_WEIGHTS and sets weights_from (skipped for -h/--help)
#   ilk_ready() { ... }      # anything a pick needs besides the weights (Mayaz: items.bin); dies when it is missing
#   ilk_info() { ... }       # (optional) extra lines for the runner's no-argument report
#   . "$(dirname "$0")/../../common.ilk/runner.sh"   then   ilk_main "$@"
#
# Everything else is shared: the host identity, the ROUTING RESOLVER (the only sh code that reads a platform folder's
# manifest or names an engine's library, driver or self-test), matching, ordering, the cached self-test, the engines
# offered to demos, and the dispatch of `which`, `routes`, `platforms`, `-h` and DEMO. See proto/mayaz.ilk/bin/README.md
# for the rules. A package's runner keeps its own name, help and errors; nothing here names a package.
#
# POSIX sh (dash, bash 3.2 on macOS); `set -eu` is the runner's.

bin=$(cd "$(dirname "$0")" && pwd)
pkg=$(dirname "$bin")
name=$(basename "$0")
die() { echo "$name: $*" >&2; exit 2; }
ilk_get() { eval "printf '%s' \"\${${ilk_env}_$1:-}\""; }          # $1 a suffix: the value of <ENV>_$1, or empty
ilk_set() { eval "${ilk_env}_$1=\$2; export ${ilk_env}_$1"; }      # $1 a suffix, $2 a value: set and export it

os=$(uname -s | tr '[:upper:]' '[:lower:]')
arch=$(uname -m)
x86_levels() {   # the x86-64 psABI levels this CPU meets, highest first (as ilk's host_tokens)
  f=" $(sed -n 's/^flags[[:space:]]*:[[:space:]]*//p' /proc/cpuinfo 2>/dev/null | head -n 1) "
  met=
  for level in "x86_64_v2:cx16 lahf_lm popcnt sse4_1 sse4_2 ssse3" \
               "x86_64_v3:avx avx2 bmi1 bmi2 f16c fma abm movbe xsave" \
               "x86_64_v4:avx512f avx512bw avx512cd avx512dq avx512vl"; do
    for flag in ${level#*:}; do
      case "$f" in *" $flag "*) ;; *) echo $met; return ;; esac
    done
    met="${level%%:*} $met"
  done
  echo $met
}
apple=          # Apple silicon: macOS on arm64, or an apple, device tree on Linux (discovery for aarch64_amx)
if [ "$os" = darwin ]; then
  ids=$(ioreg -p IODeviceTree -n arm-io -r -d 0 2>/dev/null | sed -n 's/.*"compatible" = <"arm-io,\([^"]*\)">.*/\1/p')
  [ "$arch" = arm64 ] && apple=1
else
  dt=$(tr '\0' '\n' 2>/dev/null </proc/device-tree/compatible || :)   # 2> first: a missing file is quiet; || : so
  # set -e survives a host with no device tree (x86-64), where the redirect itself fails
  ids=$(echo "$dt" | sed 's/^[^,]*,//')
  case "$dt" in apple,* | *"
apple,"*) apple=1 ;; esac
  if [ "$arch" = x86_64 ]; then ids="$ids $(x86_levels)"; fi
fi
# AArch64 by either name (macOS says arm64). aarch64_amx is a hint, not a check: ilk runs that tier's probe, but here
# the folder's self-test decides, and a failure falls back to the next folder (aarch64 alone, then generic).
case "$arch" in arm64 | aarch64) ids="$ids ${apple:+aarch64_amx} aarch64" ;; esac
tokens=" $(echo $ids) $arch "

# ---- ROUTING RESOLVER: the only shared sh code that reads a folder's manifest or names an engine's library,
# driver or self-test. A folder holds platform.toml (written by `ilk build`, in the subset it writes: [table] headers,
# then one-line `key = value`s), or, if published before that, a PLATFORM file of key=value lines.
manifest() {     # $1 a folder: its manifest file, if it has one
  if [ -f "$1/platform.toml" ]; then echo "$1/platform.toml"; elif [ -f "$1/PLATFORM" ]; then echo "$1/PLATFORM"; fi
}
toml() {         # $1 a platform.toml, $2 a table ("" for the top), $3 a key: the value; an array as words
  awk -v want="$2" -v key="$3" '
    /^[[:space:]]*(#|$)/ { next }
    /^\[/ { t = $0; sub(/^\[[[:space:]]*/, "", t); sub(/[[:space:]]*\][[:space:]]*$/, "", t); next }
    t == want {
      k = $0; sub(/[[:space:]]*=.*$/, "", k); gsub(/"/, "", k)
      if (k == key) { v = $0; sub(/^[^=]*=[[:space:]]*/, "", v); gsub(/[][",]/, " ", v); $0 = v; $1 = $1; print; exit }
    }' "$1"
}
legacy() { sed -n "s/^$2=//p" "$1/PLATFORM"; }   # $1 a folder from before platform.toml, $2 a key
is_toml() { [ -f "$1/platform.toml" ]; }
host() {         # $1 a folder, $2 os, arch or names (the CPU tiers a host's identity must include)
  if is_toml "$1"; then toml "$1/platform.toml" host "$2"
  elif [ "$2" = names ]; then legacy "$1" host
  else legacy "$1" "$2"; fi
}
platform_id() { if is_toml "$1"; then toml "$1/platform.toml" "" id; else basename "$1"; fi; }
engines() {      # $1 a folder: the engines its manifest routes, in its order
  if is_toml "$1"; then
    sed -n 's/^\[engine\.\([A-Za-z0-9_-]*\)\][[:space:]]*$/\1/p' "$1/platform.toml"
  else           # PLATFORM: the CPU engine, and decide_<engine> for each driver bound to a device library it ships
    echo cpu
    for kv in $(legacy "$1" binding); do
      e=${kv%%=*}; t=${kv#*=}
      case "$e" in decide_*) case " $(legacy "$1" devices) " in *" $t "*) echo "${e#decide_}" ;; esac ;; esac
    done
  fi
}
route() {        # $1 a folder, $2 an engine, $3 tier, lib, driver or selftest (the engine whose self-test admits it)
  if is_toml "$1"; then
    if ! grep -q "^\[engine\.$2\]" "$1/platform.toml"; then return 1; fi
    toml "$1/platform.toml" "engine.$2" "$3"
    return
  fi
  engines "$1" | grep -qx "$2" || return 1
  k=decide; [ "$2" = cpu ] || k=decide_$2
  b=$(for kv in $(legacy "$1" binding); do case "$kv" in ("$k="*) echo "${kv#*=}" ;; esac; done)   # (pat): bash 3.2
  ext=so; [ "$(legacy "$1" os)" = darwin ] && ext=dylib
  case "$3" in       # the rules those folders were published under: auto rides the gpu handle; npu has its own
    tier) if [ "$2" = cpu ]; then echo "${b:-$(echo $(legacy "$1" host) c99 | cut -d' ' -f1)}"; else echo "$b"; fi ;;
    lib) if [ "$2" = cpu ]; then echo "lib$ilk_name.$ext"; else echo "lib${ilk_name}_$b.$ext"; fi ;;
    driver) if [ "$2" = cpu ]; then echo ilk_decide; else echo "ilk_decide_$2"; fi ;;
    selftest) case "$2" in cpu | npu) echo "$2" ;; *) echo gpu ;; esac ;;
  esac
}
# ---- END ROUTING RESOLVER

matches() {
  [ "$(host "$1" os)" = "$os" ] && [ "$(host "$1" arch)" = "$arch" ] || return 1
  for t in $(host "$1" names); do
    case "$tokens" in *" $t "*) ;; *) return 1 ;; esac
  done
}

selftest() {     # $1 a folder, $2 an admitting engine, $3 the tier it must run on: one golden decision, in a child
  key=$(printf '%s\n%s\n%s\n%s\n' "$1" "$2" "$(uname -r)" "$(ls -lLn "$(ilk_get WEIGHTS)")" | cat - "$(manifest "$1")" |
        cksum | cut -d' ' -f1)
  cache=${XDG_CACHE_HOME:-$HOME/.cache}/$ilk_name-ilk
  if [ -f "$cache/$key" ]; then [ "$(cat "$cache/$key")" = ok ]; return; fi
  mkdir -p "$cache"
  rc=0
  if [ "$2" = cpu ]; then out=$("$1/bench" selftest 2>&1) || rc=$?; else out=$("$1/bench" selftest "$2" 2>&1) || rc=$?; fi
  ran=$(echo "$out" | sed -n 's/.* tier=\([^ ]*\).*/\1/p' | head -n 1)   # a bench from before the manifest says none
  if [ "$rc" = 0 ] && { [ -z "$ran" ] || [ "$ran" = "$3" ]; }; then echo ok >"$cache/$key"; else echo fail >"$cache/$key"; return 1; fi
}

verdict() {      # $1 a folder, $2 an engine: "ok", or why it is not usable here (exit 1)
  lib=$(route "$1" "$2" lib) || { echo "no engine $2 in $(manifest "$1")"; return 1; }
  t=$(route "$1" "$2" tier); s=$(route "$1" "$2" selftest)
  [ -f "$1/$lib" ] || { echo "its library $lib is missing from $(basename "$1")"; return 1; }
  st=$(route "$1" "$s" tier) || { echo "admitted by engine $s, which this folder does not route"; return 1; }
  [ "$st" = "$t" ] || { echo "admitted by engine $s, which runs on $st, not $t"; return 1; }
  selftest "$1" "$s" "$t" || { echo "the $s self-test failed (or ran somewhere other than $t)"; return 1; }
  echo ok
}

usable() {       # $1 a folder: the engines usable here, in the manifest's order
  for e in $(engines "$1"); do
    if verdict "$1" "$e" >/dev/null; then printf '%s ' "$e"; fi
  done | sed 's/ $//'
}

candidates() {   # matching folders, most host names first, then most engines routed, then by name
  for d in "$bin"/*/; do
    d=${d%/}
    [ -n "$(manifest "$d")" ] || continue
    if matches "$d"; then echo "$(echo $(host "$d" names) | wc -w | tr -d ' ') $(engines "$d" | wc -l | tr -d ' ') $d"; fi
  done | sort -k1,1nr -k2,2nr -k3,3 | cut -d' ' -f3-
}

pick() {
  ilk_ready
  forced=$(ilk_get PLATFORM)
  if [ -n "$forced" ]; then   # a folder's name, or its platform id (the name it had before the manifest)
    if [ -n "$(manifest "$bin/$forced")" ]; then echo "$bin/$forced"; return; fi
    for d in "$bin"/*/; do
      d=${d%/}
      if [ -n "$(manifest "$d")" ] && [ "$(platform_id "$d")" = "$forced" ]; then echo "$d"; return; fi
    done
    die "no platform folder bin/$forced, and no folder whose platform id is $forced (bin/$name platforms lists them)"
  fi
  d=$(candidates | while IFS= read -r c; do if selftest "$c" cpu "$(route "$c" cpu tier)"; then echo "$c"; break; fi; done)
  [ -n "$d" ] || die "no checked platform build works here ($os $arch,$tokens). Run 'ilk check $pkg' then 'ilk build $pkg' (ilk: ilk/ilk.py at the repository root with the checker Python environment, or 'nix run .#ilk --') (see $bin/README.md)."
  echo "$d"
}

python() {
  imports=$(echo $ilk_py_needs | sed 's/ /, /g')
  for p in "$(ilk_get PYTHON)" "$pkg/../.venv-ref/bin/python" python3; do
    if [ -n "$p" ] && command -v "$p" >/dev/null 2>&1 && "$p" -c "import $imports" 2>/dev/null; then
      command -v "$p"; return
    fi
  done
  die "this demo needs a Python with $(echo $ilk_py_needs | sed 's/ \([^ ]*\)$/ and \1/; s/ \([^ ]*\) and/, \1 and/g'): set ${ilk_env}_PYTHON"
}

demos() {
  for f in "$pkg"/demo/*.sh "$pkg"/demo/*.py; do
    [ -f "$f" ] && [ -x "$f" ] || continue
    printf '  %-10s %s\n' "$(basename "${f%.*}")" "$(sed -n 's/^# demo: //p' "$f" | head -1)"
  done
}

routes() {       # $1 a folder: each engine's route and verdict
  for e in $(engines "$1"); do
    printf '  %-5s %-10s %-26s %-18s %s\n' "$e" "$(route "$1" "$e" tier)" "$(route "$1" "$e" lib)" \
      "$(route "$1" "$e" driver)" "$(verdict "$1" "$e" || true)"
  done
}

ilk_main() {
  case "${1:-}" in -h | --help) ;; *) ilk_weights ;; esac
  case "${1:-}" in
    "")
      d=$(pick)
      echo "platform: $(basename "$d") ($(platform_id "$d"); os $os, arch $arch, host:$tokens)"
      echo "engines:  $(for e in $(usable "$d"); do printf '%s (%s) ' "$e" "$(route "$d" "$e" tier)"; done)"
      if command -v ilk_info >/dev/null 2>&1; then ilk_info; fi
      echo "weights:  $(ilk_get WEIGHTS)   ($weights_from)"
      echo "demos (bin/$name DEMO [ARGS]):"
      demos
      ;;
    which) pick ;;
    routes)
      d=$(pick)
      echo "$(basename "$d") ($(platform_id "$d")): engine, tier, library, driver, verdict"
      routes "$d"
      ;;
    platforms)
      found=
      for d in "$bin"/*/; do
        d=${d%/}
        [ -n "$(manifest "$d")" ] || continue
        found=1
        if ! matches "$d"; then v="does not match this host"
        elif selftest "$d" cpu "$(route "$d" cpu tier)"; then v="matches; self-test ok; engines: $(usable "$d")"
        else v="matches; self-test FAILED"; fi
        printf '%-28s %-26s %s\n' "$(basename "$d")" "$(platform_id "$d")" "$v"
      done
      [ -n "$found" ] || echo "No platform builds in $bin"
      ;;
    -h | --help) sed -n '2,/^[^#]/p' "$0" | sed '$d' | sed 's/^# \{0,1\}//' ;;
    *)
      demo=$1; shift
      f=
      for e in sh py; do [ -x "$pkg/demo/$demo.$e" ] && f=$pkg/demo/$demo.$e && break; done
      [ -n "$f" ] || { echo "$name: no demo $demo. The demos:" >&2; demos >&2; exit 2; }
      d=$(pick)
      ilk_set BIN "$d"; ilk_set ENGINES "$(usable "$d")"; ilk_set PKG "$pkg"
      case "$f" in
        *.py) exec "$(python)" "$f" "$@" ;;
        *) exec "$f" "$@" ;;
      esac
      ;;
  esac
}
