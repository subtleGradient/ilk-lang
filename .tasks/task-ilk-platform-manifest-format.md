---
id: task-ilk-platform-manifest-format
level: low
status: pending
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
