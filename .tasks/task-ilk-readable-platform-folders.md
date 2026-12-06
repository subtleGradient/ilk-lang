---
id: task-ilk-readable-platform-folders
level: low
status: pending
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
