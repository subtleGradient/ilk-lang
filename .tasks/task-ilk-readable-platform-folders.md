---
id: task-ilk-readable-platform-folders
level: low
status: done
blocked_by: []
---

# Give published ILK platform folders readable names

Rename the published folders under `bin/<platform>/` so a directory listing
shows the target at a glance and sorts related builds together. Start with
`<os>-<arch>-`, followed by a recognizable vendor and CPU model or family.
Use `generic` for an architecture-wide C99 build. For example:

```text
linux-aarch64-apple-m1
linux-aarch64-generic
linux-x86_64-intel-i7-7700k
macos-arm64-apple-m4
macos-arm64-generic
```

Keep hardware IDs such as `t8103` and `t8132` in host matching and tier
metadata. Folder names are for browsing; the `PLATFORM` manifest and native
self-tests still determine compatibility and fallback. Make names stable
and unique for distinct builds on the same OS and architecture.

Done when `ilk build` publishes under the new convention, the runner lists
and selects the renamed builds and still falls back to C99, and existing
published builds and explicit `MAYAZ_PLATFORM` values have a compatibility
or migration path. Check that `check`, `build`, and ledger `merge` agree on
the platform identity without applying old evidence to a different binding.
Update the [platform README](../proto/mayaz.ilk/bin/README.md) and live
examples that use the old paths.

## The naming convention (decided 2026-12-06, shared with the readable folders and bin/impl naming tasks)

- **One folder per CPU build, named for browsing:** `bin/<os>-<arch>-<CPU build>`.
  - `<os>` is `linux` or `macos` (Darwin). `<CPU build>` joins each bound CPU tier's label, or is `generic` for the
    portable c99 build. A tier's label is the first line of its README (`# t8103: the Apple M1 tier` gives
    `apple-m1`). Examples: `linux-aarch64-apple-m1`, `linux-aarch64-generic`, `macos-arm64-apple-m4`,
    `macos-arm64-generic`, `linux-x86_64-x86-64-v3`, `linux-x86_64-generic`.
  - The folder still bundles one CPU base with the device libraries that link it (`$ORIGIN` or `@loader_path`), so a
    GPU or NPU engine always finds its compatible CPU base. Engines are not split into folders.
- **Platform identity is unchanged:** `<os>-<arch>` plus the CPU tier names (`linux-aarch64-t8103`). It is stored
  as `id` in `platform.toml`. Ledger `units`, `ilk merge` (keyed by os-arch) and `MAYAZ_PLATFORM` all use the id, so
  a rename moves no evidence. Old `MAYAZ_PLATFORM` values still resolve by id.
- **Device libraries name their tier and engine kind:** `lib<NAME>_<tier>.<gpu|npu>.so|.dylib`
  (`libmayaz_agx.gpu.so`, `libmayaz_metal.gpu.dylib`, `libmayaz_ane.npu.dylib`). The kind is the handle kind of the
  drivers bound to the tier. The CPU library stays `libmayaz.so|.dylib`, because `bench` and the device libraries
  link it by name. Nothing links a device library by name; the manifest names it for every consumer.
- **`impl/` tier names stay as they are** (`t8103`, `agx`, `ane`, ...). They are cell symbols (`ilk_gemm__t8103`),
  ledger keys and spec tier markers, so renaming them would invalidate every PASS for no routing gain. A listing
  reads the source tier from the library name and the readable CPU label from the folder name. The README heading
  links the two.
- **Collisions:** `ilk build` refuses to overwrite a folder that holds a different id. `ilk migrate` gives the clean
  name to the full build and a suffix to strays (`linux-aarch64-cpu-t8103` becomes `linux-aarch64-apple-m1-cpu`).

## Evidence (2026-12-06, `gold`; branch `lane/platform-routing`)

- **Implemented in `ilk build`:** `platform_folder()` and `folder_name()`, and the same-id cleanup. The runner
  (`MAYAZ_PLATFORM` by folder name or id; ties broken by engine count) and `ilk migrate` follow the convention, and
  the bin README documents it.
- On gold, a scratch `ilk build` published `linux-aarch64-apple-m1/` (id `linux-aarch64-t8103`) and removed the old
  `linux-aarch64-t8103/`. The runner picked it, falls back by the same self-test rule, and resolved
  `MAYAZ_PLATFORM=linux-aarch64-t8103` to it.
- `ilk migrate --dry-run` on the seven published folders gives: `macos-arm64-apple-m4`, `macos-arm64-generic`,
  `linux-aarch64-apple-m1`, `linux-aarch64-generic`, `linux-aarch64-apple-m1-cpu`, `linux-x86_64-x86-64-v3` and
  `linux-x86_64-generic`.
- **Identity agreement:** `check` records units under `platform_name()` (the id), `build` gates on the same key, and
  `merge` is keyed by os-arch. None of these changed, so no evidence moves to a different binding.

Remaining, on each host after the coordinator merges (needs the full check this lane may not run):

```sh
cd proto
../ilk/ilk.py check mayaz.ilk && ../ilk/ilk.py build mayaz.ilk                       # gold, cake, tosh
../ilk/ilk.py check --target c99 mayaz.ilk && ../ilk/ilk.py build --target c99 mayaz.ilk   # the generic folders
../ilk/ilk.py merge mayaz.ilk /path/to/other/ledger.json                         # bring evidence home, as before
.venv-ref/bin/python ../ilk/routing_test.py mayaz.ilk                             # republished folders: the runner and resolvers
```

Until then, `../ilk/ilk.py migrate mayaz.ilk` on master gives every published folder its readable name and manifest
without rebuilding (dry run: `--dry-run`). Its device libraries keep their old names until the next `build`.
Leftover `linux-aarch64-cpu-t8103` becomes `linux-aarch64-apple-m1-cpu`; delete it if it is no longer wanted.
Also refresh the live examples in `impl/*/README.md` (`libmayaz_agx.so` becomes `libmayaz_agx.gpu.so`) once
inert docs leave the unit hash.

## Re-check on cake and tosh (2026-12-06, branch `lane/recheck-remote`)

Evidence: [the re-check log](../log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-06-0346-recheck-cake-tosh-after-share-extract-opus-5.5.md). In short:
- cake (M4, macOS, through `nix run .#ilk`): common 16 and mayaz 39 PASS, cap 9/9.
- tosh (i7-7700K + GTX 1080): common 15 and mayaz 34 PASS, cap 5/5 x86_64_v3.
- Published: `macos-arm64-apple-amx-neon`, `macos-arm64-generic`, `linux-x86_64-x86-64-v3` and `linux-x86_64-generic`.
- routing_test: 0 failed on cake, tosh and gold.
- The chip-tier and pre-manifest folders are removed, except gold's legacy `linux-aarch64`.

**Done.** `ilk build` publishes the readable names on all three hosts. The runner lists and picks them, and the
generic folders match and self-test as the fallback. Old ids keep a path: the legacy `linux-aarch64` folder
(`PLATFORM`) is still read, and `ilk migrate` remains. The ledger units match each manifest's id. The one leftover
is gold's `linux-aarch64`. `ilk check --target c99` then `build --target c99` on gold replaces it with
`linux-aarch64-generic`.
