---
id: task-cake-offline-metal-toolchain
level: low
status: done
blocked_by: []
---

# Restore offline Metal compilation on `cake`

Reproduced over `ssh lila@cake` with Xcode 27.0 (`27A266a`) selected from
`/Applications/Xcode.app/Contents/Developer`. `xcrun --find metal` returns
the Xcode shim, but `xcrun --sdk macosx metal --version` says the Metal
Toolchain is missing. `xcrun` cannot find `metallib` either.

Install the matching Xcode component using the diagnostic's suggested
`xcodebuild -downloadComponent MetalToolchain`. If the installation needs
interactive approval, record that in the daily human-blocker checklist.

Done when the same SSH login can use `xcrun --sdk macosx metal` to compile
a small compute shader into `.air` and `xcrun --sdk macosx metallib` to link
it into a `.metallib`. Record the Xcode and SDK versions and the smoke-test
result. The existing Mayaz Metal tier compiles shaders at runtime; its
on-device evidence does not verify this offline toolchain.

## Evidence (2026-12-06)

- Host: `cake`, macOS 27.0.1 (`26A434`), Xcode 27.0 (`27A266a`), macOSX SDK
  27.0 (`26A425`).
- `xcodebuild -downloadComponent MetalToolchain` ran as `lila` without sudo
  or interactive approval (838.9 MB). `xcodebuild -showComponent
  MetalToolchain` reports `Status: installed`, build `27A266a`, toolchain
  `com.apple.dt.toolchain.Metal.32023.921.5`.
- `xcrun --sdk macosx metal --version`: Apple metal version 32023.921
  (metalfe-32023.921.6), target `air64-apple-darwin27.0.0`.
- Smoke test in a temp dir: a one-kernel compute shader (`add1`) compiled
  with `xcrun --sdk macosx metal -c k.metal -o k.air` (3328 B), then linked
  with `xcrun --sdk macosx metallib k.air -o k.metallib` (3498 B; `file`:
  MetalLib executable (MacOS), version 1.2.9). `xcrun --find metallib` now
  resolves into the cryptex-mounted Metal.xctoolchain.
