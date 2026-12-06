---
id: task-ilk-capability-based-platform-support
level: low
status: done
blocked_by: []
---

# Share ILK implementations across compatible devices

Find a practical way to ship one implementation per compatible platform and
feature set instead of one copy per chip. Review where the existing CPU and
device tiers share kernels, where OS/ABI or driver differences require a
small adapter, and where a distinct implementation is justified. Start with
the duplicated M1/M4 CPU kernels as a candidate.

Define tier requirements in terms of features the build and launcher can
check: architecture and ABI, CPU instruction support, or device API and
driver capabilities. Use chip IDs for discovery or quirks where needed.
Keep the C99 fallback when a requirement is missing or a native self-test
fails. Coordinate the tier vocabulary with the folder naming and platform
manifest tasks.

Report compatibility and evidence separately:

- **Expected compatible:** the platform and required features, and why an
  untested device or family is expected to qualify.
- **Tested on hardware:** the actual device, OS and relevant driver or
  runtime versions, checked build identity, commands, and results. An
  inventory probe or someone else's result does not count as an ILK run
  on that device.

Done when a representative shared tier serves more than one eligible device
without cloning its kernels, the fallback is demonstrated, and the support
report shows both categories without turning inferred compatibility into a
checker pass. Run the existing checks on available hosts and leave devices
that have not run them explicitly untested.

## Evidence (2026-12-06, `gold` M1 Air, `cake` M4 mini, `tosh` i7-7700K; branch `lane/capability`)

### What changed (commit `9d0899b`)

- **Review.** `impl/t8103` (M1, ELF) and `impl/t8132` (M4, Mach-O) were the same nine kernels. Only the symbol lines
  and prelude guards differed. Eight cells (bias, colscale, expneg, geglu, gelu, ln, rope, softmax) are plain
  ARMv8.0 NEON. Only `gemm` uses AMX.
- **Two capability tiers replace the two chip tiers:**
  - `impl/aarch64`: the eight NEON cells. It requires only AArch64, whose baseline includes Advanced SIMD, so it is
    matched by the machine name. ilk and the runner also read macOS's `arm64` as `aarch64`.
  - `impl/aarch64_amx`: `gemm`. It requires AMX in user space, which neither OS advertises, so a probe admits it.
    `_probe.c` runs gemm's instruction path (SET, LDZ, LDX, LDY, FMA32, STZ, CLR) in a child process and checks the
    resulting row.
- **ilk rule (generic).** A CPU tier holding `_probe.c` is a *feature tier*. It is used, first in the chain, where its
  probe exits 0. A compile error, a signal or a wrong answer leaves it out. `align` prints the verdict, and
  `--target` overrides it.
- **OS/ABI adapter.** `impl/aarch64/_abi.inc` defines `CELL`/`ENDCELL`. On macOS the unity build sets `ILK_MACHO`, and
  the cells take a leading underscore and no `.type`/`.size`. One source serves both OSes.
- **cap.** cap now counts AMX words by their encoding. The old text heuristic counted llvm-objdump's `<unknown>` for
  in-cell float tables, which inflated cake's counts. cap fails any AMX word in a tier whose name lacks `amx`.
- **Runner.** `bin/mayaz` adds the `aarch64` token on AArch64. On Apple silicon (macOS arm64, or an `apple,` device
  tree) it adds `aarch64_amx` as a discovery hint, and the native self-test confirms it.
- **Naming.** The folder-naming convention is unchanged. New labels: `apple-amx` and `neon`. So the next builds publish
  `linux-aarch64-apple-amx-neon` (id `linux-aarch64-aarch64_amx-aarch64`) and `macos-arm64-apple-amx-neon`
  (id `darwin-arm64-aarch64_amx-aarch64`). `RETIRED_LABELS` keeps `ilk migrate`'s names for folders built with t8103
  and t8132. `migrate --dry-run` gives the same seven names as before.
- **The same machine code.** Each new cell assembles with `gcc -march=armv8-a` to `.text` byte-identical to the old
  t8103 cell (all nine compared on gold).

### Expected compatible (inferred; no ILK run backs these)

| tier | requires | expected to qualify | why |
|---|---|---|---|
| `aarch64` | AArch64 (AAPCS64; ELF or Mach-O) | any AArch64 Linux or macOS machine: other Apple M-series parts, Cortex-A53 boards such as `renegade`, Graviton, Ampere | ARMv8.0 Advanced SIMD only (assembles with `-march=armv8-a`); leaf cells, no `x18`; ran correctly on an *emulated* Cortex-A53 (below) |
| `aarch64_amx` | AArch64 plus Apple AMX in user space | M1 to M4 family (M1/M2/M3/M4 and their Pro/Max/Ultra parts), under macOS or Asahi | they share AMX's user-space encoding. The probe decides on each machine, so a part without AMX falls back |
| not expected | — | non-Apple AArch64 for `aarch64_amx`; A-series iOS devices (no ILK run on iOS); chips after the M4 (unknown) | the probe fails (SIGILL, as under emulation) |

### Tested on hardware (ILK checker runs; build identity is the ledger hash per cell)

- **gold**: MacBook Air M1 (`apple,j313 apple,t8103`), Asahi Linux 7.3.0-7-1-ARCH, GCC 16.1.1, GNU as 2.46.0.
  Load average 1.4–2.9, shared and busy.
  - `ilk align`: `aarch64_amx (... used here; its probe passed)`, chain `aarch64_amx > aarch64 > c99`.
  - `ilk cap`: 9/9 PASS. gemm has 78 AMX words. Each of the other eight has 0.
  - `ilk check --col bias,colscale,geglu,ln,rope,softmax,gemm`: PASS on `aarch64` and `aarch64_amx`, and also on c99,
    agx and vulkan. Cell hashes: gemm/aarch64_amx `ac8e19fd56c0e336` (42 cases, worst −1.73e-4), ln `286d324c84a67dda`,
    rope `8b7958e89cb2c430`, softmax `d01da0a015693efd`, colscale `6b2ad852f5032c93`, geglu `e6c3a52a0a61af4a`,
    bias `7143d7796de88b25`.
  - `ilk check --col expneg,gelu,decide` (18 min 50 s, all tiers): `expneg/aarch64` `2279e4244ef8f2b2` PASS on
    1,118,743,637 cases. It is exhaustive: max rel 2.21e-7, 1.9 ulp, 0 NaN. `gelu/aarch64` `19541ced386abef2` PASS on
    4,278,190,083 cases, also exhaustive: max rel 6.81e-6, 0 NaN, the same figures t8103 recorded. `decide/c99`
    `56a448ce8b531bb9` PASS on 506 decisions (worst −9.11e-5), with its unit recorded for
    `linux-aarch64-aarch64_amx-aarch64` (`3ad3d4259d97bd8b`). Every column of the new chain therefore has a PASS on gold.
    `ilk.py` was edited after this run started (align and test only), so that unit is already stale for `build`.
  - `routing_test.py`: 149 ok, 0 failed. These are the published (t8103-era) folders; the runner's new tokens still
    match and self-test them.
  - `test_ilk.py`: 13 tests OK, including the new `FeatureTiers` cases: a passing probe goes first, and a probe that
    exits 3, traps or fails to compile is left out. `--target` skips probes.
- **cake**: Mac mini M4 (`t8132`), macOS 27.0.1 (Darwin 27.0.0), Apple clang 21.0.0. Load average 1.2–1.6, with
  a benchmarking agent running.
  - Chain `aarch64_amx > aarch64 > c99`; the probe passed. `nm` shows `_ilk_gemm` = `_ilk_gemm__aarch64_amx` and
    `_ilk_bias` = `_ilk_bias__aarch64`, from the same sources as gold.
  - `ilk cap`: 9/9 PASS. AMX words: 78 for gemm, 0 for each of the others.
  - `ilk check --col bias,colscale,geglu,ln,rope,softmax,gemm`: PASS on `aarch64` and `aarch64_amx` (and c99 and
    metal). Hashes: gemm/aarch64_amx `ff2ff758e498020e` (42 cases, worst −1.73e-4), ln `74ad84b1d02f91a9`, rope
    `8faa5007847fe82d`, softmax `6e501c596dfd8dc2`, colscale `47b1c2f80a8d1e89`, geglu `f0fd03a90024f01c`, bias
    `7d2af6b08c943437`.
  - `ilk check --col decide`: PASS, 506 decisions (golden 22, golden-poisoned 22, pairs 462), worst excess −9.11e-5.
    The binding runs every shared cell, and the unit is recorded for `darwin-arm64-aarch64_amx-aarch64`.
  - `routing_test.py`: 142 ok, 0 failed (published `darwin-arm64*` folders). `bin/mayaz platforms`: both match and
    self-test ok. `test_ilk.py`: OK under Python 3.9.6 and the venv.
  - Not run on cake: the exhaustive `expneg` and `gelu` sweeps, to spare the benchmarking agent. Their code is the
    same bytes as gold's, but a gold pass is not a cake pass.
- **tosh**: i7-7700K, Linux 7.3.6-11-omarchy, GCC 16.2.1. `align`: `aarch64_amx (... its probe failed (exit 1))`,
  chain `x86_64_v3 > c99` (unchanged). `test_ilk.py` OK.

### The fallback, demonstrated

- **Probe.** It exits 0 natively on gold and cake. On gold, under `qemu-aarch64-static -cpu cortex-a53` and under
  `-cpu max`, it dies with SIGILL (rc 132). On tosh it exits 1, because the file builds only a `return 1` off
  AArch64. A copy that checks the wrong row exits 1 with `amx probe: z[0][0] = 1.5, want 2`.
- **Library.** These are one golden decision (synthetic/000) through the CPU libraries built for three chains
  (scratch builds; nothing published):

  | library (chain) | gold M1, native | emulated Cortex-A53 (qemu 11.1.3, on gold) |
  |---|---|---|
  | `aarch64_amx > aarch64 > c99` | max \|dlogit\| 3.34e-6 | SIGILL (rc 132), at the AMX gemm |
  | `aarch64 > c99` (AMX missing: gemm from c99) | 2.38e-6 | 2.38e-6, argmax agrees |
  | `c99` | 3.34e-6 | 3.34e-6, argmax agrees |

  So without AMX the build drops to the NEON tier plus the c99 gemm, and without that to c99. Emulation is not
  hardware: the A53 row shows ARMv8.0 cleanliness, not a renegade pass.
- **Runner.** A folder whose self-test fails is skipped for the next candidate (existing behavior, covered by
  routing_test). A new `apple-amx-neon` folder names two host names, so it outranks a `neon` or `generic` folder
  and falls back to them.

### Other tiers (review, not changed here)

- `vulkan` copies 12 of `agx`'s 13 GLSL kernels and their grid files. They differ only in the header comment and
  `ilk_<tier>.h`. `gemm.comp` (agx uses cooperative matrices), the runtimes and the drivers really differ. This is
  the next candidate, using the same pattern: one GLSL kernel set gated by device capability (cooperative matrix
  support), with agx overriding `gemm`. Not touched here: another lane owns `impl/agx`.
- `metal` is MSL and `x86_64_v3` is another ISA, so separate implementations are justified there.

### Remaining before `done` (needs the full check and build this lane may not run)

```sh
cd proto
../ilk/ilk.py check mayaz.ilk && ../ilk/ilk.py build mayaz.ilk     # gold: publishes linux-aarch64-apple-amx-neon
../ilk/ilk.py check mayaz.ilk && ../ilk/ilk.py build mayaz.ilk     # cake: publishes macos-arm64-apple-amx-neon (incl. exhaustive expneg/gelu)
.venv-ref/bin/python ../ilk/routing_test.py mayaz.ilk           # both: the new folders route and self-test
bin/mayaz platforms                                          # both: the new folder is picked
```

Then remove `bin/linux-aarch64-t8103`, `bin/linux-aarch64-cpu-t8103` and `bin/darwin-arm64-t8132` (or their migrated
names). `build` removes only same-id folders, and the ids changed. After that, old `MAYAZ_PLATFORM=…-t8103` values
no longer resolve; use the folder name or the new id. Leave the M2, M3, Pro/Max/Ultra parts and AArch64 boards
untested until an ILK check runs on them.

## Re-check on cake and tosh (2026-12-06, branch `lane/recheck-remote`)

Evidence: [the re-check log](../log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-06-0346-recheck-cake-tosh-after-share-extract-opus-5.5.md). In short:
- cake (M4, macOS, through `nix run .#ilk`): common 16 and mayaz 39 PASS, cap 9/9.
- tosh (i7-7700K + GTX 1080): common 15 and mayaz 34 PASS, cap 5/5 x86_64_v3.
- Published: `macos-arm64-apple-amx-neon`, `macos-arm64-generic`, `linux-x86_64-x86-64-v3` and `linux-x86_64-generic`.
- routing_test: 0 failed on cake, tosh and gold.
- The chip-tier and pre-manifest folders are removed, except gold's legacy `linux-aarch64`.

**Done.** The shared `aarch64` and `aarch64_amx` tiers are checked on hardware on two devices:
- gold: M1, Linux
- cake: M4, macOS, now including the exhaustive expneg and gelu sweeps (1.9 ulp and 110.7 ulp, 0 NaN)

Both are published from the same sources. The chip-tier folders (`linux-aarch64-t8103`, `linux-aarch64-cpu-t8103`,
`darwin-arm64-t8132`) are removed. The C99 fallback is the generic folder on each host. Untested devices stay as
listed under *Expected compatible*.
