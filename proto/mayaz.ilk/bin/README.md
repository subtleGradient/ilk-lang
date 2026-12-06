# bin: pre-built binaries, one folder per platform, and the runner

`ilk build` publishes here, from checked cells only, and nothing else writes here.

- **The runner, `mayaz`, picks a folder:**
  - **Match:** the folder's os and arch must be this machine's, and each of its host names must appear in the
    machine's identity: the device tree's compatible strings with the vendor dropped (`t8103`; on macOS, the
    `arm-io` node read through `ioreg`: `t8132`), on x86-64 the psABI levels the CPU meets (`x86_64_v3`, from the
    flags in `/proc/cpuinfo`), and the machine (`uname -m`).
  - **Order:** the most specific match goes first.
  - **Self-test:** the pick must pass `bench selftest`, one golden decision against onnxruntime. The verdict is cached
    per kernel. An M1 whose kernel lacks AMX therefore falls back to the portable folder instead of crashing.
  - **GPU and NPU:** the folder's GPU tier is offered (as `MAYAZ_GPU`) only if `bench selftest gpu` also passes, and
    its NPU tier (as `MAYAZ_NPU`) only if `bench selftest npu` passes at the NPU's fp16 tolerance. Each runs in a child
    process, so even a driver that aborts can't take the runner down. Which tier serves an engine is
    `bench route gpu|npu`: the one device library that exports that engine's driver, whatever the order of `devices=`.
  - **Overrides:** `MAYAZ_PLATFORM=<folder>` forces a folder; `bin/mayaz platforms` shows every verdict.
- **A folder is named `<os>-<arch>`, then the CPU tiers it binds:**
  - `linux-aarch64-t8103`: the M1 tier (NEON and AMX) over c99, and the agx GPU library (Asahi Vulkan)
  - `linux-aarch64`: the portable c99 build for any aarch64 Linux (`ilk build --target c99`), and the agx library
  - `darwin-arm64-t8132`: the M4 tier (NEON and AMX) over c99 on macOS, the metal GPU library, and the ane library
    (the encoder on the Neural Engine through Core ML)
  - `darwin-arm64`: the portable c99 build for any Apple silicon Mac, and the metal library
  - `linux-x86_64-x86_64_v3`: the x86-64-v3 tier (AVX2 and FMA) over c99, and the vulkan GPU library (any Vulkan
    1.2 GPU; checked on a GTX 1080)
  - `linux-x86_64`: the portable c99 build for any x86-64 Linux, and the vulkan library
- **A folder holds:**
  - `libmayaz.so` (`.dylib` on macOS)
  - `libmayaz_<gpu tier>.so` or `.dylib`: the GPU tier the drivers are bound to, loaded only by the GPU engines; it
    links `libmayaz`. Where two tiers run on one GPU (agx and vulkan on the M1), the first in name order that passed
    holds the binding, and only its library ships.
  - `libmayaz_ane.dylib` (macOS with a Neural Engine): the NPU engine, `decide_npu`. It carries the encoder's Core ML
    graph without weights; `mayaz_npu_open` writes them from the weights file and compiles the graph once into
    `~/Library/Caches/mayaz-ane/`.
  - `bench`, built from `demo/bench.c`
  - `PLATFORM`: the first block is what the runner reads (`os`, `arch`, `host`, `devices`, the oldest `glibc` it
    needs, or on macOS the oldest `macos`). Then where it came from: the unit hash its driver evidence pins, the
    binding, the toolchain, and the sha256 of every file.

**To add a platform:** check and publish on that machine, then bring its folder and its evidence home:
```sh
ilk/ilk.py check mayaz.ilk && ilk/ilk.py build mayaz.ilk     # there; or with --target T
ilk/ilk.py merge mayaz.ilk /path/to/its/ledger.json           # here, after copying bin/<platform>/ back
```
Each platform's records are keyed by its os and arch, so `merge` takes the other machine's records for its own
platforms and never touches this machine's. That is how `darwin-arm64` evidence (checked on an M4 mini) and
`linux-x86_64` evidence (checked on tosh, an i7-7700K with a GTX 1080) sit beside `linux-aarch64` evidence, checked
on an M1 Air. It takes a platform's records only when they were checked more recently than the ones already here
(the newest `checked` time on each side), and says which platforms it skipped: a ledger that began as a copy of
another machine's still holds that copy's records, and merging it must not put them back over fresher ones. Merge
each machine's ledger in any order; merging one twice changes nothing. The rule trusts the machines' clocks.

**When the identity changes.** Any edit to `ilk/ilk.py` (or `ref/spec.py`, the golden data or the toolchain)
changes every cell hash and unit, so the ledger's records no longer match and `build` refuses until each
platform is checked again: run `check` then `build` on every machine, then `merge` each ledger here, as above.
Folders already in `bin/` keep working; their `PLATFORM` names the unit they were published from. Since the unit
identity version 2, a tier's own docs (`impl/<tier>/*.md`, `*.txt`) that no source includes are not part of the
unit, so editing a README under `impl/` no longer stales a passing check.
A build is only as portable as its flags and its C library. The flags carry no `-march`, and `PLATFORM` names the
oldest glibc the binaries need.
