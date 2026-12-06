---
id: task-ilk-repo-layout-and-nix
level: low
status: in-progress
blocked_by: []
---

# Put the ILK toolchain in a predictable layout and expose it through Nix

Give the reusable tool a clear home, such as a top-level `ilk/` for the CLI
and its build, check, and migration code. Keep the Mayaz package and its
fixtures and demos together as an example under `proto/`. Put build-time
dependencies with the code that owns them, and keep scratch output,
published binaries, and checker evidence easy to tell apart. Update the
paths in scripts and docs that depend on the current `proto/ilk/` layout.

Add a root `flake.nix` with locked inputs and expose `ilk` as both the
default app and a named package. `nix run . -- <args>` and
`nix run .#ilk -- <args>` should run the CLI; `nix profile install .#ilk`
should make `ilk` available on PATH. Supply the CLI's Python and NumPy
dependencies without relying on `proto/.venv-ref`, and make the native
compiler and backend dependencies explicit for the targets that use them.

Done when a fresh checkout can run `nix run .#ilk -- align proto/mayaz.ilk`
and invoke the installed `ilk` from outside the checkout against an explicit
package path. Verify `check` and `build` on the applicable Linux and macOS
hosts, with scratch output, evidence, and published binaries going to
writable project locations outside the Nix store. Update the root README
with the layout and commands.

## Evidence (2026-12-06, gold and cake)

Layout (commit 9456192, `git mv`, so renames are detected):

- `proto/ilk/` → `ilk/` (ilk.py, bud, lawfast, lawprof, migrate01, routing_test, tests). The Vulkan headers ilk
  compiles device tiers against moved with it: `proto/third_party/vulkan-headers-1.4.363/` →
  `ilk/third_party/`. `proto/third_party/huggingface-tokenizers-0.2.0/` stays: the web page owns it.
- ilk no longer reads anything beside itself except its own source and headers. The package's executable spec
  (`ref/spec.py`) and `.venv-coreml` resolve from the package root `PKG/..` (`ilk.ROOT`, set by `parse`);
  a package with no `ref/spec.py` gets an empty spec in its checker identity and `spec = None` in the law
  namespace. `routing_test.py` takes the Mayaz root from `PKG/..`. Scratch (`PKG/../build/`), evidence
  (`PKG/../ledger.json`) and published binaries (`PKG/bin/`) were already beside the package and are unchanged.
- The routing lint no longer skips an `ilk` folder in the package root (the tool is not there).
- This edits the glossing-checker region (one line in `law_namespace`), so cell hashes change. Master's ledger was
  already fully stale on gold (0 fresh / 44 stale for linux-aarch64 before this change, after fccf77e).
- Paths updated: [README](../README.md) (layout + commands), [`AGENTS.md`](../AGENTS.md), [`proto/mayaz.ilk/bin/README.md`](../proto/mayaz.ilk/bin/README.md), `bin/mayaz` and
  `demo/bench.c` messages (`ilk check|build|migrate PKG`), impl/agx and impl/vulkan READMEs,
  `proto/probes/vk_probe.c`, `proto/counsel/counsel_common.py`, `proto/mayaz.ilk/web/build.py` (one line:
  `PKG.parent.parent / "ilk"`), and the command recipes in the in-progress tasks (`cd proto` → `../ilk/ilk.py`;
  omnik rsync now sends `ilk proto`). Done tasks and `log/` keep their historical paths.

Nix (commit d5ef272): root `flake.nix` + `flake.lock` (nixpkgs-unstable 0239e85, 2026-12-01). `packages.{ilk,default}`,
`apps.{ilk,default}`, `devShells.default`, for aarch64/x86_64 Linux and Darwin. Only `./ilk` goes into the
package (`$out/libexec/ilk`), wrapped with Python 3.14 + numpy, scipy, onnx (spec.py imports it), tokenizers and
pyyaml (the Mayaz renderer). Linux adds gcc, binutils (as, objdump for `cap`) and shaderc (glslc) at the END of
PATH, so a host toolchain wins and published binaries do not point into the store; the Vulkan loader/driver stay
the host's. macOS uses Apple's CLT for CPU/Metal/Core ML (coremltools Python as before).

Verified on gold (Linux aarch64, M1, no Nix), `proto/.venv-ref` Python, from the repo root:
- `python3 ilk/ilk.py align proto/mayaz.ilk`: aligned (chain aarch64_amx > aarch64 > c99; devices agx, vulkan).
- `python3 ilk/test_ilk.py`: 14 OK; `ilk/test_check.py`: 7 OK.
- From `/tmp`, absolute paths: `ilk/ilk.py check …/proto/mayaz.ilk --col colscale`: PASS aarch64, c99, agx,
  vulkan (4.8 s; ledger written to `proto/ledger.json`, then reverted, not committed).
- `ilk/routing_test.py proto/mayaz.ilk`: 0 failed (incl. "legacy: today's bench refuses …, naming the
  migration" with the new bench.c message). `proto/mayaz.ilk/bin/mayaz platforms`: linux-aarch64,
  -t8103, -cpu-t8103 self-test ok. `web/build.py` still imports ilk and builds.

Verified on cake (macOS 27, M4, Nix 2.30), a fresh clone of this branch (clean tree, lock committed):
- `nix run .#ilk -- align proto/mayaz.ilk` and `nix run . -- align proto/mayaz.ilk`: aligned (metal device).
- `nix profile install --profile /tmp/ilk-profile .#ilk` (alias of `add`), then from `/`:
  `ilk align ~/scratch-repo-layout/proto/mayaz.ilk`: aligned.
- From `/tmp`, installed `ilk check <abs>/proto/mayaz.ilk --col colscale`: PASS aarch64, c99, metal (11 s);
  evidence went to the clone's `proto/ledger.json`, scratch to `proto/build/`, nothing to the store.
- Installed `ilk build <abs>/proto/mayaz.ilk`: refuses ("no checked cell for decide…": the ledger is stale,
  no full check run) without writing.
- `nix develop -c python ilk/test_check.py` 7 OK, `test_ilk.py` 14 OK, `ilk/routing_test.py proto/mayaz.ilk`
  0 failed; `bin/mayaz platforms`: darwin-arm64 and darwin-arm64-t8132 self-test ok.
- Scratch clone, bundle and throwaway profile removed afterwards (store paths remain until lila's next GC).

## Remaining before `done`

- Linux `nix run`/`nix profile install` is unverified: gold and tosh have no Nix (not installed, per the lane
  rules). Needs a Linux host with Nix, or approval to install it. Watch for a host-gcc-built library loaded into
  the Nix Python (newer host glibc symbols than nixpkgs' glibc) — the reason the Nix gcc is only a fallback.
- Full `check` + `build` through the Nix `ilk` on gold, cake and tosh (skipped here by the lane's speed rule; the
  ledger is stale anyway). The Nix Python (3.14, numpy/scipy from nixpkgs) differs from `.venv-ref` (3.12), so
  exhaustive memo keys differ; cell hashes do not depend on the Python.

## Re-check on cake and tosh (2026-12-06, branch `lane/recheck-remote`)

Evidence: [the re-check log](../log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-06-0346-recheck-cake-tosh-after-share-extract-opus-5.5.md). In short:
- cake (M4, macOS, through `nix run .#ilk`): common 16 and mayaz 39 PASS, cap 9/9.
- tosh (i7-7700K + GTX 1080): common 15 and mayaz 34 PASS, cap 5/5 x86_64_v3.
- Published: `macos-arm64-apple-amx-neon`, `macos-arm64-generic`, `linux-x86_64-x86-64-v3` and `linux-x86_64-generic`.
- routing_test: 0 failed on cake, tosh and gold.
- The chip-tier and pre-manifest folders are removed, except gold's legacy `linux-aarch64`.

**Still in progress; one gap left: Linux Nix.** The full `check` and `build` through the Nix `ilk` now pass on
cake (Python 3.14 from nixpkgs). Gold and tosh ran the same check and build with `proto/.venv-ref`, because
neither has Nix. Scratch, evidence and binaries went to the clone (`proto/build`, `proto/ledger.json`,
`proto/mayaz.ilk/bin`), not to the store. Still needed: a Linux host with Nix, or approval to install it there,
for `nix run .#ilk` and `nix profile install`.
