# bin: pre-built binaries, one folder per platform, and the runner

`ilk build` publishes here, from checked cells only, and nothing else writes here.

- **The runner, `mayaz`, picks a folder:**
  - **Match:** the folder's os and arch must be this machine's, and each of its host names must appear in the
    machine's identity: the device tree's compatible strings with the vendor dropped (`t8103`; on macOS, the
    `arm-io` node read through `ioreg`: `t8132`), on x86-64 the psABI levels the CPU meets (`x86_64_v3`, from the
    flags in `/proc/cpuinfo`), on AArch64 `aarch64` (macOS's `arm64` too) and, on Apple silicon, `aarch64_amx`, and
    the machine (`uname -m`). `aarch64_amx` is a hint: ilk admits that tier by running its probe, and here the
    self-test confirms it, so a Mac or Asahi machine without user-space AMX falls through to the next folder.
  - **Order:** the most specific match goes first; among equals, the one that routes more engines.
  - **Self-test:** the pick must pass `bench selftest`, one golden decision against onnxruntime. The verdict is cached
    per kernel. An M1 whose kernel lacks AMX therefore falls back to the portable folder instead of crashing.
  - **Engines:** every other engine the manifest routes (`gpu`, `auto`, `npu`, …) is offered to the demos (in
    `MAYAZ_ENGINES`) only if its library is in the folder and the self-test that admits it passes, on the tier its
    route names (`bench selftest gpu` admits `gpu` and `auto`, which share the GPU handle; `bench selftest npu`, at the
    NPU's fp16 tolerance, admits `npu`). Each runs in a child process, so even a driver that aborts can't take the
    runner down. `bin/mayaz routes` shows each engine's tier, library, driver and verdict.
  - **Overrides:** `MAYAZ_PLATFORM=<folder>` forces a folder. Its platform id works too (`linux-aarch64-t8103`, the
    folder's name before the manifest), so old values keep working. `bin/mayaz platforms` shows every verdict.
- **A folder is named `<os>-<arch>-<CPU build>`:** `macos` for Darwin, then each CPU tier's label from the first line
  of its README (`# aarch64_amx: the Apple AMX tier` gives `apple-amx`), or `generic` for the portable c99 build. Its platform
  id stays `<os>-<arch>` plus the CPU tiers. Driver evidence in `ledger.json`, `ilk merge` and `MAYAZ_PLATFORM` all
  key on that id, so renaming a folder never moves evidence.

  | folder | platform id | what it holds |
  |---|---|---|
  | `linux-aarch64-apple-amx-neon` | `linux-aarch64-aarch64_amx-aarch64` | the AMX gemm and the NEON cells over c99, and the agx GPU library (Asahi Vulkan); checked on an M1 Air (gold) |
  | `linux-aarch64` | `linux-aarch64` | the portable c99 build for any aarch64 Linux, and the agx library; published before platform.toml (a `PLATFORM` folder from an older unit) until gold runs `ilk build --target c99`, which publishes `linux-aarch64-generic` and removes it |
  | `macos-arm64-apple-amx-neon` | `darwin-arm64-aarch64_amx-aarch64` | the AMX gemm and the NEON cells over c99, the metal GPU library, and the ane library (the encoder on the Neural Engine through Core ML); checked on an M4 mini (cake) |
  | `macos-arm64-generic` | `darwin-arm64` | the portable c99 build for any Apple silicon Mac, and the metal and ane libraries |
  | `linux-x86_64-x86-64-v3` | `linux-x86_64-x86_64_v3` | the x86-64-v3 tier (AVX2 and FMA) over c99, and the vulkan GPU library (any Vulkan 1.2 GPU; checked on a GTX 1080, tosh) |
  | `linux-x86_64-generic` | `linux-x86_64` | the portable c99 build for any x86-64 Linux, and the vulkan library |

  The chip tiers `impl/t8103` and `impl/t8132` (one copy of the same kernels per chip) were replaced by `aarch64`
  (NEON cells; any AArch64) and `aarch64_amx` (the AMX gemm; admitted by its probe), so their folders
  (`linux-aarch64-t8103`, `linux-aarch64-cpu-t8103`, `darwin-arm64-t8132`) are gone, and `MAYAZ_PLATFORM` values
  naming those ids no longer resolve: use the folder name or the new id. `ilk build --target aarch64` would publish
  `linux-aarch64-neon` for AArch64 machines without AMX.

  Folders published before `platform.toml` still carry their platform id as their name and hold a `PLATFORM` file.
  The runner and `mayaz_ctypes.py` still read those. Each such folder keeps its own `bench`, which reads `PLATFORM`; a `bench` built from today's `bench.c` refuses a folder without a manifest. `ilk migrate proto/mayaz.ilk`
  adds the manifest and renames the folder without touching a binary (`--dry-run` shows the plan). `ilk build`
  publishes the new layout and removes the old folder that had the same id.
- **A folder holds:**
  - `libmayaz.so` (`.dylib` on macOS): the CPU engine, and the model handle every engine uses
  - `libmayaz_<tier>.<gpu|npu>.so` or `.dylib`: a device tier's library, named for its tier and the kind of engine
    it serves (`libmayaz_agx.gpu.so`, `libmayaz_metal.gpu.dylib`, `libmayaz_ane.npu.dylib`). It links `libmayaz` and
    is loaded only by its engines. Where two tiers can drive one GPU (agx and vulkan on the M1), the first in name
    order that passed holds the binding, and only its library ships.
  - `bench`, built from `demo/bench.c`
  - `platform.toml`, the manifest: TOML that `tomllib` reads, in a subset the runner's awk and `bench.c` also read
    (`[table]` headers, then one-line `key = value`s):
    - `[host]`: `os`, `arch`, `names` (the CPU tiers a host's identity must include), and the oldest `glibc` or
      `macos` the binaries need
    - `[engine.<name>]`: the route. It names the library and the driver symbol, the tier bound behind the driver,
      the handle kind and its open, close and poison calls, the engine whose self-test admits this one, and the golden
      tolerance. `ilk build` derives these from the binding and the spec's driver signatures (`decide_<engine>`; a
      handle parameter's name sets its kind), never from tier names or their order. It also checks that each symbol
      is defined in the library named, not just reachable through it.
    - `[provenance]`: the unit hash its driver evidence pins, the binding, the toolchain, when it was built
    - `[sha256]`: every file
- **Routing has one reader per language.** The `ROUTING RESOLVER` sections of `bin/mayaz` (sh), `demo/bench.c` (C)
  and `../mayaz_ctypes.py` (Python) are the only code that reads a manifest or names a library, a device driver or a
  handle call. Every `ilk` command lints for it, and `ilk/routing_test.py proto/mayaz.ilk` checks every engine through
  every reader on this host's published folders. It also runs the wrong routes, which must refuse: a dummy tier
  that sorts first, a missing library, an unknown engine, and a handle passed across engines.

**To add a platform:** check and publish on that machine, then bring its folder and its evidence home (from the
repository root; `ilk` is `nix run .#ilk --`, an installed `ilk`, or `python3 ilk/ilk.py` in the NumPy environment):
```sh
ilk check proto/mayaz.ilk && ilk build proto/mayaz.ilk     # there; or with --target T
ilk merge proto/mayaz.ilk /path/to/its/ledger.json           # here, after copying bin/<folder>/ back
```
Each platform's records are keyed by its os and arch. That is how `darwin-arm64` evidence (checked on an M4 mini)
and `linux-x86_64` evidence (checked on tosh, an i7-7700K with a GTX 1080) sit beside `linux-aarch64` evidence,
checked on an M1 Air. `merge` chooses one record at a time (the rule: [ilk/ledgermerge.py](../../../ilk/ledgermerge.py)).
It recomputes each record's hash for its own platform and toolchain pin, as `ilk status` does, and runs nothing. A
record valid for the files here beats a stale one, and between two valid ones the newer wins. So a ledger that began
as a copy of another machine's can't put its stale records back over fresher ones, and merging one twice changes
nothing. A record it can't judge here keeps this ledger's record, is reported, and makes `merge` exit 1. The same
rule is `proto/ledger.json`'s git merge driver.

**When the identity changes.** Any edit to `ilk/ilk.py` at the repository root (or `proto/ref/spec.py`, the golden data or the toolchain)
changes every cell hash and unit, so the ledger's records no longer match and `build` refuses until each
platform is checked again: run `check` then `build` on every machine, then `merge` each ledger here, as above.
Folders already in `bin/` keep working; their manifest names the unit they were published from. Since the unit
identity version 2, a tier's own docs (`impl/<tier>/*.md`, `*.txt`) that no source includes are not part of the
unit, so editing a README under `impl/` no longer stales a passing check.
A build is only as portable as its flags and its C library. The flags carry no `-march`, and the manifest names the
oldest glibc the binaries need.
