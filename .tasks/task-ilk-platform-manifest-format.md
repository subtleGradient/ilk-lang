---
id: task-ilk-platform-manifest-format
level: low
status: done
blocked_by: []
---

# Give platform manifests a recognizable format and extension

Replace extensionless `PLATFORM` files with a standard, self-identifying
format. Prefer `platform.toml` if the CLI and launcher can share a parser
without making the standalone runner harder to use. The existing format
mixes `key=value` records with checksum lines; serialize real TOML (or another
documented standard format) rather than just changing the filename.

Preserve the host and engine compatibility fields, minimum OS or libc,
checked build identity, binding, toolchain information, and file hashes.
Update `ilk build`, runner discovery, and the platform README together.

Done when a new manifest can be read by a standard parser for its extension,
the runner can select and self-test a published build from it, and existing
extensionless manifests are either still readable or have a documented
migration path. Verify the manifest round-trips without changing host
selection or losing provenance.

## Evidence (2026-12-06, `gold`, `cake`, `tosh`; branch `lane/platform-routing`)

- **Format.** `platform.toml` is TOML (`format = "ilk-platform/1"`). It has `id`, `folder`, `[host]` (os, arch,
  `names`, `glibc` or `macos`), `[engine.<name>]` routes, `[provenance]` (unit, binding, built, gcc, glslc) and
  `[sha256]`. It is written in a subset with JSON-compatible strings and one-line arrays, so the runner (awk) and
  `bench.c` read it without a TOML library.
- **Standard parser.** On gold (Python 3.12) and tosh (3.14), `tomllib.loads(platform.toml)` equals the subset
  reader's dict for every fixture (`manifest: tomllib reads it as the subset reader does`). Cake's Python is 3.9
  (no `tomllib`), so `ilk.toml_loads` and `mayaz_ctypes.toml_loads` fall back to the subset reader there.
- **Runner selection and self-test from it.** All three hosts select and self-test new-style fixtures built from
  their published binaries (see the routing test in task-ilk-engine-routing-pit-of-success). On gold, a scratch
  `ilk build` produced a real `platform.toml` that the runner selected and self-tested.
- **Round trip.** `id` keeps the old folder name, and `[host]` keeps os, arch and host names, so host selection is
  unchanged: `bin/mayaz platforms` on a migrated copy picks the same builds. `migrate` checks every recorded sha256
  before writing and carries `unit`, `binding`, `built`, `gcc` and `glslc` over unchanged, adding
  `migrated = "... binaries unchanged"`.
- **Legacy and migration.** The runner and `mayaz_ctypes` still read extensionless `PLATFORM` folders, routing from
  the `binding=` line (never `devices=` order). A bench built from today's `bench.c` refuses them and names
  `ilk/ilk.py migrate mayaz.ilk`. `ilk migrate [--dry-run]` adds `platform.toml` beside `PLATFORM`, so the folder's
  own old bench keeps working, and renames the folder. This was tested on a scratch copy of all seven published
  folders. `ilk build` writes only `platform.toml`.
- The bin README documents the format. The extensionless `PLATFORM` writer is gone from `ilk build`.
