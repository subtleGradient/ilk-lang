---
id: task-ilk-align-bin-impl-naming
level: low
status: done
blocked_by: []
---

# Match published binary names to implementation tiers

Give `impl/` subfolders and published `bin/` artifacts the same tier names
and use `.cpu`, `.gpu`, and `.npu` to show the execution engine at a glance.
Keep the OS and architecture first in `bin/` names so related releases sort
together. For example, `impl/apple-m1.cpu` could publish to
`bin/linux-aarch64-apple-m1.cpu`. Where a build is host-specific, put the
host before the device tier, such as `linux-aarch64-apple-m1-asahi-vulkan.gpu`
for `impl/asahi-vulkan.gpu`. Use the actual tier name so multiple backends
for one host are distinguishable.

Coordinate the final convention and migration with the readable platform
folders task so there is just one rename. Today's publish folder bundles
CPU and device libraries; decide how the engine-specific artifacts are
grouped or linked so a GPU or NPU build still finds its compatible CPU base.

Done when a listing makes the source tier and engine obvious, the build and
runner agree on the names, and host matching, engine selection, C99 fallback,
and checked build identity still work. Verify existing published bundles and
explicit platform overrides have a compatibility or migration path.

The convention is recorded in
[the readable platform folders task](task-ilk-readable-platform-folders.md#the-naming-convention-decided-2026-12-06-shared-with-the-readable-folders-and-binimpl-naming-tasks).
In short: one folder per CPU build, `<os>-<arch>-<cpu label>`. Device libraries are `lib<NAME>_<tier>.<gpu|npu>`, so
the source tier and the engine kind show in a listing. `impl/` tier names are unchanged, because they are cell
symbols and ledger keys.

## Evidence (2026-12-06, `gold`; branch `lane/platform-routing`)

- `ilk build` publishes device libraries as `lib<NAME>_<tier>.<kind>`, where the kind is the handle kind of the
  drivers bound to that tier (`device_class`). The manifest's routes name them, so no consumer guesses a file name.
  A scratch build on gold produced `libmayaz_agx.gpu.so`, and the routing test's fixtures produced
  `libmayaz_metal.gpu.dylib` and `libmayaz_ane.npu.dylib` on cake and `libmayaz_vulkan.gpu.so` on tosh. All passed
  engine selection and self-tests.
- A GPU or NPU library still sits beside its CPU base and links it through `$ORIGIN` or `@loader_path`.
- Host matching, C99 fallback and the checked build identity (`id`, `[provenance] unit`) are unchanged. Old
  bundles stay readable (the legacy resolver branch) or can be migrated (`ilk migrate`). Old `MAYAZ_PLATFORM`
  values resolve by id.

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

**Done.** Every folder published today names its device libraries `lib<NAME>_<tier>.<gpu|npu>`:
`libmayaz_metal.gpu.dylib`, `libmayaz_ane.npu.dylib`, `libmayaz_vulkan.gpu.so` and `libmayaz_agx.gpu.so`. The
tier READMEs now use those names, and the unit hash is unchanged. The runner, bench and mayaz_ctypes route through
the manifests.
