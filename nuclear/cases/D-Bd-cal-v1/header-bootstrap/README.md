# Compile the verifier on cake

From a synced lane root on arm64 cake, with Apple Command Line Tools:

```sh
D=nuclear/cases/D-Bd-cal-v1
bash "$D/header-bootstrap/build-cake.sh" ./verify
# For method C, pass the existing prepare-stage scratch directory as the second
# argument; it must contain the case's generated av.generated.hpp.
```

The script compiles the [verifier](../verify.cpp) using the [worker's flags](../stages.py). It only needs the existing dylibs and two development outputs. If missing, it copies those outputs from the official signed Nix cache at build time. This adds store objects but needs no profile, channels, flake registry, config edits, or source builds. An unavailable cache or wrong header fails the build. The script prints linkage and does not run a calculation or change the scheduled worker.

## Why these exact outputs

Read-only inspection of cake's `aarch64-darwin` store found the following derivations (`/nix/store/` prefix omitted). Their `out` and `dev` paths are pinned in the script:

* `hmj1rrxqmyyzmqf5yr85nhf14qlkd4rh-mpfr-4.2.2.drv` declares the pinned MPFR runtime and development outputs, and takes **`dev` of `0di7ayw39zs535yb3p6b2jgpk38l469m-gmp-with-cxx-6.3.0.drv`** as input.
* That GMP derivation declares both the pinned `gmp-with-cxx` runtime and development outputs. `otool -L` on cake's MPFR confirms the very same GMP runtime path. Several other GMP 6.3.0 builds exist on cake. Version and architecture alone do not identify `gmp.h`.
* The [MPFR](https://cache.nixos.org/kdi9q602pw91xw6kqr1bb2a19cysx449.narinfo) and [GMP](https://cache.nixos.org/6yynffqby3ldiks7rbaki0l6myxvnb1k.narinfo) cache records name these exact outputs and runtime references. Their cache-side `Deriver` fields differ from cake's local `.drv` names; the output paths agree. The script checks the SHA-256 of each header against the contents of those exact cached outputs.
* `mpfr.h` carries LGPL-3.0-or-later. Its bytes also match `src/mpfr.h` in the [4.2.2 source tarball](https://www.mpfr.org/mpfr-4.2.2/mpfr-4.2.2.tar.xz), SHA-256 `b67ba0383ef7e8a8563734e2e889ef5ec3c3b898a01d00fa0a6869ad81c6ce01`. Cake's GMP source pin is `gmp-6.3.0.tar.bz2`, SHA-256 `ac28211a7cfb609bae2e2c8d6058d66c8fe96434f740cf6fe2e47b000d1c20cb`. The installed `gmp.h` carries LGPL-3.0-or-later or GPL-2.0-or-later and contains configure-generated ABI declarations. A source template is not a substitute. No upstream headers are vendored.

## Nix shell and remote lanes

[tools/ilk-remote](../../../../tools/ilk-remote) builds `#ilk` and `#ilk.python` with command-local experimental flags on Darwin, then executes its payload in **Bash**, not `nix develop`. The [default dev shell](../../../../flake.nix) does not request either library's headers. The [repo lock](../../../../flake.lock) pins nixpkgs `0239e8531fa85b5e6c75eb4bac462c20a9aae230`. `nix shell --inputs-from path:"$PWD" 'nixpkgs#mpfr^dev' 'nixpkgs#gmp-with-cxx^dev'` can select outputs from that lock with `--extra-experimental-features 'nix-command flakes'` on the `nix` command. This requires checking the resulting store paths before claiming a runtime match; `nix shell` alone also does not supply Apple clang's include/link flags. Using exact store outputs and explicit compiler arguments avoids both dependencies.

Live build on cake: `tools/ilk-remote --lane nuclear-header-proof --no-merge cake -- bash nuclear/cases/D-Bd-cal-v1/header-bootstrap/build-cake.sh ./verify` returned 0. Both header hashes matched; `otool -L` identified the pinned MPFR and GMP runtime paths above. The daemon ignored the untrusted client's `require-sigs` option; the content checks succeeded independently. This verifies compilation and linkage, not a ground-state calculation or an audit of the primary solver.
